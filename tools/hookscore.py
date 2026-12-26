#!/usr/bin/env python3
"""Rank Pin titles against the saver's search phrase.

One title per line. Scoring rewards the phrase front-loaded,
specificity (number, constraint, concrete noun), and a length
that reads at thumbnail size. Clickbait and shouting are
penalised. It kills weak titles; it does not pick winners
among good ones, and it does not predict saves.

Usage:
    python3 tools/hookscore.py titles.txt --keywords "small kitchen storage"
    python3 tools/hookscore.py titles.txt --json
"""
import argparse
import json
import re
import sys

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "doctors hate", "mind blown", "shocking", "secret they",
             "what happened next", "wait for it")
CONCRETE = (r"\b(kitchen|bathroom|bedroom|garden|wedding|recipe|outfit|"
            r"storage|shelf|desk|room|apartment|rental|budget|small|"
            r"tiny|checklist|template|tutorial|ideas|tips|ways|steps)\b")


def score_title(title, keywords):
    low = title.lower()
    words = re.findall(r"[A-Za-z']+", title)
    score = 40.0
    reasons = []
    for k in keywords:
        if k and k in low:
            pos = low.index(k)
            score += 25 if pos <= 20 else 15
            reasons.append("phrase '%s' %s" % (k, "front-loaded" if pos <= 20 else "present"))
        elif k:
            reasons.append("phrase '%s' missing" % k)
    if re.search(r"\d", title):
        score += 12
        reasons.append("number owned")
    concrete = len(re.findall(CONCRETE, low))
    score += min(15, concrete * 5)
    if concrete:
        reasons.append("concrete words: %d" % concrete)
    if 5 <= len(words) <= 12:
        score += 10
        reasons.append("thumbnail length")
    elif len(words) > 16:
        score -= 12
        reasons.append("too long to scan")
    elif len(words) < 4:
        score -= 10
        reasons.append("too vague")
    if len(title) > 100:
        score -= 15
        reasons.append("over about 100 characters")
    if any(c in low for c in CLICKBAIT):
        score -= 45
        reasons.append("clickbait")
    if re.search(r"\b[A-Z]{4,}\b", title):
        score -= 15
        reasons.append("shouting")
    if title.count("#") > 2:
        score -= 10
        reasons.append("hashtag wall")
    return max(0, min(100, round(score))), reasons


def rank(titles, keywords):
    rows = []
    for t in titles:
        t = t.strip()
        if not t:
            continue
        s, reasons = score_title(t, keywords)
        rows.append({"title": t, "score": s, "reasons": reasons})
    rows.sort(key=lambda r: -r["score"])
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="titles file, one per line, or - for stdin")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else open(
        args.file, encoding="utf-8").read()
    keywords = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
    rows = rank(text.splitlines(), keywords)
    if not rows:
        print("No titles.", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        for i, r in enumerate(rows, 1):
            print("%d. [%3d] %s" % (i, r["score"], r["title"]))
            print("      %s" % "; ".join(r["reasons"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
