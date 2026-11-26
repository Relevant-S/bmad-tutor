# Where the dev sits

**Tier 6** · introduces: upstream, downstream · builds on: what-is-bmad, the-workflow-map

Opens the role curriculum and has one job: make the learner stop wanting to skip to Phase 4. If this lands, the four phase topics are read willingly. If it does not, they are endured.

## Hook

A developer picks up a story. It says *"add a discount code field to checkout."* Acceptance criteria look clear. They build it in a day.

Then: what happens when the code is expired? Is it per-order or per-item? Does it stack with an existing promotion? Nobody wrote it down, so the developer decided — reasonably, three times — and shipped. Two of those three decisions were wrong, and they are now in the data model.

Ask whose failure that was. The interesting answer is that the dev's part of it was **not reading what they were handed as a document that could be interrogated.**

## Explain

**The dev is the only role that consumes the output of every other role.** Everything upstream — the brief, the PRD, the UX work, the architecture, the epics — arrives at implementation and turns into code. **Upstream** is everything that fed into your work; **downstream** is everything that depends on it. A dev sits at the point where all upstream converges and downstream is production.

That position is why the role is central, and it is the whole argument of this topic.

**What the dev owns:** Phase 4. `bmad-create-story`, `bmad-dev-story`, `bmad-code-review`, and the tracking around them. This is where their hands are.

**What the dev does not own but must read fluently:** Phases 1 to 3. Not to run them — to read their output. There is a real difference between *"I don't run the PRD workflow"* and *"I don't need to understand a PRD."* The first is a role boundary; the second is the hook.

**Two failure modes, and both are common:**

- **Misreading.** Skimming the PRD for the acceptance criteria and missing the constraint stated in the context section. The information was there.
- **Silent re-deciding.** Hitting a gap and filling it in code without noticing you made a product decision. The discount-stacking question was a product decision made by a developer at 4pm, and nobody knows it happened.

**The correct move when a document does not answer the question** is to say so — not to guess, and not to stop. Ask, or record it as an open question. That is `practice-workflow-vs-research` in the dev's daily life: an honest gap is an artifact everyone can see, and a guess is a decision nobody reviewed.

**So the shape of this curriculum:** four topics reading the phases from the consuming side, then the sprint loop and the discipline that runs it. The phase topics never teach how to facilitate a planning session. The question is always *what does this hand me, and how do I read it.*

## Show

The workflow map from `the-workflow-map`, re-read with the dev's question against each phase: what does this produce, and what does it tell me?

| Phase | Produces | What a dev takes from it |
| --- | --- | --- |
| 1 Analysis | brief, research | Why this is being built, and what was already ruled out |
| 2 Planning | PRD, UX, SPEC | What must be true when you are done |
| 3 Solutioning | architecture, epics, stories | Which patterns to follow and what one slice is |
| 4 Implementation | code, tests, reviews | Yours |

If `{project-root}/_bmad-output/` holds any real artifact, open it and ask what a dev would take from it. A real PRD beats the table.

*If nothing is available:* the discount-code story from the hook — have them list every question it leaves open.

## Check

1. **Why does a dev need to understand a phase they will never run?** Looking for: they consume its output, and misreading it is their failure to make. If the answer is "for context" or "to be a team player", push — the mechanism is that the document is an input to their work.
2. **What are the two ways a dev gets an upstream document wrong?** Looking for: misreading what is there, and silently deciding what is not.
3. **A story does not say what happens when the discount code is expired. What do you do?** Looking for: surface it as a question or a recorded gap, not a guess. Watch for "use my judgment" — judgment is right for implementation, wrong for product decisions.

## Apply

Have them recall a ticket they implemented where something was underspecified, and identify what they decided without noticing it was a decision. Almost every developer has one, and finding it themselves is what makes this topic stick.

## Misconceptions to expect

- **"Planning is not my job."** Running it is not. Reading it is.
- **"A good story has no gaps."** Every story has gaps. The skill is noticing them before you code past them.
- **"Asking makes me look slow."** A question costs minutes; a wrong data-model decision costs a sprint.
- **"The architect decided, so I just follow it."** Following it requires understanding what it was deciding, or you will follow the letter and break the intent.
