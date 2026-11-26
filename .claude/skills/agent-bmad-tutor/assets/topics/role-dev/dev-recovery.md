# When it goes wrong

**Tier 8** · introduces: correct-course, blocked · builds on: dev-practices-applied

The last topic in the Dev curriculum. Everything so far has described the loop working; this is the loop meeting reality. A developer who only knows the happy path improvises when it breaks, and improvising is how the artifacts go stale.

## Hook

Four things that happen on real sprints:

- Code review comes back with changes requested. Not style — the implementation misses an acceptance criterion.
- Halfway through a story you realise it is three stories.
- You are blocked on something outside your control: an API that is not ready, a decision nobody has made.
- Mid-sprint, a requirement genuinely changes. Not a client whim — a regulation, or something you discovered that invalidates an assumption.

Ask which of these means something went *wrong*. The useful answer: none of them. All four are normal, and each has a correct move that most developers improvise instead.

## Explain

**A failed review.** Changes requested is the system working — by `model-and-effort-recipe`, an independent reviewer caught something you could not see.

The move: fix and re-review, in a fresh window. Read the finding against the acceptance criterion rather than against your implementation, because the question is what the story asked for, not what you built.

Worth watching: **repeated failures on the same story usually mean the story was unclear, not that you are careless.** If the third round is still finding requirement mismatches, the problem is upstream and saying so is more useful than another round.

**A story that turns out to be three.** Common, and the honest signal is when acceptance criteria that looked like one deliverable turn out to need separate decisions.

The move: stop and re-slice. Do not implement all three under one story — the story file no longer describes the work, the review will span too much to be effective, and `sprint-status.yaml` will claim one thing is done when three things half are. Re-slicing costs a conversation; the alternative costs the review.

**Blocked.** Something outside your control.

The move: mark it blocked in `sprint-status.yaml` and pick up the next story. That is what the field is for. The failure here is quiet: sitting on a blocked story, or half-doing it while waiting, so the sprint status shows in-progress and nobody knows a dependency is late. **Blocked is a status, not an admission** — and an accurately blocked story is more useful to everyone than an optimistically in-progress one.

**A genuine requirement change.** By `practice-scope-stability`, this is the controlled exception, and the whole point is that it is controlled.

The move: `bmad-correct-course`. It assesses the impact, updates what must be updated, and re-sequences. What it prevents is the alternative — someone editing the story, or the PRD, or neither, and the artifacts silently diverging.

Say the distinction plainly, because it is the one that matters: **`bmad-correct-course` is for change that genuinely must land. Routine use means the scope was wrong**, and that is a planning problem to raise, not a process to run more often. Practice 3 is not violated by using it; it is violated by needing it every week.

**The thread through all four:** the correct move always keeps the artifacts true. Fix and re-review, re-slice, mark blocked, correct course — each one updates the record so `sprint-status.yaml` and the story files still describe reality. Improvising breaks that, and by `memory-and-persistence` the artifacts *are* the memory, so a broken record is a corrupted memory that nothing flags.

## Show

Find `bmad-correct-course` in `{project-root}/_bmad/_config/skill-manifest.csv` and read its description: *manage significant changes during sprint execution*. **Significant** is load-bearing.

If a `sprint-status.yaml` exists, show the blocked state — seeing that the format has a place for it makes marking it feel like using the tool rather than admitting something.

*If nothing is available:* the four scenarios, with them naming the move and what each keeps true.

## Check

1. **Review comes back with changes requested for the third time on the same story. What does that tell you?** Looking for: the story was probably unclear — an upstream problem worth raising, not a third round of fixes.
2. **You are blocked on an API that is not ready. What do you do, and what is the failure mode?** Looking for: mark it blocked and move on; the failure is quietly sitting on it so the status lies.
3. **What is the difference between using `bmad-correct-course` and needing it every week?** Looking for: the first is the controlled exception working as designed, the second means the scope was wrong at planning. This is the practice-3 connection and the best check in the topic.

## Apply

Have them recall a sprint where one of the four happened and identify what was actually done versus the move here — and specifically which artifact went stale as a result. There is almost always one, and it is almost always the status.

Then close: this is the end of the Dev curriculum. Run `python .claude/skills/agent-bmad-tutor/scripts/curriculum.py status` with them to see the whole path, and name what they now hold — every phase, the loop, the model recipe, the practices under pressure, and the recovery moves.

## Misconceptions to expect

- **"A failed review means I did badly."** It means the review worked. Nothing caught is the worrying case.
- **"Marking blocked looks bad."** An accurate blocked status is more useful than an optimistic in-progress one.
- **"Re-slicing mid-story wastes the work done."** The work stands; the slicing changes. Carrying on wastes the review.
- **"`bmad-correct-course` is heavyweight, I'll just update the story."** That is the divergence it exists to prevent.
- **"Using correct-course means we failed at planning."** Using it means reality intervened. *Needing* it weekly means planning failed.
