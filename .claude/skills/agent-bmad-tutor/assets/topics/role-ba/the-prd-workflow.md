# The PRD workflow

**Tier 9** · introduces: PRD, addendum, validation report · builds on: analysis-for-ba

The BA's central tool. Three intents in one skill, and the two beyond `create` are the ones most BAs never discover.

## Hook

A BA has written a PRD. A week later the client clarifies two requirements and adds a third.

Ask what they do. Almost everyone says: open the file and edit it.

That works, and it also loses the reasoning, skips the consistency check, and leaves no record that anything changed. There is a workflow for this, and it does all three.

## Explain

**`bmad-prd` has three intents.** One skill, three jobs:

- **Create** — a facilitated run producing `prd.md`, plus an `addendum.md` for supporting detail and a `.memlog.md` recording the decisions and the alternatives considered along the way.
- **Update** — resumes against an existing PRD. It reads the memlog first, so a change that contradicts an earlier decision gets **surfaced as a conflict** rather than silently overwriting it. That is the hook, answered: the value is not the edit, it is being told that requirement four already decided the opposite.
- **Validate** — read-only. Grades the PRD against its own standards and produces a **validation report** in HTML and markdown. Writes nothing you have to keep.

**Why the memlog matters more than it sounds.** It records not just what was decided but what was rejected and why. When a client asks in month two why you did not do the obvious thing, the answer is written down. And on update, it is what lets the workflow notice a contradiction — without it, an update is just an edit.

**Validate before you hand over.** This is the habit to build now: a BA who runs validate before the handoff finds the untestable requirement themselves, rather than hearing about it from the tech lead. It costs minutes and it is the difference between handing over a document and handing over a finished one.

**The artifacts, so they recognise them:**

| File | What it is |
| --- | --- |
| `prd.md` | The PRD itself — the contract |
| `addendum.md` | Supporting detail that would bloat the main document |
| `.memlog.md` | Decisions, directions, rejected alternatives |
| validation report | HTML + markdown grading, from the validate intent |

**One practice note, from `practice-fresh-context`:** each run of `bmad-prd` is a workflow, so it gets a new context window. Creating, then later updating, then validating means three separate windows. The memlog is what carries state between them — which is `memory-and-persistence` doing exactly what the learner was told it does.

## Show

Find `bmad-prd` in `{project-root}/_bmad/_config/skill-manifest.csv` and read its description — the three intents are named there. Point out that the deprecated `bmad-create-prd`, `bmad-edit-prd` and `bmad-validate-prd` entries still exist and are consolidated into this one skill, so they know which to use if they meet an old reference.

If `{project-root}/_bmad-output/` holds a PRD with a `.memlog.md` beside it, open the memlog. Seeing rejected alternatives written down usually changes how a BA feels about the format.

*If unavailable:* the hook, with them naming what the update intent gives them that a direct edit does not.

## Check

1. **A client changes a requirement after the PRD is written. What do you run, and what does it give you beyond the edit?** Looking for: the update intent — it reads the memlog and surfaces contradictions with earlier decisions.
2. **What is in the memlog that is not in the PRD?** Looking for: the rejected alternatives and the reasoning. Bonus if they see why that matters in month two.
3. **When should you run validate?** Looking for: before handing over, so you find the problems rather than the tech lead. If they say "if I'm unsure", push — it is a habit, not a fallback.

## Apply

Have them take an existing requirements document and run the validate intent against it mentally — picking two requirements and asking whether someone could test them. Then ask what the validation report would say. Most people find one untestable requirement in the first two.

## Misconceptions to expect

- **"Editing the file is the same as updating."** The edit is the same. The conflict detection and the record are not.
- **"The memlog is process noise."** It is where the reasoning lives, and it is what makes update work.
- **"Validate is for when you are unsure."** It is a pre-handoff habit.
- **"One long session for create, update and validate."** Three workflows, three windows. The memlog carries the state.
- **"The addendum is optional detail nobody reads."** It is where detail goes so the PRD stays readable — which is what makes the PRD usable.
