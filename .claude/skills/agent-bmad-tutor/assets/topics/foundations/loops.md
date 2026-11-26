# Loops

**Tier 2** · introduces: loop, Ralph loop, autonomous loop · builds on: the-agentic-loop, memory-and-persistence

Marked optional for BA and PM learners. For a Dev it matters, because BMad ships an automated development loop and using it without understanding the mechanism is how people get burned.

## Hook

A task is too big for one context window. Not a hard task — a long one. Forty files to migrate, one pattern, mechanical work. The agent gets through eleven and the window is full.

Ask what happens next. Compaction will not save it: by `context-rot-and-compaction`, that buys room by losing fidelity, and there are twenty-nine files still to go. The window is not the constraint that can be relaxed here.

## Explain

**The move is counter-intuitive: throw the window away and start again.** Not compact it — discard it entirely and begin a fresh one.

**That only works because of `memory-and-persistence`.** If progress is written to files, a fresh window can read them and know exactly where things stand. The loop is:

1. Fresh context window.
2. Read the state from files — what is done, what is next.
3. Do the next piece of work.
4. Write the new state back to files.
5. Discard the window. Go to 1.

**Every iteration starts clean.** No accumulation, no slope, no compaction. Iteration thirty is as sharp as iteration one, because it is not carrying anything from the twenty-nine before it. The files carry the continuity instead.

**This pattern is often called a Ralph loop**, and the general category is an **autonomous loop** — the agent keeps going against a completion goal without a human in each cycle.

**What it demands.** State that is genuinely complete on disk, because anything left only in the window is gone next iteration. A stopping condition, or it runs forever. And work that decomposes into independent pieces — if step thirty needs the full reasoning from step three, no file summary will substitute.

**The connection worth making explicit:** they have just described why a fresh window is not a cost. In a loop, discarding the window *is the mechanism*. That is the same insight the method's central practice rests on, arrived at from a different direction — and it is worth naming that they have now reached it twice.

## Show

BMad's own automated loop, `bmad-dev-auto`, is the real example. It runs one unattended development iteration: small intent in, code out, state written to sprint files. Find it in `{project-root}/_bmad/_config/skill-manifest.csv` and read its description with them.

Closer to hand, `{project-root}/_bmad/memory/bmad-tutor/TOPICS-MASTERY.md` is loop-shaped state: this lesson could end right now, and a completely fresh window could read that file and know precisely which topic is next and why. Their own progress through this curriculum is a loop with a human in it.

*If neither is available:* walk the five steps against the forty-file migration and have them name what would need to be in the state file after each iteration.

## Check

1. **Why does a loop discard the window instead of compacting it?** Looking for: compaction loses fidelity and does not scale; a fresh window has no accumulation at all, and the files hold the state. This is the topic.
2. **What has to be true for a loop to work?** Looking for: state complete in files, a stopping condition, decomposable work. Two of three is `solid`.
3. **What goes wrong if the state file is incomplete?** Looking for: the next iteration starts from a wrong picture and cannot know it — an echo of the compaction problem, and a good sign if they make that link themselves.

## Apply

Have them design the state file for the forty-file migration: what must it record after each iteration for the next one to continue correctly? Then ask what happens if two entries contradict each other. Designing loop state is the practical skill, and it is harder than it looks.

## Misconceptions to expect

- **"A loop is just a long session."** The opposite. A long session accumulates; a loop refuses to.
- **"Loops mean no supervision."** Autonomous per iteration, not unsupervised overall. Someone sets the goal and checks the result.
- **"Loops are for big tasks."** For *long* tasks that decompose. A genuinely hard single problem does not become easier by being restarted.
- **"The agent remembers what it did last iteration."** Only what it wrote down. Everything else is gone — and that is deliberate.
