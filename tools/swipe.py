#!/usr/bin/env python3
"""Rank collected Pins by save rate and outbound rate.

Input: a TSV or CSV table the user filled in by hand from
Pinterest analytics or their own notes. Columns recognised:
title, board, impressions, saves, outbound_clicks (aliases:
outbound, clicks). Rates are per 1,000 impressions. Pins under
the minimum impressions are listed separately as small samples,
never ranked as winners.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --min-impressions 500 --json
"""
import argparse
import csv
import io
import json
import statistics
import sys


def read_rows(text):
    sample = text[:2048]
    dialect = csv.Sniffer().sniff(sample, delimiters="\t,;") \
        if any(c in sample for c in "\t,;") else csv.excel_tab
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    rows = []
    for raw in reader:
        row = {(k or "").strip().lower(): (v or "").strip()
               for k, v in raw.items() if k}
        def num(*names):
            for n in names:
                if row.get(n):
                    try:
                        return float(row[n].replace(",", ""))
                    except ValueError:
                        return 0.0
            return 0.0
        rows.append({
            "title": row.get("title", "(untitled)"),
            "board": row.get("board", "(no board)"),
            "impressions": num("impressions"),
            "saves": num("saves"),
            "outbound_clicks": num("outbound_clicks", "outbound", "clicks"),
        })
    return rows


def rank(rows, min_impressions=200):
    ranked, small = [], []
    for r in rows:
        imp = r["impressions"]
        entry = dict(r)
        entry["save_rate"] = round(r["saves"] / imp * 1000, 2) if imp else 0.0
        entry["outbound_rate"] = round(r["outbound_clicks"] / imp * 1000, 2) if imp else 0.0
        if imp >= min_impressions:
            ranked.append(entry)
        else:
            small.append(entry)
    ranked.sort(key=lambda e: (-e["save_rate"], -e["outbound_rate"]))
    boards = {}
    for e in ranked:
        boards.setdefault(e["board"], []).append(e["save_rate"])
    board_medians = {b: round(statistics.median(v), 2)
                     for b, v in sorted(boards.items())}
    return {"ranked": ranked, "small_sample": small,
            "board_median_save_rate": board_medians,
            "min_impressions": min_impressions}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--min-impressions", type=float, default=200)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else open(
        args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = rank(read_rows(text), args.min_impressions)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Pins ranked by saves per 1,000 impressions "
              "(minimum %g impressions):" % args.min_impressions)
        for i, e in enumerate(result["ranked"], 1):
            print("%d. save %6.2f  outbound %6.2f  [%s] %s"
                  % (i, e["save_rate"], e["outbound_rate"],
                     e["board"], e["title"]))
        if result["board_median_save_rate"]:
            print("Board median save rates:")
            for b, m in result["board_median_save_rate"].items():
                print("  %-30s %6.2f" % (b, m))
        if result["small_sample"]:
            print("Small sample, not ranked (%d Pin(s) under %g impressions)."
                  % (len(result["small_sample"]), args.min_impressions))
        print("Your rows compared to each other. No benchmark is built in.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
