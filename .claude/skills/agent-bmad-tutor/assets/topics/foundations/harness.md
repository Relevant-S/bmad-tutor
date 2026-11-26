# The harness

**Tier 1** · introduces: harness · builds on: agent-vs-workflow, tools-and-tool-calling

The topic that gives the learner a name for everything that is not the model — and with it, the realisation that most of what they think of as "the AI being good" is design work someone did.

## Hook

The same model, in two different tools, produces markedly different quality on the same task. One gets it right; the other flails.

Ask what could explain that, given that the model is identical. They have all the pieces now: the system prompt differs, the tools differ, what gets loaded into the window differs, what happens when the window fills differs. None of that is the model.

## Explain

**Agent = Model + Harness.** The **harness** is everything that is not the model itself. If you are not the model, you are the harness.

Concretely, it is:

- the **system prompt** — who the model is acting as
- the **tools** it can call, and how they are described
- the **skills** and instruction files that get loaded
- the **environment** — filesystem, sandbox, what commands are allowed
- the **orchestration** — whether work is delegated, how many passes are allowed, what happens when the window fills
- the **hooks** — deterministic checks that run around the model's turns

**A raw model is not an agent.** It cannot hold state between turns, execute anything, reach anything current, or set up its own environment. Every one of those is a harness capability. The model supplies intelligence; the harness makes that intelligence useful.

**This is the punchline of tier 1:** almost everything the learner has learned so far is a harness concern. The context window is managed by the harness. Compaction is a harness behaviour. Tools are offered by the harness. Whether something is an agent or a workflow is a harness decision. The model is one component, and it is the component you have the least control over.

**Which means quality is largely a design question, not a model question.** Reaching for a bigger model is the reflex; improving the harness is usually the better move and almost always the cheaper one. This reframing is the thing to leave them with, and it is exactly why the BMad Method exists — it is a harness for software work, and every practice in it is a harness decision that someone already made well.

## Show

This project, as a harness, laid out. It is unusually legible:

```
_bmad/config.toml                  configuration the skills read
_bmad/_config/skill-manifest.csv   every skill available, one line each
_bmad/memory/bmad-tutor/                    state that survives the window closing
.claude/skills/agent-bmad-tutor/SKILL.md          instructions for this tutor
.claude/skills/agent-bmad-tutor/scripts/          deterministic code the model does not have to reason through
```

Walk it with them. None of that is the model. All of it changes what the model does. Then the point that lands hardest: this lesson is being delivered by a harness they can open and read.

*If the tree is unavailable:* have them list what their own AI tool provides beyond the model — instruction files, tools, permissions, session handling — and name it as their harness.

## Check

1. **What is the harness, and what is not?** Looking for: everything except the model. If they list only tools, prompt for more — the environment, the orchestration, the state handling.
2. **Same model, two tools, very different results. What is going on?** Looking for: the harness differs. This is the hook, and they should now be able to answer it fluently.
3. **Your agent keeps making the same mistake. Name a harness change and a model change you could make — and say which you would try first.** Looking for: a harness fix (better instructions, a check that catches it, a tool that removes the guesswork) tried before reaching for a bigger model. The instinct to fix the harness first is what this topic is for.

## Apply

Have them name one concrete harness improvement for a tool they actually use — a rule that keeps getting violated, a piece of context they retype every session, a mistake a deterministic check could catch. Then ask where that improvement would live. Most learners have never considered that they can change any of it.

## Misconceptions to expect

- **"The harness is the UI."** The interface is a small part. The system prompt, tools, environment and orchestration are the substance.
- **"A better model makes the harness matter less."** Better models raise the floor everywhere, including inside a good harness. The gap between a good and bad harness does not close.
- **"The harness is something only tool builders control."** Instruction files, skills and configuration are all harness, and all editable by the learner. This is the point of `apply`.
- **"Harness means guardrails."** Constraints are part of it, but so is everything that makes the model *more* capable.
