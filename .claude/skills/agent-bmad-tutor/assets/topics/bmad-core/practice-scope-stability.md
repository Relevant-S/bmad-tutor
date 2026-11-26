# Practice 3 — scope stability

**Tier 5** · introduces: scope, correct-course, rework · builds on: the-workflow-map

The practice with the most organisational weight and the least technical machinery. It is also the one a learner is most likely to nod at and then never apply, because applying it means having an uncomfortable conversation with someone who outranks them.

**Mechanism first — and here the mechanism is compounding, not context.** A learner who holds "the PRD shouldn't change" as a preference will fold the first time a client asks nicely. A learner who can explain what one change costs downstream will not.

## Hook

A project is three weeks into implementation. The client has a small change — one field on a form, and the value should also appear on the summary screen. Ten minutes of work.

Ask them what it actually costs. Let them answer before you continue; most say ten minutes, some say an hour.

## Explain

**Walk the real cost, because the arithmetic is the lesson.** That field touches the PRD, which no longer matches what is being built. It touches the architecture if it changes the data model. It touches the stories already written and possibly ones already implemented. It touches the tests. And every artifact it did *not* get propagated to is now quietly wrong — and by `the-workflow-map`, those artifacts are what every later stage reads.

**The stale artifact is the real damage.** A PRD that no longer describes the product is worse than no PRD, because agents and people both still trust it. This is not process pedantry: they know from `memory-and-persistence` that the files *are* the memory, so a wrong file is a corrupted memory that nothing flags.

**Now the compounding.** One change is survivable. The pattern is what kills a project: each change invalidates artifacts, the artifacts stop being trusted, work starts being done from conversation instead, and the whole method degrades into the unstructured mode `what-is-bmad` opened by describing. Ten small changes are not ten times one change — they are the point where the plan stops being the plan.

**So: once planning is complete and sprint development has started, the PRD should essentially never change.**

**And the practical consequence, which is the actually useful part:** it is far better to agree a small, fixed scope with the client than to define the full project and revise it weekly. A small scope delivered intact beats a large scope in permanent revision — the second never converges, and everyone involved can feel it without being able to name why.

Say plainly that this is a commercial conversation as much as a technical one. "We'll do these five things, completely, and then talk about the next five" is a stronger position than "we'll do everything and adjust as we go", and it is easier to defend once you can name what adjusting costs.

**`bmad-correct-course` is the controlled exception, and it matters that it exists.** Sometimes a change genuinely must land — a regulatory requirement, a discovery that invalidates an assumption. The workflow handles it deliberately: assess the impact, update what must be updated, re-sequence. The point is not that change is forbidden. It is that change is a *workflow with a cost*, not an edit someone makes to a document. Routine use of it means the scope was wrong, and that is a planning problem, not a process one.

## Show

The chain, concretely. In `{project-root}/_bmad-output/` — or the manifest if no artifacts exist yet — trace what one requirement touches: the PRD states it, the architecture assumes it, an epic contains it, a story implements it, tests verify it. Five artifacts from one line.

Then find `bmad-correct-course` in `{project-root}/_bmad/_config/skill-manifest.csv` and read its description together: *manage significant changes during sprint execution*. Note the word **significant**, and that it is a whole workflow rather than a note in the docs saying "update the PRD."

*If nothing is available:* have them trace a requirement from a real project through every document that mentioned it, and count.

## Check

1. **A one-line change arrives mid-sprint. Trace its actual cost.** Looking for the artifact chain, not just the code. If they stop at "you also update the PRD", ask what else read that PRD.
2. **Why is a stale artifact worse than a missing one?** Looking for: people and agents still trust it, and nothing marks it as wrong. This is the mechanism, and it is the question that separates understanding from agreement.
3. **A client wants the full project defined now, adjusting as you go. What do you argue for, and why?** Looking for: a small fixed scope, argued from compounding rework rather than from preference. If the answer is "that's just how BMad works", it has not landed — they will lose that conversation.

## Apply

Have them recall a project where scope moved repeatedly, and reconstruct what a smaller fixed scope would have delivered in the same time. Then have them draft the sentence they would actually say to a client to propose it. The sentence is the deliverable — the reasoning is useless if it cannot survive the meeting.

## Misconceptions to expect

- **"Scope stability means refusing all change."** It means change is deliberate and costed, through `bmad-correct-course`. Refusing a regulatory requirement is not discipline.
- **"Agile means embracing change, so this is anti-agile."** Agile fixes scope within an iteration and re-plans between them. This is that, with the artifact chain made explicit.
- **"The client won't accept a small scope."** Clients accept delivery. The pitch is completing five things rather than perpetually revising twenty — and it is a stronger pitch once you can name the cost.
- **"It's only expensive if it changes the architecture."** The stale artifacts are the cost even when the code is trivial.
- **"We can update the PRD later."** Later is when someone has already built from the stale version.
