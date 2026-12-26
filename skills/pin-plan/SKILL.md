---
name: pin-plan
description: Build a pinning plan sized to real hours: pillars, boards, cadence, fresh Pin supply, seasonal lead time. Use when the user wants a system instead of random pinning.
---

# pin-plan

Pinterest rewards a steady supply of fresh, searchable Pins on coherent boards, planned around seasons. This skill sizes that system to the hours and material the user actually has.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Hours per week honestly available for Pinterest
- Material supply: posts, products, photos, and their rate
- Current boards and which ones earn saves
- Seasons that matter to the audience

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Start from pillars and boards, not from a posting quota. Each pillar names its boards and its share of Pins.
2. Count fresh Pin supply: new angles on existing material plus genuinely new pieces. The cadence is whatever that supply sustains without duplicates.
3. Lay seasonal lead time over the year using pin-seasonal, so production starts before search interest.
4. Set the review rhythm: monthly analytics read with pin-analytics, quarterly board audit with pin-audit.
5. Write the plan as weeks a tired person could still follow. A plan that needs heroics is a wish.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Pillar and board map with shares
- A sustainable cadence with its supply maths shown
- Seasonal production windows across the year
- Review rhythm and the numbers each review reads

## Example

Plan: three pillars, six boards, fresh Pins from two new pieces and four repurposed angles a week, seasonal production starting a season ahead. Sized to the stated hours, not to envy.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Copying a big account's cadence with a tenth of their material
- Quota first, quality later, duplicates filling the gaps
- No seasonal lead time, so every season starts late
- A plan with no review date, so nothing is ever learned

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       the monthly numbers read
tools/trend_analyzer.py                  seasonal topic ranking
intelligence/trends/trend-signals.json   lead time and evergreen core
shared/brand-memory/content-pillars.md   pillars the plan serves
```
