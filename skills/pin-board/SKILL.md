---
name: pin-board
description: Design board architecture: board titles and descriptions as searchable shelves, sections by saver sub-project, merging and archiving dead boards. Use when boards are messy, duplicated, or named for the owner instead of the saver.
---

# pin-board

Boards are shelves in a search engine. A saver finds a board by its title words and trusts it by its coherence. This skill names shelves in the saver's language and keeps each one about one planning project.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- Current boards with Pin counts and any save numbers
- The pillars and the audience's project phrases
- Boards that are personal, duplicated or dead
- Group boards the account belongs to

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit each board against the rubric in shared/knowledge/profile_rubric.json: title keyword, description, sections, coherence, freshness.
2. Rename shelves with saver phrases: the project and constraint, not a cute private name. Keep brand voice inside the phrase.
3. Write board descriptions in sentences: who it helps, what is inside, what to save first.
4. Design sections by sub-project the saver recognises, not by upload date or source.
5. Decide merges and archives honestly. A dead board dilutes the profile; archiving is housekeeping, not failure.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Board map: keep, rename, merge, archive, create
- New titles and descriptions ready to paste
- Section structure per board
- The order boards should appear on the profile

## Example

Board 'Home inspo' becomes 'Small Apartment Storage Ideas', description naming renters and no-drill fixes, sections by room. Same Pins, findable shelf.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Board titles only the owner understands
- One board holding five unrelated projects because pinning was easy
- Sections named by month, useless to a planner
- Keeping dead boards on the profile out of sentiment

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json     board checks
intelligence/seo/seo-rules.json          board titles are searchable
tools/content_scorer.py                  score with --type board
shared/guidelines/platform-facts.md      boards and sections
```
