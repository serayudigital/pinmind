#!/usr/bin/env python3
"""Lint a Pin draft: title and description length, keyword
presence, stuffing, hashtag walls, bait, missing board, link
and alt text, undisclosed affiliate content.

Draft convention matches content_scorer.py: first line is the
title, optional Board:/Link:/Alt text:/Disclosure: lines, the
rest is the description.

Usage:
    python3 tools/caption_linter.py draft.txt --keywords "small kitchen storage"
Exit code: 1 when a FAIL issue is present, 0 when READY or FIX only.
"""
import argparse
import json
import re
import sys

BAIT = ("save this pin", "pin this", "click here", "follow for more",
        "double tap", "tag someone")
CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "doctors hate", "mind blown", "shocking truth")


def parse(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    board = link = alt = disclosure = ""
    desc = []
    for line in lines[1:]:
        low = line.lower()
        if low.startswith("board:"):
            board = line.split(":", 1)[1].strip()
        elif low.startswith("link:"):
            link = line.split(":", 1)[1].strip()
        elif low.startswith("alt text:"):
            alt = line.split(":", 1)[1].strip()
        elif low.startswith("disclosure:"):
            disclosure = line.split(":", 1)[1].strip()
        else:
            desc.append(line)
    return title, "\n".join(desc).strip(), board, link, alt, disclosure


def lint(text, keywords=None):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    title, desc, board, link, alt, disclosure = parse(text)
    low = text.lower()
    issues = []  # (level, message) level FAIL or FIX
    if not title:
        issues.append(("FAIL", "No title."))
    if len(title) > 100:
        issues.append(("FAIL", "Title is %d characters; plan for about 100." % len(title)))
    if len(desc) > 500:
        issues.append(("FAIL", "Description is %d characters; plan for about 500." % len(desc)))
    if "{{" in text:
        issues.append(("FAIL", "Unfilled placeholder {{...}} in the draft."))
    if any(c in low for c in CLICKBAIT):
        issues.append(("FAIL", "Clickbait phrasing present. State the payoff instead."))
    if ("affiliate" in low or "sponsored" in low) and not disclosure:
        issues.append(("FAIL", "Affiliate or sponsored content without a Disclosure line."))
    for k in keywords:
        if k not in title.lower():
            issues.append(("FIX", "Search phrase '%s' is not in the title." % k))
        elif title.lower().index(k) > 30:
            issues.append(("FIX", "Search phrase '%s' is buried late in the title." % k))
    counts = {}
    for w_ in re.findall(r"[a-z]{4,}", low):
        counts[w_] = counts.get(w_, 0) + 1
    stuffed = [w_ for w_, c in counts.items() if c >= 6]
    if stuffed:
        issues.append(("FIX", "Possible keyword stuffing: %s repeated %s times."
                       % (", ".join(sorted(stuffed)),
                          ", ".join(str(counts[w_]) for w_ in sorted(stuffed)))))
    hashtags = len(re.findall(r"#\w+", text))
    if hashtags > 5:
        issues.append(("FIX", "%d hashtags reads as a wall. Fewer, or none." % hashtags))
    for b in BAIT:
        if b in low:
            issues.append(("FIX", "Engagement bait: '%s'. Earn the save instead." % b))
    if not board:
        issues.append(("FIX", "No Board: line. Name the shelf this Pin lives on."))
    if not link and not re.search(r"https?://", text):
        issues.append(("FIX", "No Link: line. Name the exact destination page."))
    if not alt:
        issues.append(("FIX", "No Alt text: line. Describe the image for accessibility."))
    if desc and len(desc) < 40:
        issues.append(("FIX", "Description is very short. Say what it is, who it helps, what the click gives."))
    if re.search(r"\b[A-Z]{4,}\b", title):
        issues.append(("FIX", "Shouting in the title."))
    status = "FAIL" if any(l == "FAIL" for l, _ in issues) else \
        "FIX" if issues else "READY"
    return {"status": status,
            "issues": [{"level": l, "message": m} for l, m in issues],
            "title_chars": len(title), "desc_chars": len(desc)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else open(
        args.file, encoding="utf-8").read()
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    keywords = args.keywords.split(",") if args.keywords else []
    result = lint(text, keywords)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("PinMind lint: %s (title %d chars, description %d chars)"
              % (result["status"], result["title_chars"], result["desc_chars"]))
        for issue in result["issues"]:
            print("  %s: %s" % (issue["level"], issue["message"]))
        if not result["issues"]:
            print("  No issues found.")
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
