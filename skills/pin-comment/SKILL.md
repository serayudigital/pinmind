---
name: pin-comment
description: Write comments on Pins - yours and other people's - that add value, answer questions and build a recognisable presence without spam. Use when savers ask questions or the user wants to participate beyond pinning.
---

# pin-comment

Comments are a small room on Pinterest, but they are where trust is checked: questions about materials, sizes, sources. Answer like the person behind the board, and never treat another account's Pin as your billboard.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The Pin and the comment thread, copied by the user
- The question or point to respond to
- Facts only the user has: materials, sizes, sources, prices
- Whether the Pin is theirs, affiliate, or someone else's

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the thread first. Answer the actual question before adding anything of yours.
2. Add one useful thing: a measurement, a source, a caveat, a cheaper alternative honestly named.
3. On your own Pins, pin the helpful answer where the platform allows and keep tone identical to the board's voice.
4. On other people's Pins, no links to your content unless asked. Presence first, promotion never by ambush.
5. Disclose affiliation in the comment itself when it exists.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The comment ready to paste
- A shorter variant for repeat questions
- Disclosure line placed where readers see it
- Questions to expect next, with honest answers ready

## Example

Saver asks if the shelf works in a rental. Answer: the brackets used, the wall type, what to check with a landlord. No link, because none was asked for.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Dropping your link under a stranger's Pin
- Answering a question nobody asked to advertise
- Arguing with a saver about taste
- Promising results in comments you would not put in a title

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/caption_linter.py                  bait and claim checks
shared/brand-memory/voice.md             how you sound in public
shared/guidelines/writing-rules.md       honesty in short text
```
