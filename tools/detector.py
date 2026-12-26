#!/usr/bin/env python3
"""AI-fingerprint signals in Pin text: stock phrases, uniform
sentence length, hashtag walls, bait, shouting, stuffing.

This is a checklist with weights, not a detector in the
forensic sense. It tells you where text sounds machine-made
so a human can fix it. It cannot prove authorship.

Usage:
    python3 tools/detector.py draft.txt
    python3 tools/detector.py draft.txt --json
"""
import argparse
import json
import os
import re
import statistics
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")


def load_slop():
    try:
        data = json.load(open(SLOP, encoding="utf-8"))
        return data.get("phrases", []), data.get("bait", [])
    except Exception:
        return [], []


def detect(text):
    phrases, bait = load_slop()
    low = text.lower()
    signals = []
    score = 0
    found = [p for p in phrases if p.lower() in low]
    if found:
        score += min(40, len(found) * 12)
        signals.append("stock phrases: %s" % ", ".join(found))
    found_bait = [b for b in bait if b.lower() in low]
    if found_bait:
        score += min(20, len(found_bait) * 10)
        signals.append("engagement bait: %s" % ", ".join(found_bait))
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(re.findall(r"[A-Za-z']+", s)) for s in sentences]
    if len(lengths) >= 4:
        spread = statistics.pstdev(lengths)
        if spread < 2.5:
            score += 15
            signals.append("uniform sentence length (spread %.1f words)" % spread)
    hashtags = len(re.findall(r"#\w+", text))
    if hashtags > 5:
        score += 12
        signals.append("hashtag wall: %d hashtags" % hashtags)
    if re.search(r"\b[A-Z]{4,}\b", text):
        score += 8
        signals.append("shouting words in capitals")
    counts = {}
    for w_ in re.findall(r"[a-z]{4,}", low):
        counts[w_] = counts.get(w_, 0) + 1
    stuffed = [w_ for w_, c in counts.items() if c >= 6]
    if stuffed:
        score += 12
        signals.append("keyword stuffing: %s" % ", ".join(sorted(stuffed)))
    if text.count("!") >= 3:
        score += 8
        signals.append("exclamation pile-up: %d" % text.count("!"))
    score = max(0, min(100, score))
    verdict = "CLEAN" if score < 20 else "SUSPECT" if score < 50 else "SLOP"
    return {"score": score, "verdict": verdict, "signals": signals}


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
    result = detect(text)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Fingerprint score: %d  %s" % (result["score"], result["verdict"]))
        for s in result["signals"]:
            print("  - %s" % s)
        if not result["signals"]:
            print("  No signals found.")
        print("A checklist, not proof of authorship.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
