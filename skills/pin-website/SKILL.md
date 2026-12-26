---
name: pin-website
description: Connect Pinterest to the website honestly: claimed domain, Rich Pin metadata, destination page match, save buttons and landing page promise-keeping. Use when clicks disappoint or Rich Pins do not appear.
---

# pin-website

The outbound click is where Pinterest pays, and where broken promises are punished. This skill checks the chain from Pin promise to landing page, and the metadata that makes Rich Pins possible.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The domain and whether it is claimed
- Destination pages Pins link to, with their metadata state
- Where clicks land versus what Pins promise
- Analytics the user has for outbound clicks and landing behaviour

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Verify the claimed website and connected accounts. Unclaimed means Pins from the domain float free of the profile.
2. Check Rich Pin metadata on key templates: article, product or recipe fields present and accurate, prices matching the page.
3. Walk the promise chain for top Pins: title promise, landing headline, first screen. Mismatch is fixed on whichever side is lying.
4. Check save buttons and image metadata on the site so visitors' saves carry good titles and descriptions.
5. List fixes by click impact, not by technical elegance.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Claim and metadata status, plainly stated
- Promise-chain mismatches with the fix per Pin
- Rich Pin readiness per template
- Prioritised fix list for the website

## Example

A Pin promises a printable checklist; the landing page buries it under three popups. The fix is the page, not the Pin, and outbound rate is the judge.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Rich Pin metadata with prices the page no longer charges
- Pins linking to a homepage instead of the promised page
- Save buttons that pull the wrong image or no title
- Blaming Pinterest for clicks a slow landing page wasted

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       outbound rate by board and type
intelligence/performance/performance-model.json  click metrics
shared/guidelines/platform-facts.md      Rich Pins and claimed sites
```
