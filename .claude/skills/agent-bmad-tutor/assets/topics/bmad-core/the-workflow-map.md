# The workflow map

**Tier 4** · introduces: phase, PRD, epic, story, sprint · builds on: bmad-layout-and-help

The topic every role workflow assumes. A Dev will be told to understand all four phases; a BA will be told where their ownership ends. Neither instruction means anything without this map. Teach the shape and the handoffs, not the workflow list — they can always look the list up.

## Hook

A team hands a developer a one-page brief and asks for an estimate. The developer asks what happens when a payment fails. Nobody knows. Two weeks later the feature is built, and it turns out the answer changes the data model.

Ask where that should have been caught. The honest answer is: at a stage that did not exist.

## Explain

**Four phases, each producing what the next one needs.** That is the whole design, and the phrase to keep is *each document becomes context for the next phase*.

**Phase 1 — Analysis (optional).** Explore the problem before committing. `bmad-brainstorming`, `bmad-forge-idea`, `bmad-deep-recon`, `bmad-product-brief`, `bmad-prfaq`. Skipped when the concept is already clear.

**Phase 2 — Planning.** Define what to build and for whom. `bmad-prd` produces the **PRD**, the requirements document everything downstream reads. `bmad-ux` covers experience where it matters; `bmad-spec` distils intent into a tight contract.

**Phase 3 — Solutioning.** Decide how, and break it down. `bmad-architecture` makes technical decisions explicit. `bmad-create-epics-and-stories` turns requirements into implementable work — an **epic** is a body of related work, a **story** is one implementable slice. `bmad-check-implementation-readiness` is the gate: PASS, CONCERNS or FAIL before anyone writes code.

**Stories come after architecture, and the order is not arbitrary.** Database and API decisions determine how work splits. Stories written first get re-cut the moment the architecture lands. This is the question in the hook, answered.

**Phase 4 — Implementation.** Build it one story at a time. `bmad-sprint-planning` initialises tracking; then per story `bmad-create-story` → `bmad-dev-story` → `bmad-code-review`. `bmad-sprint-status` tracks the **sprint**, `bmad-correct-course` handles significant mid-flight change, `bmad-retrospective` closes an epic.

**Quick Flow is the parallel track.** `bmad-quick-dev` and `bmad-dev-auto` skip phases 1–3 for small, well-understood work. Real and legitimate — the method is scale-adaptive, and running full planning for a one-line fix is its own failure.

**The through-line worth stating explicitly:** the PRD tells the architect what constraints matter; the architecture tells the dev which patterns to follow; the story file gives focused context for one piece of implementation. Without that chain, agents make inconsistent decisions — which is the `context-engineering` problem at project scale.

## Show

The map itself, at `https://docs.bmad-method.org/reference/workflow-map/` if they can reach it — worth seeing that this is documented and not folklore.

Locally, `{project-root}/_bmad/_config/skill-manifest.csv` carries every workflow with its description. Find the phase-2 and phase-4 entries together and put the names beside the phases.

If the project has anything in `{project-root}/_bmad-output/`, open it. A real PRD or story file beats any description, and shows them what an artifact actually looks like.

*If nothing is available:* the four phases against a project they have worked on — what was decided at each stage, and what was written down.

## Check

1. **Why are stories created after the architecture rather than before?** Looking for: technical decisions determine how work splits, so stories written first get re-cut. The keystone question of this topic.
2. **What does the dev in the hook actually need, and which phase should have produced it?** Looking for: the failure behaviour is a requirement — phase 2, the PRD. Credit them if they note the architecture would then have depended on it.
3. **When is Quick Flow the right choice, and when is it a shortcut you pay for?** Looking for: small and well-understood versus anything where the requirements are genuinely unclear.

## Apply

Have them take a feature they have shipped and place it on the map: what existed for each phase, what was skipped, and where the pain landed. The pain almost always traces to a skipped phase, and finding that themselves is worth more than being told.

## Misconceptions to expect

- **"You must run every phase."** Phase 1 is optional and Quick Flow skips three. Scale-adaptive is a design feature.
- **"The PRD is a formality."** It is the input to every later phase. A vague PRD produces a vague architecture and stories that miss.
- **"Phases are handoff meetings."** They are documents. The artifact is the handoff.
- **"Once implementation starts, planning is done."** `bmad-correct-course` exists for real change — but it is a controlled exception, which is `practice-scope-stability`.
- **"I only need my own phase."** A dev consumes every upstream artifact. Their role workflow makes this explicit.
