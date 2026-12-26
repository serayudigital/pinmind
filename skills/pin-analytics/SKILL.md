---
name: pin-analytics
description: Read the user's Pinterest numbers back as a decision: save rate, outbound rate, board medians, format comparison, score-versus-outcome. Use monthly or after a campaign or season.
---

# pin-analytics

Numbers you collected, compared to each other, beat benchmarks nobody published for your niche. This skill turns the export into one recommendation and names small samples as small.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- History table: date, board, type, impressions, saves, Pin clicks, outbound clicks
- Draft scores for those Pins, if recorded
- The period and any seasonal context
- The decision the numbers must inform

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the table. Read save rate and outbound rate per 1,000 impressions, by board and by type.
2. Use board medians, not best Pins, to judge shelves. One outlier is a story, not a strategy.
3. Compare high-scored versus low-scored drafts if scores exist. If the score does not predict your outcomes, say so and adjust criteria.
4. Flag small samples explicitly. Under a few hundred impressions is a hint.
5. End with one recommendation and the next measurement that would prove it wrong.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rates by board and type, with sample sizes
- What the score did and did not predict for you
- One recommendation, stated as a decision
- The next measurement and review date

## Example

Idea Pins save at twice the rate of standard Pins but send almost no clicks. Recommendation: idea Pins for follows, standard Pins for traffic, judged next month on the same rates.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Celebrating totals on old Pins while new Pins stall
- Benchmarks invented from other niches
- Changing five things and crediting one
- Hiding small samples behind confident language

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       the numbers read back
tools/swipe.py                           collected Pins ranked by save rate
intelligence/performance/performance-model.json  metric definitions
```
