---
name: pin-visual
description: Brief the image side of a Pin: format, subject, text overlay, colour, thumbnail legibility, image rights and alt text. Use when the user has the words but the Pin does not stop a thumb, or before a photo shoot or design session.
---

# pin-visual

Savers meet the image first and the title second, at thumbnail size, in a feed of strangers. This skill makes the visual carry its half of the promise without borrowing images you have no rights to.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The Pin's job and title, so the image promises the same thing
- Images available: own photos, licensed stock, or a shoot to plan
- Brand colours, type and overlay habits from visual-guidelines.md
- Where the Pin will sit: board, season, neighbouring Pins

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the one subject. If the brief needs two subjects, it is two Pins.
2. Choose format on purpose: vertical 2:3 as the working default, video only when motion teaches something a still cannot.
3. Decide overlay: few words repeating the promise, readable at feed size, or none because the image speaks. Never overlay the whole title.
4. Confirm rights in writing: own photo, licence, or permission. No rights, no Pin, however perfect the image.
5. Write alt text describing the image for someone who cannot see it, then check the brief against the thumbnail test in visual-guidelines.md.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Image brief: subject, format, composition, overlay words
- Rights line: source and licence, stated plainly
- Alt text ready to paste
- A thumbnail test note: what reads at feed size and what does not

## Example

Brief: one open drawer, labelled jars, overlay '7 small-kitchen fixes', alt text describing the drawer and jars. The subject is the storage, not the whole kitchen.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Text so small it vanishes at feed size, or so much it covers the subject
- Stock perfection that savers distrust because no home looks like that
- Before-and-after with different light pretending to be one change
- Using a found image because repinning exists; re-uploading is different

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/visual-guidelines.md  format, palette, thumbnail test
tools/content_scorer.py                  visual dimension in the score
intelligence/retention/retention-patterns.json  being kept and revisited
shared/guidelines/platform-facts.md      formats and house rules
```
