#!/usr/bin/env python3
"""Read your own Pinterest history back as a decision.

Input: a TSV or CSV table filled in by hand from Pinterest
analytics. Columns recognised: date, board, type, impressions,
saves, pin_clicks, outbound_clicks, score (optional draft score).
Output: save rate and outbound rate per 1,000 impressions by
board and by type, board medians, whether higher draft scores
paid off for you, and small-sample warnings. No benchmark is
built in, because none is published for your niche.

Usage:
    python3 tools/analytics.py history.tsv
    python3 tools/analytics.py history.tsv --json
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
                        return None
            return None
        rows.append({
            "date": row.get("date", ""),
            "board": row.get("board", "(no board)"),
            "type": row.get("type", "pin"),
            "impressions": num("impressions") or 0.0,
            "saves": num("saves") or 0.0,
            "pin_clicks": num("pin_clicks", "pin clicks") or 0.0,
            "outbound_clicks": num("outbound_clicks", "outbound", "clicks") or 0.0,
            "score": num("score"),
        })
    return rows


def aggregate(rows, key):
    groups = {}
    for r in rows:
        g = groups.setdefault(r[key], {"pins": 0, "impressions": 0.0,
                                        "saves": 0.0, "pin_clicks": 0.0,
                                        "outbound_clicks": 0.0,
                                        "save_rates": []})
        g["pins"] += 1
        g["impressions"] += r["impressions"]
        g["saves"] += r["saves"]
        g["pin_clicks"] += r["pin_clicks"]
        g["outbound_clicks"] += r["outbound_clicks"]
        if r["impressions"]:
            g["save_rates"].append(r["saves"] / r["impressions"] * 1000)
    out = {}
    for name, g in sorted(groups.items()):
        imp = g["impressions"]
        out[name] = {
            "pins": g["pins"],
            "impressions": imp,
            "save_rate": round(g["saves"] / imp * 1000, 2) if imp else 0.0,
            "pin_click_rate": round(g["pin_clicks"] / imp * 1000, 2) if imp else 0.0,
            "outbound_rate": round(g["outbound_clicks"] / imp * 1000, 2) if imp else 0.0,
            "median_save_rate": round(statistics.median(g["save_rates"]), 2)
            if g["save_rates"] else 0.0,
            "small_sample": imp < 500,
        }
    return out


def score_check(rows):
    scored = [r for r in rows if r["score"] is not None and r["impressions"]]
    if len(scored) < 6:
        return {"available": False,
                "note": "Fewer than 6 scored Pins with impressions. "
                        "Too small to judge whether scores predict outcomes."}
    scored.sort(key=lambda r: r["score"])
    half = len(scored) // 2
    low, high = scored[:half], scored[half:]
    def rate(group):
        imp = sum(r["impressions"] for r in group)
        return round(sum(r["saves"] for r in group) / imp * 1000, 2) if imp else 0.0
    return {"available": True,
            "low_score_save_rate": rate(low),
            "high_score_save_rate": rate(high),
            "paid_off": rate(high) > rate(low),
            "note": "Your rows only. If high scores do not save more, "
                    "adjust the criteria in dimensions.json."}


def analyse(rows):
    total_imp = sum(r["impressions"] for r in rows)
    return {
        "pins": len(rows),
        "impressions": total_imp,
        "by_board": aggregate(rows, "board"),
        "by_type": aggregate(rows, "type"),
        "score_check": score_check(rows),
        "warnings": (["Total impressions under 500. Treat every rate "
                       "as a hint, not a result."] if total_imp < 500 else []),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else open(
        args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    result = analyse(read_rows(text))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Pins: %d   Impressions: %g" % (result["pins"], result["impressions"]))
        for label, groups in (("By board", result["by_board"]),
                              ("By type", result["by_type"])):
            print(label + " (rates per 1,000 impressions):")
            for name, g in groups.items():
                flag = "  [small sample]" if g["small_sample"] else ""
                print("  %-28s pins %3d  save %6.2f  outbound %6.2f  "
                      "median save %6.2f%s"
                      % (name, g["pins"], g["save_rate"],
                         g["outbound_rate"], g["median_save_rate"], flag))
        sc = result["score_check"]
        if sc["available"]:
            print("Draft score check: low half save rate %.2f, "
                  "high half %.2f. %s"
                  % (sc["low_score_save_rate"], sc["high_score_save_rate"],
                     "Scores paid off for you." if sc["paid_off"]
                     else "Scores did not pay off. Adjust the criteria."))
        else:
            print("Draft score check: " + sc["note"])
        for w_ in result["warnings"]:
            print("Warning: " + w_)
        print("Your rows compared to each other. No benchmark is built in.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
