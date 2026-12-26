---
name: pin-keyword
description: Research the phrases savers actually type, from material the user collects: guided search words, related interests, their own analytics queries, Trends lookups. Use before titles, boards or a new pillar.
---

# pin-keyword

Keyword research on Pinterest is vocabulary research: the exact project phrases planners type. This skill builds that vocabulary from what the user collects by hand. It never scrapes.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The topic or pillar to research
- Phrases the user collected from guided search and related interests
- Queries from their own analytics, if available
- Trends observations for candidate phrases

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Sort collected phrases by saver intent: ideas, how-to, checklist, product, comparison. Intent decides the Pin format.
2. Mark constraint words: small, budget, rental, beginner, wedding, seasonal. Constraints are where specificity and saves live.
3. Map phrases to pillars and boards. A phrase with no board is either a new shelf or a topic to skip.
4. Rank candidates with tools/trend_analyzer.py using the user's collected numbers, pillar fit included.
5. Record the map in shared/state so titles stop starting from zero.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- A keyword map: phrase, intent, pillar, board
- Constraint words worth building Pins around
- Phrases to skip, with the reason
- The next five Pins the map suggests

## Example

Topic 'kitchen storage' becomes phrases by intent: ideas for small kitchens, how to organise a pantry, renter-friendly shelves. Each maps to a board and a format.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Researching phrases nobody in the niche actually types
- Copying a competitor's keyword list wholesale
- Volume numbers invented because a tool-shaped hole felt empty
- Phrases with no destination page to keep the promise

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py                  rank collected phrases
intelligence/seo/seo-rules.json          where phrases belong
intelligence/trends/trend-signals.json   rising phrases and crowding
shared/guidelines/platform-facts.md      search behaviour
```
