---
name: pin-human
description: The AI-fingerprint pass for Pin titles and descriptions: stock phrases, rhythm, stuffing and billboard voice removed. Use on any draft that sounds machine-made or desperate.
---

# pin-human

Pin text is short, so every stock phrase shows. This skill strips the billboard voice and gives the words back to the person in voice.md, without losing the search phrase.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The draft title and description
- Voice habits and never-words from voice.md
- The primary search phrase that must survive the pass

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py to see the fingerprint signals, then tools/humanizer.py for the mechanical replacements.
2. Read the title aloud. If you would not say it to a saver, rewrite it in your spoken words, phrase intact.
3. Cut intensifiers that promise instead of describe: stunning, ultimate, effortless. Replace with the specific thing.
4. Check the description reads as sentences a person wrote, with one CTA at most.
5. Re-score. Humanising that kills the search phrase is not finished.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Cleaned title and description
- What was removed and why, briefly
- Detector signals before and after
- Score after the pass, weakest component named

## Example

Before: 'Unlock stunning small kitchen secrets effortlessly'. After: '7 storage fixes for a small rental kitchen'. Same shelf, human words, phrase intact.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Swapping one stock phrase for another
- Removing the search phrase in the name of style
- Adding fake personality: slang the account never uses
- Leaving 'save this pin' bait because it sometimes works

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/humanizer.py                       stock phrase replacement
tools/detector.py                        fingerprint signals
shared/knowledge/slop.json               the phrase list
shared/brand-memory/voice.md             the voice to return to
```
