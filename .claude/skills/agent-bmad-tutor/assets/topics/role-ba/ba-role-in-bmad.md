# What the BA owns

**Tier 9** · introduces: planning phase, stakeholder · builds on: what-is-bmad, the-workflow-map

Opens the role curriculum. Establishes what the BA is responsible for and, just as importantly, who is standing downstream waiting for it. The boundary comes next; this topic earns it.

## Hook

A BA spends three weeks gathering requirements. Interviews, notes, a long document, sign-off from the client. Genuinely thorough work.

The tech lead reads it and comes back with eleven questions before they can start architecture. Not gaps in coverage — the document says a great deal — but nothing in it can be built from without deciding something first.

Ask what went wrong. The work was real. The output was not shaped by anyone who had to use it.

## Explain

**The BA owns the planning phase.** In BMad that is Phase 2, and the central artifact is the **PRD** — the document stating what must be true when the work is done.

**What owning it actually means:**

- **Understanding the problem** well enough to state it, which means talking to **stakeholders** — anyone whose needs or constraints shape what gets built. The client, users, whoever operates the thing at 3am.
- **Turning that into requirements** that are testable and traceable to a need.
- **Making scope explicit**, including what is out.
- **Being honest about what is not known**, rather than filling gaps to look complete.

**The BA is the domain voice.** This is worth stating plainly, because it shapes everything: the workflow supplies structure, and the BA supplies knowledge of the problem, the client and the constraints. Nobody downstream has that. An architect can decide how to build a thing; they cannot decide what the client actually needs, and they should not have to guess.

**Who is standing downstream**, which is the hook answered:

- **The tech lead**, who takes the PRD into architecture and the remaining planning work. They need to know what constraints matter before they can decide anything.
- **The project dev**, who eventually implements against stories derived from it.

Both consume the PRD without the BA in the room. That is the whole test of the document, and the reason `what-good-looks-like` exists as a topic later: quality is judged by what the consumer can do with it, not by how thorough the gathering felt.

**So the shape of this curriculum:** where the ownership ends (next topic — and it ends earlier than most BAs expect), what to run before the PRD, the PRD workflow itself, how to answer a facilitated workflow well, what good looks like from the consuming side, the scope conversation, the practices, and the handoff.

## Show

The workflow map from `the-workflow-map`, with Phase 2 highlighted and the BA's part of it named. Point out that Phase 2 contains more than the PRD — `bmad-ux` and `bmad-spec` are also Phase 2 — and say that where this team draws the line is exactly what the next topic is about. Do not resolve it here; letting them notice the question is better than pre-empting it.

If `{project-root}/_bmad-output/` holds a real PRD, open it and ask what a tech lead could and could not start from.

*If nothing is available:* the hook's document — have them name what the eleven questions probably were. They will get most of them, and that list is the shape of a good PRD.

## Check

1. **Who consumes the PRD, and what does that mean for how you write it?** Looking for: the tech lead and the dev, without you in the room — so it has to be actionable rather than merely thorough.
2. **Why is the BA the one who has to hold the domain knowledge?** Looking for: nobody downstream has it, and an architect guessing at client needs is a worse outcome than asking.
3. **The hook's document was thorough and still failed. What was missing?** Looking for: requirements someone could act on and test, rather than an account of what was discussed.

## Apply

Have them take a requirements document they have written or received and pick three statements, marking each as actionable or not — and rewriting one that is not. Doing the rewrite is what makes the difference land.

## Misconceptions to expect

- **"The BA gathers requirements and passes them on."** Gathering is the input. The deliverable is a document someone can build from.
- **"Thorough means good."** The hook. Thorough and unusable is common.
- **"The architect will ask if something is unclear."** They will — eleven times, after a delay, or they will guess.
- **"The BA decides what gets built."** The BA states what is needed and what is in scope. Priorities and technical approach belong elsewhere.
