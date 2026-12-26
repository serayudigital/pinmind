---
name: pin-profile
description: Audit and rewrite the profile: display name with niche words, bio promise, claimed website, featured boards, first impression. Use when the profile does not match the boards, or before outreach and collaborations.
---

# pin-profile

A profile visit is a saver deciding whether this account belongs on their planning shelf. Name, bio and featured boards must tell one story in seconds.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Current display name, username, bio and cover choices
- Featured boards and the order boards appear
- Claimed website and connected accounts status
- The one thing the account wants to be known for

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit against shared/knowledge/profile_rubric.json: searchable name, bio promise, claimed website, cover boards, pinned promise.
2. Rewrite the display name: brand plus niche words a saver searches, without stuffing.
3. Rewrite the bio as a promise: who the Pins help, what to save, where the click goes.
4. Choose featured boards as the strongest shelves, ordered by the saver's projects, not by creation date.
5. Score the profile draft with tools/content_scorer.py --type profile and fix the weakest component.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Profile audit with each rubric check marked
- New display name and bio ready to paste
- Featured board order with reasons
- Claimed website status and next step if unclaimed

## Example

Name: 'Mara - Small Apartment Storage'. Bio promises renter-friendly fixes and a weekly checklist. Featured boards lead with the renter shelf, not the experiment.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A display name that is only a brand nobody searches yet
- Bio listing services instead of the saver's project
- Featured boards chosen by recency, including dead ones
- Unclaimed website while Pins link to the domain anyway

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json     profile checks
tools/content_scorer.py                  score with --type profile
intelligence/seo/seo-rules.json          name and bio words
```
