---
name: pin-seasonal
description: Plan seasonal Pins with real lead time: work backwards from when savers start searching, using the user's own Pinterest Trends checks. Use for holidays, seasons, school terms, weddings and other dated planning.
---

# pin-seasonal

Seasonal savers plan early: the wedding board starts months before the wedding. A seasonal Pin published at the peak is late. This skill builds the calendar backwards from search behaviour the user verifies.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The season or event and its date in the audience's country
- Pinterest Trends observations the user collected for the phrases
- Seasonal products or pages that will be ready, and when
- Last year's seasonal Pins and their numbers, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the phrases savers use for this season and note, from the user's Trends checks, when interest starts rising. No data, no dates invented: mark it to verify.
2. Work backwards: publish window ahead of the rise, production before that, destination pages ready before publishing.
3. Split the plan into evergreen core Pins that live all year and seasonal Pins that spike and sleep.
4. Draft titles with the season and the constraint together: occasion plus budget, room, or timeline.
5. Score the batch and set a review date after the season to read saves and clicks honestly.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- A seasonal calendar: phrases, rise window, publish window
- Evergreen versus seasonal split for the topic
- Draft titles per seasonal angle, scored
- A post-season review date and what to measure

## Example

For a December holiday, the plan starts when the user's Trends check shows searches rising in early autumn, not in December. The calendar is built from that observation.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Publishing at the peak and calling Pinterest slow
- Inventing trend dates instead of checking Trends for the niche
- Seasonal Pins pointing at pages that are not ready yet
- Deleting seasonal Pins after the season instead of letting them sleep and wake

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  rank collected seasonal topics
intelligence/trends/trend-signals.json   seasonal lead and evergreen core
tools/content_scorer.py                  evergreen dimension in the score
shared/guidelines/platform-facts.md      seasonal search behaviour
```
