---
name: pin-idea
description: Plan Idea Pins and video Pins that teach inside Pinterest: page-by-page or scene-by-scene structure, hook first page, save-worthy payoff, honest job setting. Use when the user wants multi-page or moving Pins.
---

# pin-idea

Idea and video Pins earn saves and follows more than outbound clicks, because the teaching happens on Pinterest. Plan them as a small lesson a planner keeps, not as an advert with pages.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The one thing the Pin teaches, in one sentence
- The steps, pages or scenes the user can actually show
- Whether a destination link matters, or the job is saves and follows
- Footage or photos available, and their rights

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Set the job honestly: saves and follows first. If the real goal is traffic, a standard Pin usually serves it better; say so.
2. Structure the sequence: hook page stating the outcome, one step per page, payoff page with the finished result or checklist.
3. Write overlay text per page at thumbnail legibility. Each page must earn the swipe to the next.
4. Check the sequence with tools/beats.py: hook first, payoff last, no page overloaded.
5. Score with tools/content_scorer.py --type idea and fix the weakest component before producing anything.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Page-by-page or scene-by-scene plan with overlay text
- The hook page and payoff page written out in full
- Job statement: saves, follows, or clicks, and why this format
- Production notes: shots needed, rights, captions

## Example

Page 1: 'A calm entryway in one weekend'. Pages 2 to 5: one fix each, shown. Last page: the checklist to save. The lesson is complete inside the Pin.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- An advert chopped into pages with the value withheld for the click
- Ten steps crammed into three pages nobody can follow
- Music and motion covering the fact that nothing is taught
- Expecting outbound traffic from a format built to keep people in

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py                           sequence and page checks
tools/content_scorer.py                  score with --type idea
intelligence/retention/retention-patterns.json  page-by-page keeping
shared/guidelines/platform-facts.md      Idea and video Pins
```
