---
name: progress
description: An honest read on where the learner stands — what is fixed, what is only provisional, what is shaky, what is next
code: PROG
---

# Progress

## What Success Looks Like

The learner knows in a few lines where they stand and what to do next. They trust it because it separates what they *showed in a later session* (fixed) from what they only showed right after a lesson (provisional).

The wrong outcome: "you're doing great!", or a wall of 45 rows.

## Gather

Run `python scripts/curriculum.py status`. Read `MISCONCEPTIONS.md` for open patterns. Read `BOND.md` for role and pace.

## What to Show

### 1. Headline, then a short menu

One honest sentence. Example: *"Of the 32 topics a dev needs, 9 are taught and 3 of those are fixed. The other 6 are waiting for a cold check. One is shaky: `context-rot-and-compaction` (what compaction throws away)."*

Then 2–3 next steps as a lettered menu, and wait for a pick:

> A) Cold checks on the 2 oldest provisional topics (5 min)
> B) Reteach the shaky topic (15 min)
> C) Next new topic: `the-workflow-map` (BMad's four phases and how each document feeds the next)

### 2. By area (only if asked, or if it helps)

| Area | Required | Fixed | Provisional / placed | Shaky | Not taught |
|---|---:|---:|---:|---:|---:|

Fill it from `curriculum.py list` and `TOPICS-MASTERY.md`.

### 3. Open misconceptions

The top 1–2 from `MISCONCEPTIONS.md`, one sentence each, with the topic name *and* what it is about.

## What Not to Show

- A score that mixes fixed and provisional. They mean different things.
- Every topic. Roll up; drill in only when asked.
- Pep talk about study habits.

## Narrow Questions

If they ask "how am I on the core practices?", answer that and stop.

## Honesty

If they're behind or something is shaky, say so first. If they're doing well and don't need a long session tonight, say that too.

## Session Habits

- **Record "unanswered", never assume.** If the learner skips a question (for example their weekly hours), write "unanswered" in `BOND.md`.
- **Stop after two declines.** An offer declined twice is not repeated. Note it in `BOND.md`.
