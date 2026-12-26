---
name: pin-trend
description: Decide whether to join, adapt or skip a rising topic or seasonal wave, from evidence the user collected. Use when something is suddenly everywhere and the user feels the pull.
---

# pin-trend

Trends on Pinterest are planning waves, not news spikes. Joining late with a copy earns little; adapting early to your pillar can earn saves for seasons. This skill makes the call from evidence, not FOMO.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The topic and where the user saw it rising
- Trends observations or analytics the user collected
- How the topic touches the pillars, honestly
- Material and destination pages that could support it

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the evidence plainly: what was observed, where, and how strong it is. Vibes are labelled vibes.
2. Test pillar fit. A trend outside the pillars needs an exceptional reason, because off-shelf Pins confuse savers and the profile.
3. Find the adaptation: your constraint, audience or format on the topic, not a copy of the Pins already winning.
4. Check timing against seasonal lead: early enough to be found, or already peaking?
5. Decide join, adapt or skip, with the review date that will judge the decision.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The decision with its evidence stated
- The adapted angle if joining, scored
- Timing note against the seasonal wave
- Review date and the numbers that will judge it

## Example

A rising colour trend becomes one Pin series in the account's small-space pillar, published ahead of the season, instead of twenty copies of the same room.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Joining because everyone else is, with no pillar fit
- Copying the winning Pin's image and title shape exactly
- Inventing trend strength nobody measured
- No review date, so the lesson is never collected

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  rank the collected topics
intelligence/trends/trend-signals.json   signals and crowding
tools/content_scorer.py                  score the adapted angle
shared/brand-memory/content-pillars.md   the fit test
```
