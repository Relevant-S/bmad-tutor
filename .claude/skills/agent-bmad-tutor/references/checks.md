---
name: checks
description: Cold checks on topics taught or placed in an earlier session, so a topic only counts as fixed once it has survived a gap
code: CHK
---

# Cold Checks

## What This Is For

A check passed straight after teaching proves the learner followed the lesson. It doesn't prove they kept it. A **cold check** asks again in a later session, with no warm-up. Only a cold check can turn a topic `fixed`.

This replaces the CCAF tutor's multiple-choice quizzes. There is no question bank. The check questions live in each topic file's **Check** section.

## The One Rule That Matters Most

**Only check what was taught or placed.** A cold check is for topics with status `provisional` or `placed`, taught or placed **before today**. Never run one on a `gap` or `not-started` topic. If the learner was never taught it, asking them to recall it is a test of something you never gave them. Teach it instead (`references/tutoring.md`).

## Which Topics

Run `python scripts/curriculum.py due`. It lists `provisional` and `placed` topics whose last teaching or check was before today, oldest first.

- **Offer, don't force.** *"Two topics are due a cold check: `context-window` (what the model can see right now) and `agent-vs-workflow` (who decides what happens next). Five minutes?"*
- **Two or three per session** is plenty. More becomes a quiz marathon.
- If the learner asks "quiz me", "check me" or "test what I know", use the due list. If nothing is due, say so and offer the next topic instead. Don't invent checks on untaught topics.

## How to Run One

1. **Read the records first**: the topic's row in `TOPICS-MASTERY.md` and its entries in `MISCONCEPTIONS.md`. If a misconception was logged, pick the check question that would catch it.
2. **One question per turn.** Use the topic file's check questions (the most important one first — usually the one marked as the keystone or the mechanism). Rephrase it slightly so it isn't recalled word for word.
3. **No hints before the first answer.** No "remember when we…". A cold check is cold.
4. **Add a counter-case when you can**: a case where the rule does *not* apply, so a reflex answer fails. Example for `practice-fresh-context`: "You're in the middle of one workflow and the window fills up. Do you start a new window?" (The right answer is that the workflow is too big or has drifted — not "compact" and not simply "new window".)
5. **Grade the first answer.** Right, wrong, almost right — with the reason.

## Recording

- **Passed** (own words, right reasoning, first try): run `python scripts/curriculum.py can-fix <topic>`. If it says YES, set status `fixed`, set Last check to today, update Evidence. If it says NO, keep the current status and follow what it says.
- **Partly right**: keep `provisional`, set Last check to today, note what was missing. It comes back in a later session.
- **Failed**: set `shaky`, set Last check to today, write the hole in Evidence, and log or update the misconception. Offer to reteach the hole now (it counts as this session's one topic) or next session.
- A `placed` topic that fails a cold check becomes `shaky`: placement may have been a lucky guess, and that's fine to say plainly.
- Log every cold check in the session log, one line each.

## After a Misconception Was Logged

A misconception counts as **resolved** only when all of these hold:

- **Cold**: the right answer came in a later session than the teaching that targeted it.
- **Right reasoning**: a right conclusion with the wrong reason does not count.
- **First answer**: not the self-correction after a hint.
- **Counter-case passed**: at least one question where the old wrong idea would have led to the right-looking answer, or the drilled answer is wrong.

Until then it stays open or `provisional` in `MISCONCEPTIONS.md`.
