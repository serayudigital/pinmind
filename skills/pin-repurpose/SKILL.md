---
name: pin-repurpose
description: Turn existing material - blog posts, videos, products, newsletters - into fresh Pins with new angles and images, without re-uploading duplicates. Use when the user has a back catalogue and wants Pinterest traffic from it.
---

# pin-repurpose

A back catalogue is a shelf of unpinned promises. Repurposing works when each Pin is a fresh angle on real value, not the same image and title wearing a new date.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The source material: posts, videos, products, with their URLs
- Which pieces already have Pins, and how those performed
- Images available per piece, and their rights
- The boards each piece could honestly belong to

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit the catalogue against the pillars. Pieces outside the pillars stay unpinned unless there is a stated reason.
2. For each chosen piece, find two or three saver angles: different constraint, occasion, or sub-topic, each with its own search phrase.
3. Brief a fresh image per angle. Same destination, new promise, new visual; never the identical Pin again.
4. Write titles and descriptions per angle with pin-title rules, then score the batch with tools/content_scorer.py.
5. Sequence publishing so one destination does not flood one board in a day; spread angles across boards and weeks.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- A repurpose map: source, angles, boards, destinations
- Draft titles and descriptions per angle, scored
- Image briefs with rights confirmed
- A publishing order that respects board coherence

## Example

One kitchen post becomes three Pins: renter storage, budget storage, and a checklist Pin, each to a different board, each with its own image. Same guide, three honest doors.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Re-uploading the identical Pin and calling it fresh
- Angles the source page does not actually cover
- Pinning every post ever written, including the off-pillar ones
- Titles copied from the blog headline, written for readers not searchers

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  score each angle
tools/hookscore.py                       rank angle titles
shared/templates/content-brief.md        one brief per Pin
intelligence/seo/seo-rules.json          fresh angles, honest phrases
```
