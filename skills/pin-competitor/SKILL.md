---
name: pin-competitor
description: Study competing accounts by hand: their boards, title vocabulary, formats and gaps, without copying images or titles. Use when entering a niche or when saves stall.
---

# pin-competitor

Competitors show you the vocabulary savers already respond to and the shelves nobody has built. Study is allowed; copying is not. This skill reads accounts the user collects and turns them into honest gaps.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/competitors.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Accounts to study, chosen by the user
- Their board names and title patterns, collected by hand
- Formats they use: standard, idea, video, product
- Any public numbers the user noted, labelled as noted

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Map their shelves: board titles reveal the phrases they contest and the projects they serve.
2. Note title vocabulary and constraints they use, as vocabulary, never as titles to reuse.
3. Find the gaps: audiences, constraints, budgets or formats they ignore that fit your positioning.
4. Check your own boards against the map. Overlap is fine; sameness is the problem.
5. Write the findings into competitors.md so the next skill starts informed.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Competitor shelf map: boards, phrases, formats
- Gaps that fit your positioning, ranked
- Vocabulary worth contesting, in your own words
- What you will not copy, stated plainly

## Example

Three big accounts serve homeowners with big kitchens; none serve renters. The gap becomes a board, a pillar angle, and titles in renter vocabulary.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Scraping or automating collection; this is hand study only
- Copying images or titles because they perform
- Chasing a giant account's exact shelf with a fraction of the material
- Treating noted public numbers as benchmarks for your account

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/competitors.md       where findings live
tools/swipe.py                           rank collected Pins by save rate
intelligence/trends/trend-signals.json   crowding judged by hand
shared/guidelines/platform-facts.md      house rules
```
