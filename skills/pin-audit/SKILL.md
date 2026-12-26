---
name: pin-audit
description: Full account audit from the user's own numbers and boards: pillars, shelves, titles, formats, seasonal coverage, weakest link. Use quarterly or when growth stalls.
---

# pin-audit

An audit is a diagnosis, not a report card. This skill reads boards, titles and rates together and names the one constraint holding the account back.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Analytics export for a stated period: Pins, boards, impressions, saves, outbound clicks
- Current board list with titles and Pin counts
- Recent Pin titles, collected by the user
- The goal the account is actually pursuing

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py for rates by board and type. Totals are context; rates are evidence.
2. Audit boards against the rubric and pillars: shelves that earn, shelves that dilute, phrases uncontested.
3. Sample recent titles against pin-title rules: phrase position, specificity, clickbait drift.
4. Check format mix and seasonal coverage against the calendar the audience lives by.
5. Name the weakest link and the single fix sequence for the next month. Everything else is a list.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Diagnosis: the constraint, with evidence
- Board and title findings, ranked by impact
- Format and seasonal gaps
- One fix sequence for the next month

## Example

Audit shows strong save rates on two boards, near-zero outbound clicks, and landing pages that bury the promise. The constraint is the website chain, not more Pins.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Auditing totals while ignoring rates and Pin age
- Twenty recommendations with no order or owner
- Comparing against giant accounts instead of your own baseline
- Skipping the destination pages where clicks die

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       rates by board and type
shared/knowledge/profile_rubric.json     board and profile checks
tools/caption_linter.py                  title sample checks
intelligence/performance/performance-model.json  reading numbers
```
