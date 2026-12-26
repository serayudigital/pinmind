---
name: pin-title
description: Write and rank Pin titles and descriptions around the saver's search phrase: keyword front-loaded, specific, honest about the payoff. Use when the user has a Pin idea and needs the words, or a title that is not earning saves.
---

# pin-title

On Pinterest the title is both the advertisement and the search index entry. Clever loses to specific: the saver's own phrase, early, with a constraint or number you own.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The topic and the destination the title must honestly describe
- The search phrase savers type, from the user's own research
- Any number, size, material or constraint the user owns
- Titles of theirs that already earned saves, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Collect the saver's vocabulary first: their project phrase, their constraint words, their occasion words. Industry terms are translated or dropped.
2. Draft titles in three families from shared/knowledge/hooks.json: numbered list, how-to, ideas-for. Each states the payoff; none withholds it.
3. Rank with tools/hookscore.py --keywords using the primary phrase. Inspect why the winner wins: phrase position, specificity, length.
4. Write the description to support, not repeat: supporting phrases in natural sentences, one CTA matched to the job.
5. Run tools/caption_linter.py for length, stuffing and bait. Rewrite any line it flags instead of arguing with it.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked titles with scores and the winner named
- The description that supports the winning title
- The primary phrase and where it sits in each line
- Any title killed for clickbait, with the honest rewrite

## Example

Weak: 'Kitchen dreams you will love'. Stronger: 'Small kitchen storage ideas for renters: 7 no-drill fixes'. The phrase, the audience and the constraint are all in the title.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword stuffing until the title reads like a tag list
- Withholding the point to force a click the page then disappoints
- Copying a competitor's exact title because it ranks for them
- A number in the title that the destination list does not match

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py                       titles, ranked
tools/caption_linter.py                  length, stuffing, bait checks
shared/knowledge/hooks.json              title families
intelligence/hooks/hook-patterns.json    what a title must promise
intelligence/seo/seo-rules.json          where searchable words go
```
