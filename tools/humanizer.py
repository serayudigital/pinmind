#!/usr/bin/env python3
"""Remove stock phrases from Pin text and report what changed.

Reads the phrase list in shared/knowledge/slop.json. Replacements
are plain deletions or simple swaps; the result still needs a
human read, which is the point.

Usage:
    python3 tools/humanizer.py draft.txt
    python3 tools/humanizer.py draft.txt --json
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")

SWAPS = {
    "elevate your space": "improve your room",
    "unlock the secrets": "learn",
    "game changer": "useful change",
    "game-changer": "useful change",
    "transform your life": "help",
    "dive into": "look at",
    "look no further": "",
    "the ultimate guide": "a guide",
    "must-have": "useful",
    "obsessed with": "fond of",
    "stunning results": "good results",
    "effortlessly": "",
    "seamlessly": "",
    "take it to the next level": "improve it",
    "hidden gem": "good find",
    "best kept secret": "little-known idea",
    "in today's fast-paced world": "",
    "save this pin": "",
    "pin this for later": "",
    "click here": "see the guide",
    "follow for more": "",
}


def load_phrases():
    try:
        data = json.load(open(SLOP, encoding="utf-8"))
        return data.get("phrases", [])
    except Exception:
        return list(SWAPS.keys())


def humanize(text, phrases=None):
    phrases = phrases if phrases is not None else load_phrases()
    changes = []
    out = text
    for phrase in sorted(phrases, key=len, reverse=True):
        pattern = re.compile(re.escape(phrase), re.IGNORECASE)
        if pattern.search(out):
            replacement = SWAPS.get(phrase.lower(), "")
            out = pattern.sub(replacement, out)
            changes.append({"phrase": phrase, "replacement": replacement})
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r" +([,.!?])", r"\1", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    lines = []
    for line in out.splitlines():
        line = line.strip()
        if line and line[0].islower() and (not lines or lines[-1] == ""):
            line = line[0].upper() + line[1:]
        lines.append(line)
    return "\n".join(lines).strip(), changes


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
    cleaned, changes = humanize(text)
    if args.json:
        print(json.dumps({"text": cleaned, "changes": changes}, indent=2))
    else:
        print(cleaned)
        print()
        if changes:
            print("Removed or swapped %d stock phrase(s):" % len(changes))
            for c in changes:
                print("  '%s' -> '%s'" % (c["phrase"], c["replacement"] or "(deleted)"))
        else:
            print("No stock phrases found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
