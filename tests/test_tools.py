#!/usr/bin/env python3
"""PinMind tests: the 9 tools and the pack itself.

Run: python tests/test_tools.py
Standard library only.
"""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, run_tool, import_tool

GOOD_PIN = """Small kitchen storage: 7 ideas renters can undo
Small kitchen storage ideas for renters who cannot drill. Seven
no-drill fixes with measurements, prices we paid, and the full
guide with a printable checklist. Save this for your next reset.
Board: Small Kitchen Storage Ideas
Link: https://example.com/small-kitchen-storage
Alt text: Open kitchen drawer with labelled jars and dividers
"""

CLICKBAIT_PIN = """You won't believe this kitchen trick
Shocking storage secret they do not want you to know. Click here.
Board: Kitchen
Link: https://example.com/kitchen
"""


class TestScorer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scorer = import_tool("content_scorer")

    def test_good_pin_scores_solid_or_better(self):
        r = self.scorer.score(GOOD_PIN, "pin",
                              ["small kitchen storage", "renters"])
        self.assertGreaterEqual(r["overall"], 65)
        self.assertEqual(r["fails"], [])

    def test_seven_dimensions_present(self):
        r = self.scorer.score(GOOD_PIN, "pin", [])
        self.assertEqual(len(r["dimensions"]), 7)
        for name in ("visual", "search", "save", "click",
                     "evergreen", "brand", "conversion"):
            self.assertIn(name, r["dimensions"])

    def test_weakest_component_named_with_fix(self):
        r = self.scorer.score(GOOD_PIN, "pin", [])
        self.assertTrue(r["weakest"]["label"])
        self.assertTrue(r["weakest"]["fix"])

    def test_clickbait_fails(self):
        r = self.scorer.score(CLICKBAIT_PIN, "pin", [])
        self.assertTrue(any("Clickbait" in f for f in r["fails"]))

    def test_placeholder_fails(self):
        r = self.scorer.score(GOOD_PIN + "\n{{your number}} saves\n", "pin", [])
        self.assertTrue(any("placeholder" in f.lower() for f in r["fails"]))

    def test_long_title_fails(self):
        r = self.scorer.score("x" * 120 + "\nDesc.\nLink: https://e.com\n",
                              "pin", [])
        self.assertTrue(any("Title is" in f for f in r["fails"]))

    def test_long_description_fails(self):
        text = "Good title here\n" + ("word " * 130) + "\nLink: https://e.com\n"
        r = self.scorer.score(text, "pin", [])
        self.assertTrue(any("Description is" in f for f in r["fails"]))

    def test_pin_without_link_fails(self):
        r = self.scorer.score("7 storage ideas for a small kitchen\n"
                              "A description with enough words to read well here.\n",
                              "pin", [])
        self.assertTrue(any("destination link" in f for f in r["fails"]))

    def test_idea_without_link_ok(self):
        r = self.scorer.score("7 storage ideas for a small kitchen\n"
                              "A description with enough words to read well here.\n",
                              "idea", [])
        self.assertEqual(r["fails"], [])

    def test_undisclosed_affiliate_fails(self):
        text = GOOD_PIN.replace("Save this", "Affiliate links inside. Save this")
        r = self.scorer.score(text, "pin", [])
        self.assertTrue(any("Disclosure" in f for f in r["fails"]))

    def test_disclosed_affiliate_ok(self):
        text = GOOD_PIN + "Disclosure: affiliate links, same price to you\n"
        text = text.replace("Save this", "Affiliate links inside. Save this")
        r = self.scorer.score(text, "pin", [])
        self.assertFalse(any("Disclosure" in f for f in r["fails"]))

    def test_keyword_in_title_helps_search(self):
        with_kw = self.scorer.score(GOOD_PIN, "pin", ["small kitchen storage"])
        without = self.scorer.score(
            GOOD_PIN.replace("Small kitchen storage: 7 ideas",
                             "Nice ideas for your home"),
            "pin", ["small kitchen storage"])
        self.assertGreater(with_kw["dimensions"]["search"]["score"],
                           without["dimensions"]["search"]["score"])

    def test_cli_exit_zero_on_good(self):
        code, out, _ = run_tool("content_scorer.py", GOOD_PIN,
                                "--type", "pin",
                                "--keywords", "small kitchen storage")
        self.assertEqual(code, 0)
        self.assertIn("Weakest component", out)

    def test_cli_exit_one_on_fail(self):
        code, out, _ = run_tool("content_scorer.py", CLICKBAIT_PIN)
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)

    def test_cli_json(self):
        code, out, _ = run_tool("content_scorer.py", GOOD_PIN, "--json")
        data = json.loads(out)
        self.assertIn("overall", data)
        self.assertEqual(code, 0)

    def test_product_price_helps_offer(self):
        base = "Linen cushion cover for a reading corner\n" \
               "Washed linen cover, zip closure, see sizes.\n" \
               "Board: Reading Corners\nLink: https://example.com/cushion\n"
        priced = base.replace("see sizes", "see sizes, $24")
        a = self.scorer.score(base, "product", [])
        b = self.scorer.score(priced, "product", [])
        self.assertGreater(
            b["dimensions"]["conversion"]["components"]["offer_clarity"]["score"],
            a["dimensions"]["conversion"]["components"]["offer_clarity"]["score"])


class TestHookscore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hook = import_tool("hookscore")

    def test_specific_beats_vague(self):
        rows = self.hook.rank(
            ["Kitchen dreams you will love",
             "7 storage ideas for a small kitchen renters can undo"],
            ["small kitchen storage"])
        self.assertIn("7 storage", rows[0]["title"])

    def test_clickbait_penalised(self):
        s, reasons = self.hook.score_title(
            "You won't believe this kitchen trick", [])
        self.assertLess(s, 40)
        self.assertIn("clickbait", reasons)

    def test_phrase_front_loaded_bonus(self):
        front, _ = self.hook.score_title(
            "Small kitchen storage ideas for renters", ["small kitchen storage"])
        back, _ = self.hook.score_title(
            "Ideas renters love for small kitchen storage", ["small kitchen storage"])
        self.assertGreater(front, back)

    def test_cli(self):
        code, out, _ = run_tool("hookscore.py",
                                "Nice kitchen\n7 storage ideas for a small kitchen\n",
                                "--keywords", "small kitchen")
        self.assertEqual(code, 0)
        self.assertIn("1.", out)


class TestLinter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.linter = import_tool("caption_linter")

    def test_good_pin_ready(self):
        r = self.linter.lint(GOOD_PIN, ["small kitchen storage"])
        self.assertEqual(r["status"], "READY")

    def test_missing_board_link_alt_flagged(self):
        r = self.linter.lint("7 storage ideas for a small kitchen\n"
                             "A description long enough to be a real sentence here.\n", [])
        messages = " ".join(i["message"] for i in r["issues"])
        self.assertIn("Board", messages)
        self.assertIn("Link", messages)
        self.assertIn("Alt text", messages)

    def test_hashtag_wall_flagged(self):
        r = self.linter.lint(GOOD_PIN + "#a #b #c #d #e #f #g\n", [])
        self.assertTrue(any("hashtag" in i["message"].lower()
                            for i in r["issues"]))

    def test_bait_flagged(self):
        r = self.linter.lint(GOOD_PIN.replace("Save this", "Save this pin"), [])
        self.assertTrue(any("bait" in i["message"].lower()
                            for i in r["issues"]))

    def test_stuffing_flagged(self):
        text = "Kitchen storage kitchen storage kitchen\n" + \
            ("kitchen storage " * 8) + \
            "\nBoard: Kitchen\nLink: https://e.com\nAlt text: kitchen\n"
        r = self.linter.lint(text, [])
        self.assertTrue(any("stuffing" in i["message"].lower()
                            for i in r["issues"]))

    def test_clickbait_fails(self):
        r = self.linter.lint(CLICKBAIT_PIN, [])
        self.assertEqual(r["status"], "FAIL")

    def test_cli_exit_codes(self):
        code, _, _ = run_tool("caption_linter.py", GOOD_PIN)
        self.assertEqual(code, 0)
        code, _, _ = run_tool("caption_linter.py", CLICKBAIT_PIN)
        self.assertEqual(code, 1)


class TestHumanizerDetector(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.human = import_tool("humanizer")
        cls.detector = import_tool("detector")

    def test_stock_phrase_removed(self):
        cleaned, changes = self.human.humanize(
            "Unlock the secrets and elevate your space effortlessly.")
        self.assertNotIn("elevate your space", cleaned.lower())
        self.assertTrue(changes)

    def test_clean_text_unchanged(self):
        text = "7 storage ideas for a small rental kitchen."
        cleaned, changes = self.human.humanize(text)
        self.assertEqual(cleaned, text)
        self.assertEqual(changes, [])

    def test_detector_flags_slop(self):
        r = self.detector.detect(
            "Unlock the secrets! Elevate your space! Save this pin! "
            "Follow for more! #a #b #c #d #e #f #g")
        self.assertGreaterEqual(r["score"], 50)
        self.assertEqual(r["verdict"], "SLOP")

    def test_detector_clean(self):
        r = self.detector.detect(GOOD_PIN)
        self.assertLess(r["score"], 20)
        self.assertEqual(r["verdict"], "CLEAN")

    def test_cli_both(self):
        code, out, _ = run_tool("humanizer.py", "Elevate your space today.")
        self.assertEqual(code, 0)
        code, out, _ = run_tool("detector.py", GOOD_PIN)
        self.assertEqual(code, 0)
        self.assertIn("CLEAN", out)


class TestBeats(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.beats = import_tool("beats")

    GOOD = ("Page 1: A calm entryway in one weekend, 5 fixes\n"
            "Page 2: Hooks at two heights for coats and bags\n"
            "Page 3: A narrow bench that hides shoes\n"
            "Page 4: One basket per person, labelled\n"
            "Page 5: The finished entryway checklist to save\n")

    def test_good_sequence_ready(self):
        r = self.beats.check(self.GOOD)
        self.assertEqual(r["status"], "READY")
        self.assertEqual(len(r["beats"]), 5)

    def test_missing_payoff_flagged(self):
        r = self.beats.check(self.GOOD.replace(
            "The finished entryway checklist to save", "And then more hooks"))
        self.assertTrue(any("payoff" in i.lower() for i in r["issues"]))

    def test_overloaded_beat_flagged(self):
        r = self.beats.check(self.GOOD + "Page 6: " + "word " * 30 + "\n")
        self.assertTrue(any("words" in i for i in r["issues"]))

    def test_duplicate_beat_flagged(self):
        r = self.beats.check(self.GOOD + "Page 6: Hooks at two heights for coats and bags\n")
        self.assertTrue(any("repeats" in i for i in r["issues"]))

    def test_cli(self):
        code, out, _ = run_tool("beats.py", self.GOOD)
        self.assertEqual(code, 0)
        self.assertIn("READY", out)


SWIPE_TSV = ("title\tboard\timpressions\tsaves\toutbound_clicks\n"
             "Small kitchen storage\tKitchen\t10000\t400\t120\n"
             "Pretty kitchen\tKitchen\t10000\t100\t40\n"
             "Rental shelves\tRentals\t5000\t300\t90\n"
             "Tiny sample\tKitchen\t50\t20\t5\n")

HISTORY_TSV = ("date\tboard\ttype\timpressions\tsaves\tpin_clicks\toutbound_clicks\tscore\n"
               "2026-11-01\tKitchen\tpin\t10000\t400\t800\t120\t82\n"
               "2026-11-02\tKitchen\tpin\t8000\t280\t600\t80\t78\n"
               "2026-11-03\tKitchen\tidea\t6000\t420\t900\t30\t85\n"
               "2026-11-04\tRentals\tpin\t5000\t300\t500\t90\t80\n"
               "2026-11-05\tRentals\tpin\t4000\t120\t300\t40\t55\n"
               "2026-11-06\tKitchen\tpin\t9000\t180\t400\t50\t52\n"
               "2026-11-07\tRentals\tidea\t3000\t210\t450\t15\t88\n"
               "2026-11-08\tKitchen\tpin\t7000\t140\t350\t35\t58\n")


class TestSwipe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.swipe = import_tool("swipe")

    def test_ranked_by_save_rate(self):
        r = self.swipe.rank(self.swipe.read_rows(SWIPE_TSV), 200)
        self.assertEqual(r["ranked"][0]["title"], "Rental shelves")
        self.assertEqual(r["ranked"][0]["save_rate"], 60.0)

    def test_small_sample_separated(self):
        r = self.swipe.rank(self.swipe.read_rows(SWIPE_TSV), 200)
        self.assertEqual(len(r["small_sample"]), 1)
        self.assertEqual(r["small_sample"][0]["title"], "Tiny sample")

    def test_board_medians(self):
        r = self.swipe.rank(self.swipe.read_rows(SWIPE_TSV), 200)
        self.assertIn("Kitchen", r["board_median_save_rate"])

    def test_csv_input(self):
        rows = self.swipe.read_rows(
            "title,board,impressions,saves,outbound_clicks\n"
            "A,Kitchen,1000,50,10\n")
        self.assertEqual(rows[0]["saves"], 50.0)

    def test_cli(self):
        code, out, _ = run_tool("swipe.py", SWIPE_TSV)
        self.assertEqual(code, 0)
        self.assertIn("Rental shelves", out)


class TestAnalytics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.analytics = import_tool("analytics")

    def test_rates_by_board(self):
        r = self.analytics.analyse(self.analytics.read_rows(HISTORY_TSV))
        self.assertIn("Kitchen", r["by_board"])
        self.assertGreater(r["by_board"]["Kitchen"]["save_rate"], 0)

    def test_idea_saves_more_clicks_less(self):
        r = self.analytics.analyse(self.analytics.read_rows(HISTORY_TSV))
        self.assertGreater(r["by_type"]["idea"]["save_rate"],
                           r["by_type"]["pin"]["save_rate"])
        self.assertLess(r["by_type"]["idea"]["outbound_rate"],
                        r["by_type"]["pin"]["outbound_rate"])

    def test_score_check_available(self):
        r = self.analytics.analyse(self.analytics.read_rows(HISTORY_TSV))
        self.assertTrue(r["score_check"]["available"])
        self.assertTrue(r["score_check"]["paid_off"])

    def test_small_sample_warning(self):
        r = self.analytics.analyse(self.analytics.read_rows(
            "date\tboard\ttype\timpressions\tsaves\tpin_clicks\toutbound_clicks\n"
            "2026-11-01\tKitchen\tpin\t100\t5\t10\t2\n"))
        self.assertTrue(r["warnings"])

    def test_cli_json(self):
        code, out, _ = run_tool("analytics.py", HISTORY_TSV, "--json")
        self.assertEqual(code, 0)
        self.assertIn("by_board", json.loads(out))


TRENDS_TSV = ("topic\tinterest\tgrowth\tcompetition\tpillar\tpeak_month\n"
              "small kitchen storage\t80\t30\tmedium\tstorage\t1\n"
              "christmas table ideas\t90\t60\thigh\tseasonal\t12\n"
              "rental friendly shelves\t50\t45\tlow\trentals\t1\n"
              "generic home decor\t70\t-5\thigh\tdecor\t6\n")


class TestTrends(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trends = import_tool("trend_analyzer")

    def test_pillar_fit_helps(self):
        rows = self.trends.rank(self.trends.read_rows(TRENDS_TSV),
                                ["storage", "rentals"], 11)
        top = [r["topic"] for r in rows[:2]]
        self.assertIn("small kitchen storage", top)

    def test_seasonal_lead_rewarded(self):
        factor_early, _ = self.trends.seasonal_factor(12, 9)
        factor_late, _ = self.trends.seasonal_factor(12, 12)
        self.assertGreater(factor_early, factor_late)

    def test_cli(self):
        code, out, _ = run_tool("trend_analyzer.py", TRENDS_TSV,
                                "--pillars", "storage,rentals",
                                "--month", "11")
        self.assertEqual(code, 0)
        self.assertIn("ranked", out)


class TestPack(unittest.TestCase):
    def test_24_skills_with_core(self):
        skills = sorted(os.listdir(os.path.join(REPO, "skills")))
        self.assertEqual(len(skills), 24)
        self.assertIn("pin-core", skills)

    def test_skill_frontmatter(self):
        for name in os.listdir(os.path.join(REPO, "skills")):
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"),
                        encoding="utf-8").read()
            self.assertTrue(text.startswith("---\n"), name)
            self.assertIn("name: " + name, text)
            self.assertIn("description:", text)

    def test_skill_sections(self):
        for name in os.listdir(os.path.join(REPO, "skills")):
            if name == "pin-core":
                continue
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"),
                        encoding="utf-8").read()
            for section in ("## Before you write", "## Inputs",
                            "## Workflow", "## Output", "## Example",
                            "## Traps", "## What this skill does not do"):
                self.assertIn(section, text, "%s missing %s" % (name, section))

    def test_referenced_tools_exist(self):
        for name in os.listdir(os.path.join(REPO, "skills")):
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"),
                        encoding="utf-8").read()
            for tool in re.findall(r"tools/([a-z_]+\.py)", text):
                self.assertTrue(
                    os.path.exists(os.path.join(REPO, "tools", tool)),
                    "%s references missing %s" % (name, tool))

    def test_brand_memory_11_files(self):
        count = 0
        for _, _, files in os.walk(os.path.join(
                REPO, "shared", "brand-memory")):
            count += len([f for f in files if f.endswith(".md")])
        self.assertEqual(count, 11)

    def test_dimensions_weights_sum(self):
        dims = json.load(open(os.path.join(
            REPO, "intelligence", "scoring", "dimensions.json"),
            encoding="utf-8"))
        self.assertEqual(len(dims["scores"]), 7)
        self.assertAlmostEqual(
            sum(d["weight"] for d in dims["scores"].values()), 1.0)
        for d in dims["scores"].values():
            self.assertAlmostEqual(
                sum(c["weight"] for c in d["components"].values()), 1.0)

    def test_intelligence_specs_exist(self):
        for layer in ("hooks", "retention", "seo", "trends", "performance"):
            folder = os.path.join(REPO, "intelligence", layer)
            self.assertTrue(os.listdir(folder), layer)
            for f in os.listdir(folder):
                json.load(open(os.path.join(folder, f), encoding="utf-8"))

    def test_all_json_valid(self):
        for root, _, files in os.walk(REPO):
            if "assets" in root:
                continue
            for f in files:
                if f.endswith(".json"):
                    json.load(open(os.path.join(root, f), encoding="utf-8"))

    def test_nine_tools(self):
        tools = [f for f in os.listdir(os.path.join(REPO, "tools"))
                 if f.endswith(".py")]
        self.assertEqual(len(tools), 9)

    def test_plugin_files(self):
        plugin = json.load(open(os.path.join(
            REPO, ".claude-plugin", "plugin.json"), encoding="utf-8"))
        self.assertEqual(plugin["name"], "pinmind")
        market = json.load(open(os.path.join(
            REPO, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
        self.assertEqual(market["name"], "serayu-mind")
        self.assertEqual(market["plugins"][0]["name"], "pinmind")

    def test_readme_sections(self):
        text = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
        for section in ("assets/pinmind.png", "ko-fi.com/serayudigital",
                        "## What makes it different", "## Install",
                        "/plugin marketplace add serayudigital/pinmind",
                        "/plugin install pinmind@serayu-mind",
                        "## The skills", "## The tools", "## Tests",
                        "## What this will not do",
                        "## Repository layout", "## License",
                        "Developed by Serayu Digital",
                        "Smarter Agents. Better Social Media."):
            self.assertIn(section, text)

    def test_no_em_or_en_dash_in_public_text(self):
        for root, _, files in os.walk(REPO):
            if "assets" in root:
                continue
            for f in files:
                if f.endswith((".md", ".py", ".json")):
                    text = open(os.path.join(root, f),
                                encoding="utf-8").read()
                    self.assertNotIn("\u2014", text, f)
                    self.assertNotIn("\u2013", text, f)

    def test_no_other_platform_leftovers(self):
        banned = ("subreddit", "upvote", "karma", "thumbnail",
                  "chapter", "reels", "hashtag strategy")
        for name in os.listdir(os.path.join(REPO, "skills")):
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"),
                        encoding="utf-8").read().lower()
            for word in banned:
                if word == "thumbnail":
                    continue  # thumbnail size is native Pinterest talk
                self.assertNotIn(word, text, "%s contains %s" % (name, word))

    def test_placeholders_only_in_brand_memory_and_templates(self):
        for root, _, files in os.walk(REPO):
            rel = os.path.relpath(root, REPO)
            if rel.startswith(("shared/brand-memory", "shared/templates",
                               "assets", "tests")):
                continue
            for f in files:
                if f.endswith(".md") and f != "README.md":
                    text = open(os.path.join(root, f),
                                encoding="utf-8").read()
                    # Skills may mention {{placeholders}} and the
                    # {{your number}} flag as concepts, but must not
                    # contain unfilled template fields.
                    cleaned = text.lower().replace("{{your number}}", "")
                    self.assertNotIn("{{your", cleaned,
                                     os.path.join(rel, f))


if __name__ == "__main__":
    unittest.main(verbosity=1)
