#!/usr/bin/env python3
"""Sequence checks for Idea Pins, video Pins and board sections.

Input: one beat per line. Lines may start with "Page 1:",
"Scene 2:", "Section:" or a number. The checks: a hook first,
a payoff last, no beat overloaded, enough beats to teach,
not so many that nobody finishes.

Usage:
    python3 tools/beats.py sequence.txt
    python3 tools/beats.py sequence.txt --json
"""
import argparse
import json
import re
import sys

HOOK_WORDS = ("how", "ways", "ideas", "checklist", "before", "small",
              "budget", "mistakes", "guide", "step", "calm", "easy")
PAYOFF_WORDS = ("checklist", "result", "finished", "save", "summary",
                "before and after", "full", "complete", "ready")


def parse_beats(text):
    beats = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"^(page|scene|section|beat)\s*\d*\s*[:.-]\s*",
                      "", line, flags=re.IGNORECASE)
        line = re.sub(r"^\d+[.)]\s*", "", line)
        if line:
            beats.append(line)
    return beats


def check(text):
    beats = parse_beats(text)
    issues = []
    if not beats:
        return {"beats": [], "issues": ["No beats found."], "status": "FAIL"}
    if len(beats) < 3:
        issues.append("Only %d beat(s). A lesson needs a hook, steps and a payoff." % len(beats))
    if len(beats) > 12:
        issues.append("%d beats is a lot to finish. Split or cut." % len(beats))
    first = beats[0].lower()
    if not any(w in first for w in HOOK_WORDS) and not re.search(r"\d", first):
        issues.append("First beat does not state an outcome. Hook page first.")
    last = beats[-1].lower()
    if not any(w in last for w in PAYOFF_WORDS):
        issues.append("Last beat is not a payoff. End with the result or checklist to save.")
    for i, beat in enumerate(beats, 1):
        words = len(re.findall(r"[A-Za-z']+", beat))
        if words > 25:
            issues.append("Beat %d has %d words. One step per page, readable at thumbnail size." % (i, words))
        if words < 2:
            issues.append("Beat %d is nearly empty." % i)
    seen = {}
    for i, beat in enumerate(beats, 1):
        key = beat.lower()
        if key in seen:
            issues.append("Beat %d repeats beat %d." % (i, seen[key]))
        seen[key] = i
    status = "FAIL" if not beats else "FIX" if issues else "READY"
    return {"beats": beats, "issues": issues, "status": status}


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
    result = check(text)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Sequence: %d beats, %s" % (len(result["beats"]), result["status"]))
        for i, beat in enumerate(result["beats"], 1):
            print("  %d. %s" % (i, beat))
        for issue in result["issues"]:
            print("  FIX: %s" % issue)
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
