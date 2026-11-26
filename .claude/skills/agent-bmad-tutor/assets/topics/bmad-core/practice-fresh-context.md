# Practice 1 — a fresh context window per workflow

**Tier 5** · introduces: compaction (applied) · builds on: context-rot-and-compaction, the-workflow-map

The most-broken rule in the method, and the learner has already been given every piece needed to derive it. In `context-rot-and-compaction` they worked out that compaction is lossy and that they would be reluctant to do it mid-task. This topic extends that to a case they have not considered and turns it into a rule.

**Land the mechanism before the rule.** A learner who leaves reciting "always use a fresh window" without being able to say what compaction does to a workflow's inputs will break this the first time a deadline makes it inconvenient.

## Hook

Do not open with the rule. Open with the shortcut, described sympathetically, because it is genuinely reasonable-looking:

> You finish `bmad-create-story`. The story file is written, it is good. The context is getting long, and you have `bmad-dev-story` to run next. So you run `/compact` to make room, and start development in the same session.

Ask them what they think of it. Most learners see nothing wrong — and it is worth saying that it looks efficient, feels tidy, and is the single most reliable way to degrade a sprint.

## Explain

**First, what they already know.** Compaction replaces the conversation with a summary of it. It is lossy: the conclusion survives, the reasoning and the rejected alternatives and the constraint mentioned once do not. And nothing marks what was dropped. That is `context-rot-and-compaction`, and they derived it themselves.

**Now the part that is new.** They previously considered compacting *within* one piece of work. The hook is different: two separate workflows, one window, compaction between them. Two things go wrong, and the second is the one people miss.

- **`bmad-dev-story` starts from a summary of `bmad-create-story`'s session** rather than from the story file. It inherits a paraphrase of the reasoning — and it cannot tell that it is a paraphrase.
- **It also inherits the shape of the previous conversation.** Half-finished threads, approaches you abandoned, the framing you were using for a different job. That debris is not neutral. It steers.

**So the rule: every workflow starts in a new context window.** Not a compacted one — a new one. That is what "fresh" means, and it is the distinction the whole practice turns on.

**And here is why it costs nothing**, which is the beat that makes the rule stick. BMad's memory was never in the chat. It is in the files: the PRD, the architecture, `sprint-status.yaml`, the story file. A brand-new window reads the story file and knows everything it needs — the story file exists precisely so that it can. They met this in `memory-and-persistence`; this is that insight cashed in.

**A useful reframe for the mid-workflow case:** if the window is filling up *during* a single workflow, that is a signal the workflow is too large or that you have wandered off it. It is not a signal to compact. Compaction is not a tool for making room to keep going — it is what the harness does when it has no better option.

**Say plainly that this is the official position**, not a local invention. BMad's own documentation says to start a fresh chat for each workflow, and that persistent memory lives in the files rather than the chat session. They can verify it, and it is worth them knowing the rule has a source.

## Show

Their own tool's context indicator and `/compact` — where it is, what it reports. Do not run it.

Then the concrete case, using this tutor: `{project-root}/_bmad/memory/bmad-tutor/TOPICS-MASTERY.md`. This lesson could end right now, and a completely fresh window could read that file and know exactly which topic they are on and what they demonstrated. Nothing of value would be lost. That is what "the state is in files" buys, demonstrated on their own progress.

*If the tool exposes nothing:* walk the story-file case out loud — what `bmad-dev-story` needs, and where every piece of it lives.

## Check

1. **What does the workflow after a `/compact` actually receive, and what can it tell about what it received?** Looking for: a summary of the previous session, with no way to know what was dropped. This is the mechanism, and it is the question that matters.
2. **Why does starting a completely fresh window cost you almost nothing?** Looking for: the state is in files, and a new window reads them. A learner who cannot answer this will keep treating the rule as a tax.
3. **Your context fills up halfway through a single workflow. What does that tell you?** Looking for: the workflow is too big or you have drifted off it. If the answer is "compact", the reframe did not land.

## Apply

Have them describe their last long AI session and identify where a workflow boundary actually was — the point where one job ended and another began. Then ask what was still in the window at that moment that the next job did not need. Almost everyone finds one.

## Misconceptions to expect

- **"Compaction is fine between workflows, just not inside one."** The exact inversion of the rule, and the most common one. Between workflows is the case in the hook.
- **"Starting fresh means losing my work."** The work is in files. Only the conversation is discarded, and the conversation was never the deliverable.
- **"Auto-compaction is different from `/compact`."** Same mechanism. The difference is only who triggered it.
- **"This is about saving tokens."** A fresh window may cost more tokens by re-reading files. It is about the quality of what the next workflow starts from.
- **"I'll just re-explain the important bits after compacting."** You do not know what was dropped. That is the whole problem.
