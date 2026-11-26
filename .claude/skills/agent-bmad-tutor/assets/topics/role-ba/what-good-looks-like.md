# What good looks like, from the consumer's side

**Tier 10** · introduces: acceptance criteria, out of scope, open question · builds on: the-prd-workflow

The quality bar, defined by the people who have to use the document rather than by the person who wrote it. This is also the topic that stops `ba-boundary` being read as permission to under-deliver.

## Hook

Two requirements for the same feature.

> **A:** "The system should handle high traffic."
>
> **B:** "Checkout completes in under 2 seconds at the 95th percentile, with 500 concurrent users. Above that, requests queue rather than fail, and the user sees a wait indicator."

Ask which one a developer can build, and which one gets signed off by a client without anyone noticing it means nothing. The uncomfortable answer is that A gets signed off more easily, because nobody can disagree with it.

## Explain

**Judge the PRD by what its consumers can do with it.** The tech lead must be able to architect from it. The dev must be able to build and know when they are done. Neither has you in the room.

**Four properties, each with a test:**

- **Testable.** Someone can determine whether it was met. If two reasonable people could disagree about whether it is satisfied, it is not testable yet. This is what separates A from B.
- **Traceable to a need.** Every requirement answers *whose problem is this*. Untraceable requirements are where scope quietly arrived from nowhere, and they are the first thing to cut.
- **Scope edges explicit, including what is out.** An **out of scope** section is not padding — it is what stops the tech lead architecting for a case you never intended and what stops the client assuming it was included. Most PRDs state what is in and leave out what is out, and that omission causes real arguments.
- **Open questions marked open.** An **open question** is a legitimate, valuable output. It says: this is undecided, someone must decide it, here is what depends on it. A PRD with three marked open questions is more useful than one where three gaps were quietly filled.

**Acceptance criteria** are the testable statements attached to a requirement. They are what the dev builds against and what review checks. Writing them is where vagueness gets caught, so write them even when the requirement feels obvious — the obvious ones are where the disagreements hide.

**This is the counterweight to the boundary.** `ba-boundary` says stop when the PRD is written. That is only right if the PRD is *finished*. Stopping early — a thin document that pushes discovery downstream — is not respecting the boundary, it is under-delivering and calling it a boundary. The two topics have to be held together.

**The test worth remembering:** hand it to someone who was not in any of the conversations and ask what they would need to ask you. Every question is a gap you can close now, cheaply, instead of by interrupt in three weeks.

**Validate before handing over.** `bmad-prd`'s validate intent grades the document and produces a report. Run it. Finding your own untestable requirement is much better than the tech lead finding it.

## Show

If `{project-root}/_bmad-output/` holds a real PRD, read it against the four properties and find one requirement that is not testable. Every real PRD has one, and the exercise is more convincing on a real document than on an invented example.

Better still: run `bmad-prd` validate against it and read the report together.

*If unavailable:* requirements A and B, with them rewriting two of their own requirements from A-shape to B-shape.

## Check

1. **What makes a requirement testable, and why is "the system should be fast" worse than useless?** Looking for: someone can determine whether it was met — and the vague version gets signed off while meaning nothing, so it creates false agreement.
2. **Why does a PRD need a section saying what is out of scope?** Looking for: it stops the tech lead architecting for cases you did not intend and stops the client assuming inclusion. Both directions.
3. **Is a PRD with open questions in it a worse PRD?** Looking for: no — a marked open question gets decided deliberately, where a quietly filled gap gets decided by accident. Watch for "it looks unfinished"; that instinct is exactly what produces guesses.

## Apply

Give them the test: have them hand a requirements document — real, theirs — to someone who was not in the conversations, and collect the questions. If nobody is available, have them list the questions they think would come back. Then ask which they could close in ten minutes right now.

## Misconceptions to expect

- **"Detailed means good."** Testable means good. A long vague document is worse than a short precise one.
- **"Open questions make me look unprepared."** They make the decision visible. Filling them silently is the actual failure.
- **"The dev will ask if something is unclear."** Sometimes. Otherwise they decide, and you find out in review.
- **"Out of scope is obvious from what is in scope."** It is not, and the argument about it happens in month two.
- **"The boundary means a shorter PRD is fine."** The boundary is about where ownership ends, not how complete the document is.
