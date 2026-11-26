# What BMad is

**Tier 4** · introduces: BMad Method, module, artifact · builds on: agent-vs-workflow, context-engineering

The first topic after foundations, and the one that has to make the whole method feel inevitable rather than imposed. The learner already knows why context is finite and why workflows differ from agents. This topic shows them what someone built on top of those facts.

## Hook

Someone spends two hours with an AI on a feature. Good conversation, real thinking, a lot of output. The next day they cannot reproduce a single decision — not because the model failed, but because there was nowhere for any of it to go.

Ask what was actually missing. It was not a better model, and the learner now has the vocabulary to say so.

## Explain

**BMad — Build More Architect Dreams — is structure, not intelligence.** It does not make the model smarter. It decides what goes into the window, in what order, and where the output lands. The learner met that discipline in `context-engineering`; BMad is that discipline with the decisions already made by people who worked them out over many projects.

**Four things the hook was missing**, and BMad supplies each:

- **Roles.** Who is responsible for which kind of thinking. A PM's questions are not an architect's questions, and a single generalist conversation blurs them.
- **Handoffs.** What information moves from one stage to the next, in writing. The PRD tells the architect what constraints matter; the architecture tells the dev which patterns to follow.
- **Memory.** State lives in files, not in the chat — exactly the `memory-and-persistence` point, applied to a whole project.
- **Quality gates.** Explicit checks before moving on, rather than discovering at implementation that the plan never held together.

**Almost everything BMad ships is a workflow, deliberately.** Writing a PRD, creating a story, reviewing code — these have a right sequence, learned the hard way. Fixing that sequence is the entire value. The learner already knows the trade from `agent-vs-workflow`: predictability over adaptability, chosen on purpose because the path here *is* knowable.

**It brings out your thinking rather than replacing it.** The workflows are facilitated: they ask, push back, and structure what you supply. A BMad workflow that simply generated a PRD for you would produce the average of everything it has read, which is precisely the mediocre output the method exists to avoid.

**Vocabulary they will need:**

- **Module** — a bundle of related skills. `bmm` is the core method; `bmb` builds custom ones; `tea` covers test architecture. This onboarding module is itself one.
- **Artifact** — a document a workflow produces that later workflows consume. The PRD, the architecture, a story file. Artifacts are the handoffs, and they are the memory.

## Show

The project they are sitting in. Two directories tell the whole story:

```
{project-root}/_bmad/          the framework — skills, config, memory
{project-root}/_bmad-output/   your artifacts — where the work lands
```

Show that the framework and the work are cleanly separated, then open `{project-root}/_bmad/config.toml` and point at the module sections. Each one is a bundle of skills someone installed.

Best of all, the tutor's own record: `{project-root}/_bmad/memory/bmad-tutor/TOPICS-MASTERY.md` is an artifact, produced by one workflow and consumed by the next. They have been inside a worked example of the method since their first lesson.

*If those paths are unavailable:* the four missing things from the hook, argued through against a project the learner has actually worked on.

## Check

1. **BMad does not make the model smarter. So what does it do?** Looking for: structure — roles, handoffs, file-based memory, gates. If they say "it gives better prompts", push: the workflows mostly ask *them* questions.
2. **Why is almost everything in BMad a workflow rather than an agent?** Looking for: the sequence is knowable and worth fixing, so predictability beats adaptability. This tests whether `agent-vs-workflow` really landed, and a vague answer here is worth going back for.
3. **What makes a document an artifact rather than just documentation?** Looking for: a later stage consumes it. It is the handoff and the memory, not a write-up produced after the fact.

## Apply

Have them name a project they have worked on and identify where the four things were missing — who owned which thinking, what was written down between stages, what survived the week, what was checked before moving on. Most people find that two of the four were entirely absent and nobody noticed.

## Misconceptions to expect

- **"BMad is a prompt library."** The workflows ask more than they answer. The value is the sequence and the artifacts, not the wording.
- **"It's project-management overhead."** The artifacts are the agent's memory. Skipping them does not save time; it moves the cost to the point where an agent is guessing.
- **"A better model would make this unnecessary."** A better model still starts each session knowing nothing about your project. Nothing about that changes with capability.
- **"You have to use all of it."** It is scale-adaptive — a bug fix and an enterprise platform take different paths through it. `the-workflow-map` shows both.
