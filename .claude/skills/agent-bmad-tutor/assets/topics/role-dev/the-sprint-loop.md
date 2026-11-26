# The sprint loop in practice

**Tier 7** · introduces: sprint, story slug · builds on: phase-4-implementation

The daily cycle. They know the seven workflows; this is running them, with the rhythm and the rules that keep it from degrading. Everything here is about repetition done well.

## Hook

Two developers, same project, same week.

One picks up three stories in parallel because they are all small, works in one long session, and ends the week with three branches half-done and a review queue nobody wants.

The other does one story at a time, start to finish, each in its own window. Three stories shipped and reviewed.

Ask what the second one is doing that the first is not. It is not speed and it is not skill.

## Explain

**The loop, per story:**

```
bmad-create-story   →  bmad-dev-story   →  bmad-code-review   →  next
   context               code + tests        approve / changes
```

Between stories, `bmad-sprint-status` shows where things stand. At epic end, `bmad-retrospective`.

**One story at a time, and this is the load-bearing rule.** Not because parallelism is inefficient, but because each story is a unit of *context*. A story file exists to give one implementation focused, complete context. Two stories in flight means two contexts in one head — and if in one window, two contexts in one window, which is `context-rot-and-compaction` by another name. Finishing one before starting the next is what keeps every story getting the full benefit of its own preparation.

**Each step in its own context window.** `bmad-create-story` finishes, its output is the story file, and the window is done. `bmad-dev-story` starts fresh and reads that file. This is `practice-fresh-context` at the granularity they will actually work at — three fresh windows per story, and the handoff between them is a file, not a conversation.

Say this plainly, because it is the moment the practice becomes concrete: **the story file is the handoff.** It exists precisely so the development step does not need to have been in the room for the story-creation step.

**`sprint-status.yaml` is the source of truth, not your memory.** Which story is next, what is blocked, what is done. A **story slug** identifies each one. Reading the file beats asking, and beats remembering — and by `memory-and-persistence`, it is the only thing that survives the session anyway.

**Review is part of the loop, not a phase after it.** A story is not done when the code works; it is done when it has been reviewed and approved. Stories that pile up unreviewed are the first developer's failure mode, and the review backlog is where a sprint quietly dies.

**What "done" means:** acceptance criteria met, tests passing, review approved, status updated. All four. Anything less and the sprint status is lying, and everyone downstream is reading a lie.

## Show

If the project has a `sprint-status.yaml`, open it — the shape tells the story better than any description. Show how a story moves through it.

Otherwise find `bmad-sprint-status` in `{project-root}/_bmad/_config/skill-manifest.csv` and trace the loop against the seven workflows they already know.

The most useful thing to show is the handoff itself: `bmad-create-story` writes a story file; `bmad-dev-story` reads it in a brand-new window and needs nothing else. Ask what would have to be true for that to work — the answer is everything the story file carries.

*If nothing is available:* have them narrate their last week of work as loop iterations and count how many stories were genuinely finished before the next was started.

## Check

1. **Why one story at a time, when three small ones could go in parallel?** Looking for: each story is a unit of context, and parallel stories mean split or merged contexts. Reject "focus" alone as the answer — push for the context argument.
2. **`bmad-create-story` has finished. What does `bmad-dev-story` need from that session?** Looking for: nothing from the session — it needs the story file, in a fresh window. This is the practice made concrete, and it is the best check in the topic.
3. **A story's code works and tests pass. Is it done?** Looking for: not until reviewed, approved, and the status updated. If they say yes, the sprint-status-is-lying consequence is worth spelling out.

## Apply

Have them walk one real story through the loop out loud, naming which window each step happens in and what file carries the handoff. Then ask where their current process merges two steps into one window — most do, usually creation and development.

## Misconceptions to expect

- **"One at a time is slower."** It is slower to start the second story and faster to finish both. Half-done work is not progress.
- **"Small stories can share a window."** Small is not the variable. Separate contexts are separate contexts.
- **"Sprint status is for the manager."** It is how the next session knows what to pick up, including yours.
- **"Review can wait until the end of the sprint."** A batched review queue is where sprints die, and late feedback is the most expensive kind.
- **"The loop is rigid."** The loop is rigid on purpose — that is `agent-vs-workflow`. `bmad-correct-course` exists for when reality genuinely intervenes.
