---
name: pin-experiment
description: Design one-variable Pin experiments judged on the user's own baseline: title shape, overlay, format, board, timing. Use when the user wants to learn instead of guess.
---

# pin-experiment

Pinterest experiments are slow because Pins live long. Design them cleanly: one variable, enough Pins per side, rates as the judge, and a decision date agreed before publishing.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `pin-core` instead of writing around the gap.

## Inputs

- The question: what decision will this experiment inform
- Baseline rates from the user's analytics
- Material for both variants, same topics
- How long the user can wait before deciding

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the hypothesis in saver terms: renters save constraint titles more than style titles.
2. Change one variable. Same topics, same boards, same destination quality on both sides.
3. Plan enough Pins per side that one outlier cannot decide it, and spread publishing across days.
4. Judge on save rate and outbound rate per 1,000 impressions after the agreed window, using tools/analytics.py.
5. Record the result in the title bank or board notes, including when the answer is 'no difference'.

## Output

Return the PinMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment design: hypothesis, variable, sides
- Publishing plan that keeps the test clean
- Judging metrics and decision date
- Where the result will be recorded

## Example

Ten Pins with overlay text against ten without, same pillar, judged on save rate after a month. The loser is retired without drama.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing title, image and board at once, then guessing the cause
- Deciding after two days on a platform where Pins live for months
- One Pin per side and a confident conclusion
- Experiments with no decision attached to the answer

## What this skill does not do

- It does not pin, schedule or automate anything. It produces
  drafts and scores; the user publishes under their own account.
- It does not scrape Pinterest or read a private account. Research
  works from what the user collects by hand.
- It does not predict saves, clicks or sales, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py                       judge on rates
tools/content_scorer.py                  keep draft quality equal
intelligence/performance/performance-model.json  small-sample honesty
```
