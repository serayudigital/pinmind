<p align="center">
  <img src="assets/pinmind.png" alt="PinMind - Pinterest intelligence &amp; agent skills" width="100%">
</p>

# PinMind

**Pinterest intelligence & agent skills.**

A Pinterest toolkit that scores what it produces. Not a generator
that hands you a Pin - a set of skills that hand you a draft, the
scores that say where it is weak, and the one thing to fix next.
Built for planners, not scrollers: titles written in the saver's
search words, boards built as searchable shelves, seasonal Pins
planned ahead of search interest, and a save treated as what it
is - a plan, not applause.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who is pinning, which
shelves you own, what you sell, what you may not claim, which
images are yours to use, and what your best Pins looked like.

Every skill reads them. The result is that no skill ever asks
"whose account is this?" twice, and a Pin, a board description
and a comment sound like the same person. Product facts live in
one file, so a price is never stated from memory on a product Pin.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Visual,
Search, Save, Click, Evergreen, Brand, Conversion - each broken
into weighted components. Search and Save are this platform's
disciplines: the saver's phrase front-loaded in the title, and
something worth keeping for a future plan. A clickbait title, an
undisclosed affiliate Pin, or an image without rights fails
validation outright; it is not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what a title must promise, why a
Pin gets kept and revisited, where the searchable words go, how
seasonal search interest rises before the season, and what save
rate means compared to outbound rate.

### It reads your own numbers back

3 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your history - board, type,
impressions, saves, outbound clicks - and answers which shelves
earn keeping, whether Idea Pins save more but click less **for
you**, and whether higher draft scores actually paid off.
`swipe.py` ranks collected Pins by saves per 1,000 impressions,
with board medians and small samples named as small.
`trend_analyzer.py` ranks the phrases you collected against
interest, growth, competition, pillar fit and seasonal lead time.

None has a benchmark in it, because there is no published
benchmark for a good save rate in your niche. They compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a clickbait title, an undisclosed affiliate link, or an
image you do not have rights to.

---

## Install

```bash
/plugin marketplace add serayudigital/pinmind
/plugin install pinmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/pinmind
```

Then set up your brand memory - ten minutes, and it is the
difference between drafts you pin and drafts you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `pin-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `pin-pin` | Draft one standard Pin end to end: searchable title, natural description, board and section, destination link, image brief and alt text |
| `pin-title` | Write and rank Pin titles and descriptions around the saver's search phrase: keyword front-loaded, specific, honest about the payoff |
| `pin-visual` | Brief the image side of a Pin: format, subject, text overlay, colour, thumbnail legibility, image rights and alt text |
| `pin-idea` | Plan Idea Pins and video Pins that teach inside Pinterest: page-by-page or scene-by-scene structure, hook first page, save-worthy payoff, honest job setting |
| `pin-repurpose` | Turn existing material - blog posts, videos, products, newsletters - into fresh Pins with new angles and images, without re-uploading duplicates |
| `pin-seasonal` | Plan seasonal Pins with real lead time: work backwards from when savers start searching, using the user's own Pinterest Trends checks. Use for holidays, seasons, school terms, weddings and other dated planning. |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `pin-plan` | Build a pinning plan sized to real hours: pillars, boards, cadence, fresh Pin supply, seasonal lead time |
| `pin-board` | Design board architecture: board titles and descriptions as searchable shelves, sections by saver sub-project, merging and archiving dead boards |
| `pin-keyword` | Research the phrases savers actually type, from material the user collects: guided search words, related interests, their own analytics queries, Trends lookups. Use before titles, boards or a new pillar. |
| `pin-trend` | Decide whether to join, adapt or skip a rising topic or seasonal wave, from evidence the user collected |
| `pin-competitor` | Study competing accounts by hand: their boards, title vocabulary, formats and gaps, without copying images or titles |

### Engagement

| Skill | What it does |
| --- | --- |
| `pin-comment` | Write comments on Pins - yours and other people's - that add value, answer questions and build a recognisable presence without spam |
| `pin-group-board` | Evaluate and participate in group boards: rules, quality, fit, contribution ratio, and when to leave |
| `pin-collab` | Plan collaborations with other creators and brands: shared boards, Pin series, seasonal collections, with credit and rights agreed up front |
| `pin-audience` | Read audience insights the user supplies - demographics, interests, boards savers keep - and turn them into pillar, board and title decisions |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `pin-human` | The AI-fingerprint pass for Pin titles and descriptions: stock phrases, rhythm, stuffing and billboard voice removed. Use on any draft that sounds machine-made or desperate. |
| `pin-profile` | Audit and rewrite the profile: display name with niche words, bio promise, claimed website, featured boards, first impression |
| `pin-website` | Connect Pinterest to the website honestly: claimed domain, Rich Pin metadata, destination page match, save buttons and landing page promise-keeping |
| `pin-shop` | Plan product Pins and shopping presence honestly: catalogue readiness, product titles as search phrases, price honesty, seasonal product planning |
| `pin-safety` | Account safety and rights hygiene: image copyright, claim and takedown response, impersonation, login security, policy-sensitive claims. Use before a big push, after a warning, or when reusing material. |
| `pin-audit` | Full account audit from the user's own numbers and boards: pillars, shelves, titles, formats, seasonal coverage, weakest link. Use quarterly or when growth stalls. |
| `pin-analytics` | Read the user's Pinterest numbers back as a decision: save rate, outbound rate, board medians, format comparison, score-versus-outcome. Use monthly or after a campaign or season. |
| `pin-experiment` | Design one-variable Pin experiments judged on the user's own baseline: title shape, overlay, format, board, timing |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type pin --keywords "small kitchen storage,renters"

# titles, ranked against the saver's search phrase
python3 tools/hookscore.py titles.txt --keywords "small kitchen storage"

# the Pin checks: length, stuffing, bait, board, link, alt text
python3 tools/caption_linter.py draft.txt --keywords "small kitchen storage"

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# Idea Pin and video Pin sequence checks
python3 tools/beats.py sequence.txt

# collected Pins, ranked by save rate
python3 tools/swipe.py captured.tsv

# your own history, read back
python3 tools/analytics.py history.tsv

# the phrases you collected, ranked with seasonal lead time
python3 tools/trend_analyzer.py trends.tsv --pillars "storage,rentals" --month 9
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, a
clickbait title, a missing destination link, or affiliate
content without disclosure. That makes it usable as a gate, not
just a report.

---

## Tests

```bash
python tests/test_tools.py
```

64 tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing weak titles and drafts, and
  they cannot tell you which of two good Pins wins. Nothing that
  reads text can, because that is decided by savers, seasons,
  and the shelf it lands on.
- **It does not fabricate.** No invented saves, sales, prices or
  credentials under your name. Not even as a placeholder that
  looks plausible. If a number is needed and you did not supply
  it, the draft ships with `{{your number}}` in it and a flag.
- **It does not scrape Pinterest.** No scraping, no automation,
  no access to a private account. The research skills work from
  phrases, boards and numbers you collect yourself.
- **It does not pin or schedule.** It produces drafts and scores.
  You publish under your own account.
- **It does not steal images.** Repinning is native; re-uploading
  someone else's image as your own is not, and the skills check
  rights before drafting around a picture.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/pinmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + pin-core as the orchestrator
│   ├── pin-core/                the orchestrator
│   ├── pin-pin/  pin-title/  pin-visual/  pin-idea/
│   ├── pin-board/ pin-keyword/ pin-seasonal/ pin-shop/
│   ├── pin-audit/ pin-analytics/ pin-safety/ pin-profile/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               title families, profile rubric, slop lexicon
│   ├── templates/               brief, title bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       64 tests, standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
