# The three practices in a dev's day

**Tier 8** · builds on: practice-fresh-context, practice-workflow-vs-research, practice-scope-stability, the-sprint-loop

Nothing new. The learner knows all three practices and now knows the sprint loop; this topic puts them together at the granularity of a working day, where the pressure to break them actually appears.

Run it as application, not revision. If you find yourself re-explaining what compaction is, the prerequisite was shaky and should have been refreshed first.

## Hook

Thursday afternoon. The story is nearly done and you want it finished before standup tomorrow.

- The context is at 80% and `bmad-code-review` still has to run.
- The story needs a library you have not used, and you do not know its retry semantics.
- The PM messages: the client wants one extra field, tiny, can it go in this story?

Three pressures, three practices, all in one afternoon. Ask what they would actually do — not what the rule says. The gap between those two answers is this topic.

## Explain

Take them one at a time, each as the practice meeting a real constraint.

**The context at 80%, with review still to run.** The pull is to compact and keep going. But `bmad-code-review` is a separate workflow, so it starts in a new window regardless — and by `model-and-effort-recipe`, it also runs on a different model family, which makes any argument for continuity incoherent. The review reads the code and the story file; it does not need your afternoon.

The genuinely useful reframe: **the context filling up at the end of a story is normal and means nothing is wrong.** You have finished a unit of work. That is what the end of a unit of work looks like.

**The unfamiliar library.** The pull is to ask the agent mid-`dev-story` to go and research the retry semantics. That is `practice-workflow-vs-research`: the finding enters your implementation unreviewed, the window fills with documentation pages, and the run stops being reproducible.

What to do instead depends on whether you are blocked. If it is a detail you can proceed around, note it and continue. If you are genuinely blocked, stop the workflow, research deliberately in its own session, and come back. **Stopping a workflow is allowed.** Half-running a workflow while doing something else inside it is what is not.

**The extra field.** The pull is that it is tiny and the client is asking nicely. By `practice-scope-stability` they can already trace the cost: the story's acceptance criteria no longer match the PRD, and whatever else read that PRD is now subtly wrong.

The dev's move is not to refuse — it is to **route it** rather than absorb it. This is a scope change, it goes through `bmad-correct-course` or back to whoever owns the PRD, and it is not something a developer quietly adds to a story on a Thursday. Saying "that is a scope change, let me flag it" takes ten seconds and is the whole practice.

**The pattern across all three:** each pressure is real, each shortcut is locally reasonable, and each one moves a cost from now to later while making it invisible. Naming that out loud is worth more than restating the rules.

## Show

The learner's own week, if they have one on a BMad project. Otherwise the hook, worked through with them supplying the responses.

The most useful thing to surface: ask which of the three they would *actually* have broken on a Thursday afternoon. An honest answer is usually the first, because compaction feels like housekeeping rather than a decision. That honesty is the point of the topic and worth more than a correct recital.

## Check

1. **Your context is nearly full and code review is next. Why is compacting the wrong instinct — and what does the full context actually tell you?** Looking for: review runs in a new window on a different family anyway, and a full context at the end of a story means the story is finished, not that something is wrong.
2. **You are blocked mid-`dev-story` on something you genuinely do not know. What do you do?** Looking for: stop the workflow, research separately, come back — or note it and proceed if not actually blocked. Not "ask the agent to look it up while we're here".
3. **A tiny scope change arrives mid-story. What is the ten-second version of the right response?** Looking for: flag it as a scope change and route it. Not refuse, not absorb.

## Apply

Have them write the three sentences they would actually say in the moment — to themselves at 80% context, to their agent when blocked, to the PM about the extra field. Rehearsed sentences survive Thursday afternoon; understood principles often do not.

## Misconceptions to expect

- **"These rules are for large teams."** All three failures happen to one developer working alone, and nobody catches them.
- **"I will follow them when things are calm."** Calm is when they are easy and unnecessary. Pressure is the test.
- **"Flagging scope changes makes me look difficult."** Ten seconds, and it moves a product decision to whoever owns it.
- **"Being blocked means I failed."** Being blocked and hiding it inside a workflow is the failure.
- **"A full context means I did something wrong."** At the end of a story it means you finished one.
