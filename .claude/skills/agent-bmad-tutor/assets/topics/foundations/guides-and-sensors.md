# Guides and sensors

**Tier 3** · introduces: guide, sensor, feedforward, feedback, computational, inferential · builds on: verification-and-ground-truth, harness

Marked optional for BA and PM learners. For a Dev it is the vocabulary that makes every quality mechanism in BMad legible as one system rather than a pile of separate steps.

## Hook

Your agent keeps making the same mistake — using the wrong logging pattern, say. You correct it. Next session, it does it again.

Ask them what to do about it. Most people answer "tell it again, more firmly." There are two better answers, and the difference between them is the topic.

## Explain

**Two directions of control:**

- A **guide** works before the fact — **feedforward**. It steers the agent so the mistake is less likely to happen at all. A convention in the project instruction file, a skill describing how to do the thing correctly.
- A **sensor** works after the fact — **feedback**. It observes what the agent produced and reports a problem so it can self-correct. A linter, a test suite, a review step.

**You need both.** Guides only, and the agent follows rules with no idea whether they worked. Sensors only, and it repeats the same mistake forever, catching it each time and never learning. The pair is what makes the system converge.

**Two kinds of execution, cutting across both:**

- **Computational** — deterministic code. Tests, linters, type checkers. Milliseconds to seconds, same answer every time, cheap enough to run constantly.
- **Inferential** — a model making a judgment. A code review agent, an LLM asked whether an implementation matches its requirement. Slower, more expensive, non-deterministic — and able to assess meaning, which no linter can.

**Use computational wherever the question has a determinate answer**, and by `verification-and-ground-truth` that is the strongest evidence available. Reach for inferential only where judgment is genuinely required — whether the code does what the story asked, whether an abstraction is reasonable. Spending a model on something a linter answers is slow, expensive and less reliable.

**Back to the hook.** The right answer is both: a guide so the correct pattern is stated where it gets loaded every session, and a sensor — ideally a computational one — so a violation is caught and reported rather than shipped. Repeating the correction in chat is neither. It is feedforward that evaporates when the window closes.

**This is the frame for everything BMad does.** The PRD, the architecture document and the story file are guides — feedforward, inferential, steering before the work. The test suite is a computational sensor. `bmad-code-review` is an inferential one. The readiness check is a gate between phases. The method is a harness of guides and sensors, and naming them that way makes the pieces cohere.

## Show

This project as a control system:

| Control | Direction | Kind | What it does |
| --- | --- | --- | --- |
| `.claude/skills/agent-bmad-tutor/references/tutoring.md` | feedforward | inferential | Tells the model how to run a lesson |
| `assets/curriculum.json` prerequisites | feedforward | computational | Fixes what must be taught before what |
| `curriculum.py can-fix` | feedback | computational | Refuses `fixed` without a cold check in a later session, every time |
| The check questions in this lesson | feedback | inferential | Detect whether understanding actually happened |

Walk the table with them, then the observation worth pausing on: the two computational controls cannot be talked out of. The two inferential ones can. That is the trade in one line.

*If the files are unavailable:* have them classify controls from their own work — a style guide, CI, a code review, a checklist.

## Check

1. **What is the difference between a guide and a sensor, and why is one of them not enough?** Looking for: before vs after, and that guides alone never learn while sensors alone never improve.
2. **When would you use an inferential control over a computational one?** Looking for: when the question requires judgment rather than having a determinate answer. If they reach for inferential by default, they have not internalised `verification-and-ground-truth`.
3. **Your agent keeps violating a convention. Name a guide and a sensor for it.** Looking for one of each, concretely. This is the hook, answered — and if they still say "tell it again", the topic has not landed.

## Apply

Have them map one recurring problem from their own work to a guide and a sensor, then say which is computational and which is inferential. The valuable discovery is usually that a mistake they have been correcting by hand for months could have been a linter rule.

## Misconceptions to expect

- **"Sensors are just tests."** Any post-hoc observation counts: a review agent, a drift check, a dead-code scan.
- **"Inferential controls are better because they're smarter."** They are slower, costlier and non-deterministic. Use them where judgment is required, not by default.
- **"A guide is documentation."** Only if something loads it. Documentation nobody reads into the window steers nothing.
- **"More controls are always better."** Controls that never fire may mean high quality — or a sensor that detects nothing. Both look identical from outside.
