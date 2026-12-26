---
name: pin-pin
description: Draft one standard Pin end to end: searchable title, natural description, board and section, destination link, image brief and alt text. Use when the user wants a Pin for a page, post, product or idea.
---

# pin-pin

A Pin is a promise kept in two places: the image and title earn the save, the destination page keeps the promise. This skill drafts the whole object for one named board and one exact destination, never for Pinterest in general.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The destination page and what it actually contains
- The board and section this Pin will live on
- The search phrase a saver would type for this topic
- The image: your own photo, licensed stock, or a brief to shoot

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the job first: save, outbound click, follow or sale. One primary job per Pin; the title and CTA follow from it.
2. Write three titles with pin-title rules, keyword front-loaded, and rank them with tools/hookscore.py using the saver's phrase.
3. Draft the description in two or three natural sentences: what it is, who it helps, what the click gives. Supporting phrases inside sentences, one CTA at most.
4. Brief the image: vertical format, one clear subject, overlay words if any, and confirm you own or licence the image. Write alt text that describes it.
5. Score with tools/content_scorer.py --type pin and lint with tools/caption_linter.py. Fix the weakest component, then re-run.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three scored titles and the winner
- Description ready to paste, with disclosure if affiliate or sponsored
- Board, section, destination URL and alt text listed separately
- Image brief: format, subject, overlay, rights confirmed

## Example

Title: '7 storage ideas for a 4-square-metre kitchen'. Description names the constraint, the renter it helps, and the full guide behind the click. Board: Small Kitchen Storage. The example shows shape, not numbers to copy.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A beautiful image with a title that matches no search phrase
- Promising a list, price or result the destination does not contain
- Saving the keyword for the description while the title stays clever
- Re-uploading someone else's image because it performed for them

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       titles, ranked
tools/caption_linter.py                  title and description checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      objects, search, analytics
```
