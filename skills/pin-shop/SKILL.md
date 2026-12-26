---
name: pin-shop
description: Plan product Pins and shopping presence honestly: catalogue readiness, product titles as search phrases, price honesty, seasonal product planning. Use when the user sells physical or digital products.
---

# pin-shop

Product Pins are search results with a price tag. Savers compare, save for later, and distrust surprises. This skill plans catalogue and titles so the product is findable and the price is never a trap.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/products.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The catalogue: products, prices, availability, destination pages
- Whether a product feed exists and its current state
- Seasons each product sells in, from the user's records
- Margins and stock honesty: what can actually be promoted

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit catalogue readiness: titles with saver phrases, accurate prices, availability that matches the shop, images with rights.
2. Rewrite product titles as search phrases plus the constraint: material, size, room, occasion.
3. Plan seasonal product Pins with lead time, ahead of search interest, using pin-seasonal.
4. Mix product Pins with idea Pins that teach; a profile of only price tags teaches savers to scroll past.
5. Score product drafts with tools/content_scorer.py --type product. Price surprises fail the honesty check.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Catalogue readiness audit with fixes
- Rewritten product titles, scored
- Seasonal product Pin calendar
- Idea-to-product Pin mix for the profile

## Example

A linen cushion becomes 'Washed linen cushion cover for a reading corner' with the real price in the feed, pinned ahead of the autumn refresh season, beside idea Pins that style it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Feed prices that differ from the shop at click time
- Product titles that are internal SKUs nobody searches
- Only product Pins, no ideas worth saving
- Promoting stock that cannot be fulfilled

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  score with --type product
shared/brand-memory/products.md          catalogue facts
intelligence/trends/trend-signals.json   seasonal product timing
shared/guidelines/platform-facts.md      product Pins and catalogues
```
