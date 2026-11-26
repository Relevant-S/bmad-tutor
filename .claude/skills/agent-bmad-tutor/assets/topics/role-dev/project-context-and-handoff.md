# Project context and the handoff chain

**Tier 7** · introduces: project-context.md · builds on: phase-3-solutioning, memory-and-persistence

Closes the loop the learner has been circling since `prompt-and-system-prompt`: where a durable rule lives, and how documents carry context between phases without anyone being in the room.

## Hook

Every session, the same corrections. *We use snake_case for columns.* *Errors go through the Result type, not exceptions.* *Tests live beside the source, not in a tests directory.*

You have said all three, in every session, for two weeks. Ask them why it keeps happening. They have the answer already — the window is cleared each session, and a correction made in conversation dies with it.

## Explain

**`project-context.md` is where those rules live.** It holds the conventions every agent on the project should respect: tech stack, naming, error handling, deployment targets, code style, anything load-bearing about how this codebase works. It lives at `{project-root}/_bmad-output/project-context.md`, and it is loaded so agents start with it rather than discovering it through correction.

Write it by hand, or generate a first draft with **`bmad-generate-project-context`** from the architecture or the existing codebase — usually easier to edit a generated draft than to face a blank file.

**This is the answer to a question they have been carrying.** In `prompt-and-system-prompt` they learned that a chat instruction gets outnumbered. In `memory-and-persistence` they learned that memory is files read back into a fresh window. This is that, aimed at conventions. Make the connection explicit — it is satisfying, and it makes the file feel earned rather than assigned.

**It is a guide in the `guides-and-sensors` sense:** feedforward, steering before the agent acts. The complement is a sensor — a linter that catches the violation after. A convention with a guide but no sensor is followed most of the time; with both, it converges.

**What belongs in it and what does not:**

- **Belongs:** conventions that are load-bearing and non-obvious. The Result-type rule. The test layout. Anything you have corrected twice.
- **Does not:** things the model can see from the code, restated architecture (point at it instead), and anything transient. A bloated context file is paid for on every session, which is `token-economics` in daily practice.

**The handoff chain is the same idea at phase scale.** Each document becomes context for the next:

```
brief → PRD → architecture → epics/stories → story file → code
```

The PRD tells the architect what constraints matter. The architecture tells the dev which patterns to follow. The story file gives one implementation focused, complete context. **Each link exists so the next step does not need the previous conversation** — which is exactly what makes a fresh context window per workflow cost nothing.

**Where the chain breaks, it breaks silently.** A story file assembled from a stale PRD produces code that correctly implements a requirement nobody wants any more. Nothing errors. This is why `practice-scope-stability` cares about stale artifacts, and why the readiness gate checks the documents against each other.

## Show

If `{project-root}/_bmad-output/project-context.md` exists, open it and ask which rules would otherwise be corrected in conversation. If not, find `bmad-generate-project-context` in `{project-root}/_bmad/_config/skill-manifest.csv`.

Then something closer: the tutor's own `{project-root}/_bmad/memory/bmad-tutor/BOND.md`. Same pattern at a smaller scale — stable facts written once, loaded by every lesson, so nobody re-asks their language every session. They have been on the receiving end of the technique for their whole time here.

*If nothing is available:* have them list the three corrections they repeat most on their current project. That list is a first draft.

## Check

1. **You correct the same convention every session. Where should it live, and why does a chat message not work?** Looking for: `project-context.md`, because the window clears and the correction dies with it.
2. **What is the story file for, in one sentence?** Looking for: focused, complete context so implementation can start in a fresh window without the earlier conversation. This is the handoff chain in miniature.
3. **A story file was assembled from a PRD that changed last week. What happens?** Looking for: code that correctly implements a stale requirement, with nothing flagging it. The silence is the point.

## Apply

Have them draft five lines of `project-context.md` for a project they actually work on — real conventions, not placeholders. Then ask which of the five a linter could enforce, and note that those two now have both a guide and a sensor.

## Misconceptions to expect

- **"`project-context.md` is a readme."** A readme is for humans. This is loaded into the window and changes what agents do.
- **"More context is better."** Paid on every session. Load-bearing and non-obvious only.
- **"The architecture already says this."** Then point at it rather than restating it — two copies drift, and a stale copy is worse than none.
- **"The handoff chain is just documentation."** It is the mechanism that makes a fresh window cost nothing.
- **"If the chain breaks I will notice."** You will not. Nothing errors — that is what makes stale artifacts expensive.
