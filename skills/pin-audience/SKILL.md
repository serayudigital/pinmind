---
name: pin-audience
description: Read audience insights the user supplies - demographics, interests, boards savers keep - and turn them into pillar, board and title decisions. Use when the account has enough analytics to learn from.
---

# pin-audience

Audience insights tell you who is actually planning with your Pins, which is sometimes not who you imagined. This skill reads the user's own exported insights and changes decisions, not just dashboards.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Audience insights exported or copied by the user
- Top boards and Pins by saves for the same period
- The audience the account intended to serve
- Seasons and countries showing in the data

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Compare intended versus actual audience. Name the surprises plainly; they are the useful part.
2. Check interests against pillars. Adjacent interests are candidate angles; distant ones are noise or a warning.
3. Look at country and season signals before planning seasonal Pins, so the calendar matches the savers' hemisphere.
4. Turn findings into at most three decisions: a board, a phrase set, a format shift.
5. Update audience.md with what was learned, dated, so skills stop planning for the imagined saver.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Intended versus actual audience, stated plainly
- Three decisions the data supports
- Season and country notes for the calendar
- Updated audience notes ready to save

## Example

Insights show most savers planning rentals in another country with opposite seasons. The seasonal calendar flips, and titles gain the renter constraint they were missing.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Treating small-sample demographics as destiny
- Chasing every interest the dashboard lists
- Ignoring country data while planning seasonal content
- Collecting insights monthly and changing nothing

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       your numbers read back
intelligence/performance/performance-model.json  rates over totals
shared/brand-memory/audience.md          where learning is recorded
```
