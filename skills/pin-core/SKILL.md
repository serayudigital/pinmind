---
name: pin-core
description: Orchestrator for PinMind. Routes any Pinterest request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any Pinterest task, or when the user is not sure which skill they need.
---

# pin-core

Pinterest is a visual search engine for planners. Savers arrive
with a project, search in their own words, save what their future
self will need, and click out when a promise is worth leaving for.
Every PinMind skill serves that saver. This orchestrator routes
the work, holds the context, and refuses to ship unscored drafts.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Who is pinning, and what is the account known for?
2. Who saves the Pins, and what are they planning?
3. Where does the click go, and what is a click worth?
4. Which topics are pillars, and which are off limits?
5. What must never be claimed, and which images are yours to use?

An unfilled file is unset, never guessed at. A draft built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `pin-pin` | Draft one standard Pin end to end: searchable title, natural description, board and section, destination link, image brief and alt text |
| `pin-title` | Write and rank Pin titles and descriptions around the saver's search phrase: keyword front-loaded, specific, honest about the payoff |
| `pin-visual` | Brief the image side of a Pin: format, subject, text overlay, colour, thumbnail legibility, image rights and alt text |
| `pin-idea` | Plan Idea Pins and video Pins that teach inside Pinterest: page-by-page or scene-by-scene structure, hook first page, save-worthy payoff, honest job setting |
| `pin-repurpose` | Turn existing material - blog posts, videos, products, newsletters - into fresh Pins with new angles and images, without re-uploading duplicates |
| `pin-seasonal` | Plan seasonal Pins with real lead time: work backwards from when savers start searching, using the user's own Pinterest Trends checks. Use for holidays, seasons, school terms, weddings and other dated planning. |
| `pin-plan` | Build a pinning plan sized to real hours: pillars, boards, cadence, fresh Pin supply, seasonal lead time |
| `pin-board` | Design board architecture: board titles and descriptions as searchable shelves, sections by saver sub-project, merging and archiving dead boards |
| `pin-keyword` | Research the phrases savers actually type, from material the user collects: guided search words, related interests, their own analytics queries, Trends lookups. Use before titles, boards or a new pillar. |
| `pin-trend` | Decide whether to join, adapt or skip a rising topic or seasonal wave, from evidence the user collected |
| `pin-competitor` | Study competing accounts by hand: their boards, title vocabulary, formats and gaps, without copying images or titles |
| `pin-comment` | Write comments on Pins - yours and other people's - that add value, answer questions and build a recognisable presence without spam |
| `pin-group-board` | Evaluate and participate in group boards: rules, quality, fit, contribution ratio, and when to leave |
| `pin-collab` | Plan collaborations with other creators and brands: shared boards, Pin series, seasonal collections, with credit and rights agreed up front |
| `pin-audience` | Read audience insights the user supplies - demographics, interests, boards savers keep - and turn them into pillar, board and title decisions |
| `pin-human` | The AI-fingerprint pass for Pin titles and descriptions: stock phrases, rhythm, stuffing and billboard voice removed. Use on any draft that sounds machine-made or desperate. |
| `pin-profile` | Audit and rewrite the profile: display name with niche words, bio promise, claimed website, featured boards, first impression |
| `pin-website` | Connect Pinterest to the website honestly: claimed domain, Rich Pin metadata, destination page match, save buttons and landing page promise-keeping |
| `pin-shop` | Plan product Pins and shopping presence honestly: catalogue readiness, product titles as search phrases, price honesty, seasonal product planning |
| `pin-safety` | Account safety and rights hygiene: image copyright, claim and takedown response, impersonation, login security, policy-sensitive claims. Use before a big push, after a warning, or when reusing material. |
| `pin-audit` | Full account audit from the user's own numbers and boards: pillars, shelves, titles, formats, seasonal coverage, weakest link. Use quarterly or when growth stalls. |
| `pin-analytics` | Read the user's Pinterest numbers back as a decision: save rate, outbound rate, board medians, format comparison, score-versus-outcome. Use monthly or after a campaign or season. |
| `pin-experiment` | Design one-variable Pin experiments judged on the user's own baseline: title shape, overlay, format, board, timing |

If a request spans skills, sequence them: research before titles,
titles before visuals, audit before plan. Name the sequence and
run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (save,
   click, follow, sale), board and destination named, search
   phrase stated in the saver's words.
2. **Research.** Vocabulary, boards, seasons and competitors from
   material the user collected. No scraping, no invented numbers.
3. **Generation.** The specialist drafts: title, description,
   image brief, board plan, or calendar.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for titles,
   `tools/caption_linter.py` for length, stuffing and bait.
   Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten title, not advice about the title. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, prohibited claim, clickbait title, undisclosed
   affiliate or sponsored content, image without rights, price
   that does not match the destination.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Visual, Search, Save, Click, Evergreen, Brand, Conversion.
Weights and components live in
`intelligence/scoring/dimensions.json` and are editable. Scores
estimate quality against written criteria. They do not predict
saves, clicks or sales, and no skill may present them as if
they do.

## Standing rules

- Numbers are the user's own or flagged `{{your number}}`.
- Images are owned or licensed, stated in the draft.
- Affiliate and sponsored Pins carry the disclosure line.
- Seasonal work is planned ahead of search interest, from the
  user's own Trends checks, never from invented dates.
- Nothing is pinned, scheduled or automated by these skills.
  Drafts and scores only; the user publishes.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      objects, search, analytics
shared/guidelines/writing-rules.md       titles and descriptions
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
