# Context engineering

**Tier 0** · introduces: context engineering · builds on: context-window, context-rot-and-compaction

The topic that turns two facts into a discipline. It closes tier 0 by giving the learner a name for the thing every later topic is an instance of — and by making it obvious that BMad is not a set of arbitrary conventions but an attempt to do this well, repeatably.

## Hook

Two people, the same model, the same task. One gets a clean result in ten minutes. The other spends an hour correcting it and gives up unimpressed by "AI".

Ask what could account for the difference, given everything they now know. The answer is not skill with words. It is what each of them put in the window, and when.

## Explain

**If the window is finite, and quality slopes as it fills, then what goes in is a design decision.** That is the entire argument, and the learner already has both premises. **Context engineering** is the practice of deciding what enters the context window, in what order, and — hardest — what stays out.

**The levers**, named now and taught properly later, so the learner has somewhere to file each one when it arrives:

- **Load only what is needed, when it is needed.** Do not read the whole file to use three lines. Point at things and fetch on demand. (`skills` shows the machinery.)
- **Keep state in files, not in the conversation.** The window is cleared every session; a file is not. (`memory-and-persistence`.)
- **Hand work to a fresh window.** Someone else's window filling up does not fill yours. (`subagents`.)
- **Start clean when the work changes.** A new task does not benefit from the last task's debris. (This one becomes a rule with real teeth in the BMad core topics.)

**The counter-intuitive one: more context can make output worse.** Learners consistently expect a monotonic relationship — more information, better answer. Adding a marginally relevant document to a prompt can degrade the result, because it competes for attention with the material that mattered. Say this plainly; it is the single most useful thing in the topic and the one most likely to be resisted.

**This is what BMad automates.** Every practice they are about to learn — one workflow per window, documents carrying context between phases, one story at a time — is context engineering with the decisions already made by someone who worked them out the hard way. Frame it that way and the method stops looking like ceremony.

## Show

The lesson they are sitting in. This tutor holds forty-five topics; this conversation loaded exactly one topic file. The curriculum catalogue at `.claude/skills/agent-bmad-tutor/assets/curriculum.json` lists all forty-five, and forty-four of them are not in the window right now.

Show the catalogue, then the count:

```
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/SKILL.md
```

The instruction file is small. The content is large and mostly absent. That gap is the discipline, running on them, right now.

*If those files are unavailable:* use the project's skill manifest at `{project-root}/_bmad/_config/skill-manifest.csv` — dozens of skills, one line each, none of their contents loaded.

## Check

1. **Name two ways to stop a window filling up.** Looking for any two of the levers, in their own framing. Fluency matters more than coverage here.
2. **When would adding more context to a prompt make the result worse?** Looking for: when the added material competes with what actually mattered. If they cannot produce a case, they have not accepted the non-monotonic point — go back to it, because it will not survive on its own.
3. **This tutor keeps its state in files rather than in the conversation. What does that buy?** Looking for: it survives the session ending and does not occupy the window while unused. Either half is a good answer; both is `solid`.

## Apply

Have them take a task they have actually given an AI tool and re-plan what should go into the window for it: what is needed at the start, what can be fetched on demand, and what they would previously have pasted in that now looks like a bad trade. Their own task, not a hypothetical.

## Misconceptions to expect

- **"Context engineering is just writing better prompts."** Wording is a small part. What is loaded, from where, and when is the larger part.
- **"More context is more better."** The one to attack directly.
- **"This is an optimisation I can worry about later."** It is the thing that decides whether the output is usable at all — which is exactly what the hook was about.
- **"So I should keep every session as short as possible."** Over-correction. The goal is deliberate contents, not minimal ones; a starved window produces confident work built on nothing.
