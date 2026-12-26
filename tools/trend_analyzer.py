#!/usr/bin/env python3
"""Rank topics and phrases you collected, for Pinterest planning.

Input: a TSV or CSV table from your own research. Columns
recognised: topic, interest (relative index you noted from
Pinterest Trends), growth (percent you noted), competition
(low/medium/high or a number), pillar (the pillar it belongs
to), peak_month (1-12, when interest peaks in your notes).
Ranking blends interest, growth, low competition, pillar fit
and seasonal lead time for the month you plan to publish.
Nothing here is scraped or predicted; it sorts your evidence.

Usage:
    python3 tools/trend_analyzer.py trends.tsv --pillars "storage,rentals" --month 9
    python3 tools/trend_analyzer.py trends.tsv --json
"""
import argparse
import csv
import io
import json
import sys

COMPETITION = {"low": 1.0, "medium": 0.6, "med": 0.6, "high": 0.3}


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
                        return float(row[n].replace(",", "").replace("%", ""))
                    except ValueError:
                        return None
            return None
        comp_raw = row.get("competition", "").lower()
        comp = COMPETITION.get(comp_raw)
        if comp is None:
            value = num("competition")
            comp = 0.6 if value is None else max(0.1, 1.0 - min(value, 100) / 125.0)
        rows.append({
            "topic": row.get("topic", row.get("phrase", "(untitled)")),
            "interest": num("interest", "index") or 0.0,
            "growth": num("growth") or 0.0,
            "competition_factor": round(comp, 2),
            "pillar": row.get("pillar", ""),
            "peak_month": num("peak_month", "peak"),
        })
    return rows


def seasonal_factor(peak_month, plan_month):
    """Reward publishing ahead of the peak: best 2-3 months early."""
    if not peak_month or not plan_month:
        return 0.7, "no seasonal data"
    lead = (int(peak_month) - int(plan_month)) % 12
    if lead in (2, 3):
        return 1.0, "publishing %d months ahead of peak" % lead
    if lead == 1:
        return 0.85, "one month ahead of peak, tight"
    if lead == 0:
        return 0.55, "publishing at the peak, late for planning searches"
    if lead >= 9:
        return 0.6, "peak just passed or far away"
    return 0.75, "%d months ahead of peak" % lead


def rank(rows, pillars=None, month=None):
    pillars = [p.strip().lower() for p in (pillars or []) if p.strip()]
    max_interest = max([r["interest"] for r in rows] + [1.0])
    out = []
    for r in rows:
        interest_norm = r["interest"] / max_interest
        growth_norm = max(0.0, min(1.0, (r["growth"] + 20) / 120.0))
        pillar_fit = 1.0 if pillars and r["pillar"].lower() in pillars else \
            0.4 if pillars else 0.7
        season, season_note = seasonal_factor(r["peak_month"], month)
        score = round(100 * (0.35 * interest_norm + 0.20 * growth_norm +
                             0.15 * r["competition_factor"] +
                             0.15 * pillar_fit + 0.15 * season), 1)
        out.append(dict(r, score=score, pillar_fit=pillar_fit,
                        seasonal_note=season_note))
    out.sort(key=lambda e: -e["score"])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--pillars", default="")
    ap.add_argument("--month", type=int, default=None,
                    help="month you plan to publish, 1-12")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else open(
        args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    pillars = args.pillars.split(",") if args.pillars else []
    rows = rank(read_rows(text), pillars, args.month)
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        print("Topics ranked from your collected evidence:")
        for i, r in enumerate(rows, 1):
            print("%d. [%5.1f] %s" % (i, r["score"], r["topic"]))
            print("      interest %g, growth %g%%, pillar '%s', %s"
                  % (r["interest"], r["growth"], r["pillar"] or "-",
                     r["seasonal_note"]))
        print("Sorting your evidence, not predicting Pinterest.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
