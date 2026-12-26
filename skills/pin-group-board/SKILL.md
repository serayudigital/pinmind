---
name: pin-group-board
description: Evaluate and participate in group boards: rules, quality, fit, contribution ratio, and when to leave. Use when invited to a group board or considering starting one.
---

# pin-group-board

A group board lends you other people's shelves and savers, at the price of their rules and their quality. Join shelves that match your pillar, contribute like a regular, and leave shelves that dilute your profile.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The group board: topic, owner, rules, contributor count
- Recent Pins on the board, collected by the user
- How your Pins would fit the shelf's project
- Your current contribution capacity

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the rules before pinning anything: topic scope, frequency, self-promotion stance, image standards.
2. Judge shelf coherence. A board where anything goes teaches savers nothing and lends you nothing.
3. Plan contribution: your best on-topic Pins at a steady ratio, plus saving others' good Pins where the rules welcome it.
4. Watch quality over the first weeks. Spam creep is a reason to leave, stated politely.
5. If starting a board: name it with the saver phrase, write rules you will actually enforce, invite few and relevant.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Join, skip or leave decision with reasons
- Contribution plan: what, how often, which boards of yours feed it
- Rules summary in your own words
- Exit criteria agreed in advance

## Example

A renter-storage group board with strict topic rules and coherent Pins is worth joining; a general 'home ideas' board with product spam is not, whatever its follower count.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Pinning off-topic because the board has reach
- Flooding a shared shelf with your whole catalogue
- Ignoring rules until removed, then blaming the owner
- Staying on a spammy board because leaving feels like losing

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json     shelf coherence checks
shared/guidelines/platform-facts.md      group boards
tools/content_scorer.py                  board fit in the score
```
