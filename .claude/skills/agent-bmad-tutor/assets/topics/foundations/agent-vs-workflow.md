# Agent vs. workflow

**Tier 1 · KEYSTONE** · introduces: agent, workflow, agentic system · builds on: the-agentic-loop

**Hold a higher bar here than anywhere else in foundations.** Everything the BMad Method does rests on this distinction. A learner who leaves with only the vocabulary will nod along to every practice in the method and then break each one, because the practices only make sense if this difference is real to them. If the check is anything less than convincing, record `shaky` and mean it — a false `solid` here poisons every role workflow downstream.

## Hook

Two systems. Both use a model, both use tools, both take an instruction and produce work.

- **The first:** you say *"draft the release notes."* It pulls the commit log, groups the changes, drafts a summary, formats it, and saves the file. Same five stages, every single time, in that order.
- **The second:** you say *"find out why the tests are failing and fix it."* What it does depends entirely on what it finds. Yesterday it read two files; today it might read fifteen, or realise the problem is a dependency and go somewhere else entirely.

Ask the learner what the difference is. Most people reach for "the second one is harder" or "the second is smarter." Both miss it. The difference is structural, and it is one question.

## Explain

**The question is: who decides what happens next?**

- In a **workflow**, the path is fixed in advance. The model does the work at each stage — real work, requiring real judgment — but the sequence of stages is decided by code, not by the model. Stage three follows stage two because someone wrote it that way.
- In an **agent**, the model directs its own process. It chooses the next action based on what it has just observed, and it keeps going until it judges the goal met. The path is not knowable in advance because it depends on what is found along the way.

Both are **agentic systems**. Both use models and tools. The distinction is control.

**The sharpest form — and the one to make them repeat back:** *who decides when to stop, the model or the code?* In a workflow, the code does: the last stage runs and it is over. In an agent, the model does: it stops when it concludes the work is done. That single question resolves almost every case.

**Neither is better.** This matters, because learners reflexively rank them and agents sound more impressive:

- **Workflows** buy predictability. Same input, same shape of output, same cost, every run. When you know the right sequence of steps, encoding it is strictly better than hoping a model rediscovers it each time.
- **Agents** buy adaptability. When the path cannot be known up front — because it depends on what is found — a fixed sequence cannot express the work.

The trade is predictability against adaptability. Choosing the wrong one is a design error in either direction: an agent doing work a workflow could do is expensive and inconsistent, and a workflow doing work that genuinely varies will march off a cliff following its own steps.

**Why BMad cares so much.** Nearly everything BMad ships is a **workflow** — deliberately. Writing a PRD, creating a story, reviewing code: these have a right sequence, worked out over many projects. Fixing that sequence is the whole value. A workflow that wanders is not being helpful; it is failing to be a workflow. The learner will meet this as a hard practice later, and the reason will already be in their hands.

## Show

Both, side by side, in this project.

**A workflow:** the lesson arc in `.claude/skills/agent-bmad-tutor/references/tutoring.md` — the steps running this lesson. Its arc is fixed: orient, refresh, hook, explain, show, check, apply, record. It runs those beats in that order every time, for every topic, for every learner. The content varies enormously; the sequence does not. Show them the arc and let them see it is a defined path — and that they have been walking it for the last twenty minutes.

**An agent:** any installed `bmad-agent-*` skill — `bmad-agent-dev` is the closest to their world. Installed skills live in the AI tool's own skills directory, which in Claude Code is `.claude/skills/<skill-name>/SKILL.md`; `{project-root}/_bmad/_config/skill-manifest.csv` lists every skill available with its description if you need to find one. An agent file describes a persona and a set of capabilities rather than a sequence, because what it does next depends on what you ask and what it finds.

The comparison is the lesson. One file describes an order; the other describes a repertoire.

*If those files are unavailable:* contrast the two hook scenarios again concretely, and ask them to name which parts of each are fixed and which are decided in the moment.

## Check

Hold the bar. All three, answered in their own words.

1. **What is the one question that tells you whether something is an agent or a workflow?** Looking for: who decides what happens next — or, in its sharper form, who decides when to stop. A definition recited back without the control idea is `shaky`. This is *the* question of the topic; accept nothing vague.
2. **Give me an example of work that would be wrong to build as an agent, and an example that would be wrong to build as a workflow.** Looking for genuine grasp of the trade in both directions. Learners who only produce the second half still believe agents are simply better — that is `shaky`, and worth another pass right now rather than later.
3. **This lesson is a workflow. What would be different if it were an agent — and would that be an improvement?** Looking for: it might skip the check, or follow their tangent, or teach three topics at once — and no, that would not be better, because the fixed arc is what guarantees the lesson is complete and recorded. A learner who gets this has genuinely understood, because they have applied the distinction to something they are inside of.

## Apply

Have them classify three things they have actually used — a coding agent, a CI pipeline, an autocomplete, a chatbot, whatever is real for them — and justify each with the stopping question. Classification is easy; the justification is where understanding shows. Push on any answer whose reasoning is "it feels smart."

## Misconceptions to expect

- **"Agents are the advanced version of workflows."** The most common and most damaging error here. They are different tools with opposite trade-offs. Attack this directly; it is why check question 2 exists.
- **"If it uses a model, it is an agent."** A workflow uses models at every stage. The model doing the work is not the model choosing the path.
- **"If it uses tools, it is an agent."** Same error, different surface.
- **"A workflow cannot make decisions."** It makes many — inside each stage. What it does not do is choose its own sequence.
- **"The distinction is academic."** It is the reason the method's rules exist. Every practice they are about to learn is downstream of it.
