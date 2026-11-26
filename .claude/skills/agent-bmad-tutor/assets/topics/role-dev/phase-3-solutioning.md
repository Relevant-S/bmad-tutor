# Phase 3 — solutioning, from the dev's side

**Tier 6** · introduces: architecture, epic, readiness gate · builds on: phase-2-planning

Where requirements become decisions and decisions become work. Two things must land: why stories come after architecture, and what the readiness gate is actually protecting.

## Hook

An epic is broken into eight stories. Story one is picked up. Halfway through, the developer realises the feature needs an event queue — nothing in the eight stories accounts for it, three of them assume synchronous calls, and story four is now meaningless.

Ask when this became inevitable. It was inevitable the moment the stories were written before the architecture existed.

## Explain

**`bmad-architecture` makes technical decisions explicit.** Stack, boundaries, data model, patterns, the constraints everything else must respect. Its output is the spine — the invariants that keep everything built from it consistent.

**Why the architecture comes first is the hook, answered.** Database and API decisions determine how work splits. Synchronous versus queued is not a detail; it changes what a slice of work even is. Stories written before those decisions get re-cut the moment they land, and re-cutting stories mid-epic is exactly the compounding rework `practice-scope-stability` warns about.

**`bmad-create-epics-and-stories` turns requirements into implementable work.** An **epic** is a coherent body of work; a **story** is one slice a developer can implement, review and ship. Good slicing is vertical — a story delivers something end to end rather than "the backend part of the thing."

**What a dev takes from the architecture**, which is the consuming question:

- **Which patterns to follow**, so your code looks like the rest of the system.
- **What is already decided**, so you do not re-litigate it in a pull request.
- **What the constraints are** — the boundaries you must not cross even when crossing them would be convenient.

And the important nuance: **following it requires understanding what it was deciding.** A dev who follows the letter while missing the intent will satisfy the document and break the design. If a decision looks wrong, that is a conversation, not a silent deviation.

**`bmad-check-implementation-readiness` is the gate.** It validates that the PRD, UX, architecture and stories cohere, and returns PASS, CONCERNS or FAIL.

**What the gate is really protecting** is worth stating plainly: it is the last moment where a contradiction is cheap. A mismatch found here costs a conversation. The same mismatch found in sprint two costs the rework, the stale artifacts, and the trust. CONCERNS is not a formality to click past — it is someone telling you where the sprint will hurt.

## Show

If `{project-root}/_bmad-output/` holds an architecture document or epic files, open them. In the architecture, find one decision that would change how a story is sliced — there is almost always an obvious one, and seeing it makes the ordering argument concrete rather than theoretical.

Otherwise find the three Phase 3 workflows in `{project-root}/_bmad/_config/skill-manifest.csv` and read the readiness check's description: *validate PRD, UX, Architecture and Epics specs are complete*. Four documents, checked against each other. Ask what it means that this needs its own workflow.

*If nothing is available:* the hook, worked through — have them name which of the eight stories survive the queue decision.

## Check

1. **Why are stories created after the architecture rather than before?** Looking for: technical decisions determine how work splits, so stories written first get re-cut. The keystone question of this topic.
2. **The architecture says use the repository pattern. You think it is wrong for this case. What do you do?** Looking for: raise it — a conversation, not a silent deviation, and not grudging compliance either. Both failure directions are worth naming.
3. **The readiness check returns CONCERNS. What has it actually told you?** Looking for: where the sprint will hurt, at the last moment when fixing it is cheap. Watch for "it is a warning you can proceed past" — technically true and the wrong reading.

## Apply

Have them take a feature they know and name one architectural decision that would change how they would slice it into stories. Then have them slice it both ways. Doing it twice is what makes the ordering argument land rather than being agreed with.

## Misconceptions to expect

- **"The architecture is a diagram."** It is a set of decisions and constraints. The diagram is a projection of it.
- **"Stories are just tickets."** A story is a vertical slice with acceptance criteria and enough context to implement without the conversation in the room.
- **"The readiness gate is bureaucracy."** It is the cheapest place to find a contradiction. Everything after it is more expensive.
- **"If the architecture does not mention it, I decide."** Sometimes true. But check whether it is genuinely out of scope or simply missed — and if missed, say so.
- **"Bigger stories are more efficient."** Bigger stories are harder to review, harder to correct, and hide more decisions.
