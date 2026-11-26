# Phase 4 — the workflows you own

**Tier 6** · introduces: sprint-status.yaml, story file, retrospective · builds on: phase-3-solutioning

The map of the dev's own phase: seven workflows, what each is for, what each produces. Deliberately a map, not a manual — `the-sprint-loop` teaches running it. Keep this session about recognising the pieces.

## Hook

A developer knows `bmad-dev-story` and uses it for everything. Stories get implemented; the sprint drifts anyway. Nobody can say what is done, two stories were built from a stale understanding, and the epic ends with no one having asked what went wrong.

Ask what is missing. They are using one workflow out of seven, and the other six are not ceremony — each one prevents something specific.

## Explain

Seven workflows. Give each one line and what it produces, and resist teaching the loop — that is the next topic.

**Setup, once per project**

- **`bmad-sprint-planning`** — initialises tracking and sequences the work. Produces **`sprint-status.yaml`**, the living dashboard of which stories are done, in progress or blocked. Run once, not per story.

**Per story, in order**

- **`bmad-create-story`** — prepares the next story for implementation. Produces a **story file**: acceptance criteria plus all the context an implementer needs, gathered from the PRD and architecture so the implementation step does not have to go looking. This is the most under-rated workflow in the set.
- **`bmad-dev-story`** — implements it. Produces working code and tests.
- **`bmad-code-review`** — validates the implementation. Approves or requests changes.

**Around the loop**

- **`bmad-sprint-status`** — where things stand. Reads the tracking file rather than asking people.
- **`bmad-correct-course`** — handles significant mid-sprint change deliberately: assess impact, update what must be updated, re-sequence. The controlled exception from `practice-scope-stability`.
- **`bmad-retrospective`** — after an epic completes. What was learned, what to change.

**The story file deserves a second sentence,** because it is where the method's whole approach shows up in miniature. It exists so that implementation starts with focused, complete context in a fresh window — the PRD's relevant requirements, the architecture's relevant constraints, the acceptance criteria, all in one place. That is `context-engineering` applied to one unit of work, and it is why `bmad-create-story` is a separate step rather than something folded into development.

**What the hook was missing, concretely:** no `sprint-planning`, so no tracking and no sequence. No `create-story`, so each implementation started by reconstructing context — badly, and differently each time. No `code-review`, so nothing caught the stale understanding. No `retrospective`, so the same thing will happen next epic.

## Show

Find all seven in `{project-root}/_bmad/_config/skill-manifest.csv` and read them as a set. Seeing them listed together makes the shape obvious in a way describing them does not.

If `{project-root}/_bmad-output/` holds a `sprint-status.yaml` or a story file, open it. A real story file is the single most useful artifact to show a new dev — point out how much context it carries and ask where each piece came from.

*If nothing is available:* have them list what they would need in front of them to implement a story cold, with no one to ask. That list is what `bmad-create-story` assembles.

## Check

1. **Which of the seven runs once per project rather than once per story?** Looking for `bmad-sprint-planning`. A small check that they read the set rather than skimming.
2. **Why is creating the story a separate workflow from implementing it?** Looking for: it assembles focused context so implementation starts complete in a fresh window. This is the topic's real question, and a good answer reaches back to `context-engineering`.
3. **What breaks when a team only ever runs `bmad-dev-story`?** Looking for at least two of: no tracking, context reconstructed badly each time, nothing catching errors, nothing learned between epics.

## Apply

Have them map their current team's process onto the seven — what exists under a different name, what is done informally, what is genuinely absent. Most teams have review and nothing resembling `create-story`, and noticing that gap is the useful outcome.

## Misconceptions to expect

- **"`bmad-create-story` writes the story from scratch."** The story already exists from Phase 3. This prepares it for implementation by gathering context.
- **"Sprint planning runs every sprint."** Once per project to initialise tracking. The name misleads.
- **"Code review is optional if the tests pass."** Tests check what they cover. `verification-and-ground-truth` explains the gap, and `model-and-effort-recipe` explains who should do the reviewing.
- **"Retrospectives are a management ritual."** It is the only workflow that changes how the next epic runs.
- **"I can run these in any order."** The per-story three are a sequence, and each consumes the previous one's output.
