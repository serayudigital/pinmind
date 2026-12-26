#!/usr/bin/env python3
"""The seven-dimension score for a Pinterest draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the title. Optional lines
"Board: name", "Link: url", "Alt text: ..." and "Disclosure: ..."
are read as those parts; the rest is the description.

Scores estimate quality against written criteria. They do not
predict saves, clicks, or sales.

Usage:
    python3 tools/content_scorer.py draft.txt --type pin --keywords "small kitchen storage,renters"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["pin", "idea", "video", "board", "profile", "product", "generic"]

FIXES = {
    "stop_power": "Give the image one clear subject a thumb can read in a busy feed.",
    "clarity": "Make object, overlay words and number legible at thumbnail size.",
    "text_overlay": "Overlay few words repeating the promise, or none on purpose. Never the whole title.",
    "format": "Use a vertical format suited to the feed and confirm rights to the image.",
    "keyword_title": "Put the saver's search phrase in the title, front-loaded, in their words.",
    "keyword_desc": "Place supporting phrases inside natural description sentences.",
    "specificity": "Add a constraint, size, material or number you own.",
    "board_fit": "Name the board with the same topic words as the Pin.",
    "usefulness": "Add something worth keeping: a list, a method, a reference.",
    "completeness": "Show enough to judge, promise enough to click or keep.",
    "future_self": "Write for the planner the saver will be in weeks, not today.",
    "list_value": "Add checklist, steps, measurements or ideas that survive saving.",
    "promise": "State plainly what the click gives.",
    "honest_gap": "Curiosity from specificity, never from withholding the point.",
    "destination_match": "Make the landing page keep the Pin's promise above the fold.",
    "cta": "One clear next step matched to the job, or none on purpose.",
    "timeless": "Make it useful next year, not only this week.",
    "seasonal_timing": "Publish seasonal Pins ahead of search interest, with lead time.",
    "freshness": "Bring a fresh angle or image, not a re-upload of the same Pin.",
    "depth": "Send the click somewhere deep enough to save and revisit.",
    "voice": "Sound like the person in voice.md, at title length.",
    "consistency": "Match the shelf and standards of the account's other boards.",
    "recognizability": "Add the detail only your account would include.",
    "trust": "Disclose where needed, keep claims provable, keep image rights clean.",
    "offer_clarity": "Say what is offered, for whom, at what honest price or effort.",
    "intent": "Write for a deciding saver: proof, fit, who it is not for.",
    "path": "One click to the exact page, no detours or dead ends.",
    "restraint": "Value first; the Pin should help even if nobody buys.",
}

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "doctors hate", "mind blown", "shocking", "secret they",
             "what happened next", "wait for it", "gone wrong")
BAIT = ("save this pin", "pin this", "click here", "follow for more",
        "double tap", "tag someone")
LIST_WORDS = ("ideas", "tips", "ways", "steps", "checklist", "guide",
              "template", "how to", "tutorial", "list", "examples")
SAVE_WORDS = ("save", "later", "checklist", "template", "printable",
              "plan", "planning", "ideas", "reference")
CTA_WORDS = ("see the", "get the", "read the", "shop", "download",
             "try", "learn how", "full guide", "step by step")
CONCRETE = (r"\b(kitchen|bathroom|bedroom|garden|wedding|recipe|outfit|"
            r"storage|shelf|shelves|desk|room|apartment|rental|budget|"
            r"small|tiny|linen|wood|ceramic|printable|checklist|"
            r"template|tutorial|measurements|layout|colour|color)\b")
SEASONAL = ("christmas", "halloween", "easter", "valentine", "summer",
            "winter", "autumn", "fall", "spring", "holiday", "wedding season",
            "back to school", "new year")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def parse_draft(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    board = link = alt = disclosure = ""
    desc_lines = []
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
            desc_lines.append(line)
    return title, "\n".join(desc_lines).strip(), board, link, alt, disclosure


def signals(text, title, desc, board, link, alt, disclosure, keywords):
    low = text.lower()
    title_low = title.lower()
    desc_low = desc.lower()
    words = re.findall(r"[A-Za-z']+", text)
    title_words = re.findall(r"[A-Za-z']+", title)
    sentences = [s for s in re.split(r"[.!?]+", desc) if s.strip()]
    word_counts = {}
    for w_ in re.findall(r"[a-z]{4,}", low):
        word_counts[w_] = word_counts.get(w_, 0) + 1
    return {
        "low": low, "words": len(words),
        "title_chars": len(title), "title_words": len(title_words),
        "desc_chars": len(desc),
        "avg_sent": (len(re.findall(r"[A-Za-z']+", desc)) / len(sentences)) if sentences else 99,
        "hashtags": len(re.findall(r"#\w+", text)),
        "has_number": bool(re.search(r"\d", text)),
        "title_number": bool(re.search(r"\d", title)),
        "keyword_title": sum(1 for k in keywords if k and k in title_low),
        "keyword_desc": sum(1 for k in keywords if k and k in desc_low),
        "keyword_board": sum(1 for k in keywords if k and k in board.lower()),
        "keywords_given": len([k for k in keywords if k]),
        "clickbait": any(c in low for c in CLICKBAIT),
        "bait": any(b in low for b in BAIT),
        "list_words": sum(1 for w_ in LIST_WORDS if w_ in low),
        "save_words": sum(1 for w_ in SAVE_WORDS if w_ in low),
        "cta": any(c in desc_low for c in CTA_WORDS),
        "concrete": len(re.findall(CONCRETE, low)),
        "url": bool(link) or bool(re.search(r"https?://|www\.", low)),
        "board_named": bool(board),
        "alt_named": bool(alt),
        "disclosed": bool(disclosure) or any(d in low for d in DISCLOSURE),
        "seasonal": any(s in low for s in SEASONAL),
        "year_dated": bool(re.search(r"\b20\d\d\b", title)),
        "shouting": bool(re.search(r"\b[A-Z]{4,}\b", title)),
        "stuffing": max(word_counts.values()) if word_counts else 0,
        "firsthand": bool(re.search(r"\b(i|my|we|our)\b", low)),
        "price": bool(re.search(r"(\$|£|€|rp\.?)\s?\d", low)),
    }


def component_score(name, sig, dtype):
    s = sig
    if name == "stop_power":
        v = 45 + min(30, s["concrete"] * 8) + (15 if s["title_number"] else 0)
        if s["shouting"]:
            v = min(v, 45)
    elif name == "clarity":
        v = 90 if s["title_words"] <= 12 else 70 if s["title_words"] <= 16 else 45
    elif name == "text_overlay":
        v = 80 if s["title_words"] <= 10 else 60 if s["title_words"] <= 14 else 40
    elif name == "format":
        v = 85 if s["alt_named"] else 55
    elif name == "keyword_title":
        if not s["keywords_given"]:
            v = 50
        else:
            v = 30 + 70 * (s["keyword_title"] / s["keywords_given"])
    elif name == "keyword_desc":
        if not s["keywords_given"]:
            v = 50
        else:
            v = 35 + 65 * (s["keyword_desc"] / s["keywords_given"])
        if s["stuffing"] >= 6:
            v = min(v, 40)
    elif name == "specificity":
        v = 30 + (35 if s["title_number"] else 0) + min(35, s["concrete"] * 9)
    elif name == "board_fit":
        v = 40
        if s["board_named"]:
            v = 70 + (30 if s["keyword_board"] else 0)
    elif name == "usefulness":
        v = 35 + min(40, s["list_words"] * 12) + (25 if s["has_number"] else 0)
    elif name == "completeness":
        v = 85 if 80 <= s["desc_chars"] <= 500 else 60 if s["desc_chars"] <= 500 else 40
        if s["desc_chars"] < 30:
            v = 45
    elif name == "future_self":
        v = 40 + min(45, s["save_words"] * 12) + (15 if s["seasonal"] else 0)
    elif name == "list_value":
        v = 30 + min(50, s["list_words"] * 14) + (20 if s["title_number"] else 0)
    elif name == "promise":
        v = 85
        if s["clickbait"]:
            v = 15
        if s["title_words"] < 4:
            v = min(v, 45)
    elif name == "honest_gap":
        v = 90
        if s["clickbait"]:
            v = 10
        if s["bait"]:
            v = min(v, 50)
    elif name == "destination_match":
        v = 80 if s["url"] else 35
        if dtype in ("idea", "video", "profile", "board"):
            v = max(v, 65)
    elif name == "cta":
        v = 85 if s["cta"] else 55
        if s["bait"]:
            v = min(v, 40)
    elif name == "timeless":
        v = 85
        if s["year_dated"]:
            v = 55
        if s["seasonal"]:
            v = min(v, 70)
    elif name == "seasonal_timing":
        v = 75 if s["seasonal"] else 70
    elif name == "freshness":
        v = 60 + min(30, s["concrete"] * 8)
    elif name == "depth":
        v = 45 + min(35, s["list_words"] * 10) + (20 if s["url"] else 0)
    elif name == "voice":
        v = 75
        if s["shouting"]:
            v = 40
        if s["hashtags"] > 5:
            v = min(v, 50)
    elif name == "consistency":
        v = 70 if s["board_named"] else 50
    elif name == "recognizability":
        v = 45 + (30 if s["firsthand"] else 0) + min(25, s["concrete"] * 6)
    elif name == "trust":
        v = 80
        if s["clickbait"]:
            v = 25
    elif name == "offer_clarity":
        v = 60
        if dtype == "product":
            v = 85 if s["price"] else 45
        elif s["url"]:
            v = 75
    elif name == "intent":
        v = 45 + min(35, s["concrete"] * 9) + (20 if s["has_number"] else 0)
    elif name == "path":
        v = 85 if s["url"] else 40
        if dtype in ("idea", "video", "profile", "board"):
            v = max(v, 70)
    elif name == "restraint":
        v = 85
        if s["bait"]:
            v = 45
        if s["hashtags"] > 8:
            v = min(v, 55)
    else:
        v = 50
    return max(0, min(100, round(v)))


def score(text, dtype="pin", keywords=None, dims=None, brand=None):
    keywords = [k.strip().lower() for k in (keywords or []) if k.strip()]
    title, desc, board, link, alt, disclosure = parse_draft(text)
    sig = signals(text, title, desc, board, link, alt, disclosure, keywords)
    brand = brand or {"never": [], "prohibited": []}
    fails = []
    if "{{" in text:
        fails.append("Unfilled placeholder {{...}} in the draft.")
    for phrase in brand.get("prohibited", []):
        if phrase and phrase in sig["low"]:
            fails.append("Prohibited phrase present: '%s'." % phrase)
    for phrase in brand.get("never", []):
        if phrase and phrase in sig["low"]:
            fails.append("Voice never-word present: '%s'." % phrase)
    if sig["clickbait"]:
        fails.append("Clickbait phrasing in the title or description.")
    if sig["title_chars"] > 100:
        fails.append("Title is %d characters; plan for about 100." % sig["title_chars"])
    if sig["desc_chars"] > 500:
        fails.append("Description is %d characters; plan for about 500." % sig["desc_chars"])
    if dtype in ("pin", "product") and not sig["url"]:
        fails.append("No destination link named for a %s draft." % dtype)
    if ("affiliate" in sig["low"] or "sponsored" in sig["low"]) and not disclosure:
        fails.append("Affiliate or sponsored content without a Disclosure line.")

    dims = dims or json.load(open(DEFAULT_DIMS, encoding="utf-8"))
    dimensions = {}
    overall = 0.0
    weakest = None
    for dname, dspec in dims["scores"].items():
        comps = {}
        dtotal = 0.0
        for cname, cspec in dspec["components"].items():
            value = component_score(cname, sig, dtype)
            comps[cname] = {"label": cspec["label"], "score": value,
                            "weight": cspec["weight"]}
            dtotal += value * cspec["weight"]
            if weakest is None or value < weakest["score"]:
                weakest = {"dimension": dname, "component": cname,
                           "label": cspec["label"], "score": value,
                           "fix": FIXES.get(cname, "Improve this component.")}
        dimensions[dname] = {"label": dspec["label"],
                             "score": round(dtotal, 1),
                             "weight": dspec["weight"],
                             "components": comps}
        overall += dtotal * dspec["weight"]
    overall = round(overall, 1)
    verdict = "WEAK"
    for name, spec in sorted(dims["verdicts"].items(),
                             key=lambda kv: -kv[1]["min"]):
        if overall >= spec["min"]:
            verdict = name
            break
    return {"type": dtype, "title": title, "overall": overall,
            "verdict": verdict, "dimensions": dimensions,
            "weakest": weakest, "fails": fails}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--type", default="pin", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma-separated saver search phrases")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = read_input(args.file)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    keywords = args.keywords.split(",") if args.keywords else []
    result = score(text, args.type, keywords,
                   brand=parse_brand(DEFAULT_BRAND))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("PinMind score: %.1f  %s  (type: %s)" %
              (result["overall"], result["verdict"], result["type"]))
        for d in result["dimensions"].values():
            print("  %-18s %5.1f" % (d["label"], d["score"]))
        w_ = result["weakest"]
        print("Weakest component: %s (%s) at %d" %
              (w_["label"], w_["dimension"], w_["score"]))
        print("Fix: %s" % w_["fix"])
        for f in result["fails"]:
            print("FAIL: %s" % f)
        print("Scores estimate quality against written criteria. "
              "They do not predict saves or clicks.")
    return 1 if result["fails"] else 0


if __name__ == "__main__":
    sys.exit(main())
