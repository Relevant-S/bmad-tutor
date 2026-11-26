# Quick Flow, and when it is a shortcut you pay for

**Tier 7** · introduces: Quick Flow · builds on: phase-4-implementation

Short and genuinely useful. Quick Flow is real and legitimate, and a curriculum that only taught the full path would produce developers who run enterprise planning for a one-line fix. The skill is choosing deliberately.

## Hook

Two tasks, same morning.

- Fix a date that renders in the wrong timezone on one report.
- Add multi-currency support to billing.

Ask whether both deserve a PRD, an architecture document and an epic breakdown. Obviously not. Then the harder question: **where exactly is the line, and how do you know which side you are on before you start?**

## Explain

**Quick Flow skips phases 1 to 3 for small, well-understood work.**

- **`bmad-quick-dev`** — one unified flow: clarify intent, plan, implement, review, present. Produces a small spec and the code.
- **`bmad-dev-auto`** — one unattended iteration of the development loop. Small intent in, code out. This is the autonomous loop from `loops`, applied to real work.

**Scale-adaptive is a design feature, not a loophole.** Full planning on a trivial change is its own failure: it costs hours and produces artifacts nobody reads. The method adapting to the size of the work is the point.

**The line is not size. It is uncertainty.** This is the beat that matters, because "small" is the wrong test and the one everyone reaches for.

Quick Flow is right when:

- The requirement is unambiguous — you could write the acceptance criteria yourself, right now, and be confident they are correct.
- No architectural decision is involved. You are working inside existing patterns.
- The blast radius is contained and understood.
- If you are wrong, it is cheap to find out and cheap to undo.

**Quick Flow is the wrong choice when any of those fails** — regardless of how few lines it looks like. A one-line change to a shared authentication path is not small. The timezone fix is a genuine Quick Flow candidate; multi-currency touches the data model, pricing, reporting and tax, and is not, even if someone claims it is "just a column".

**The failure mode has a shape worth naming:** you start in Quick Flow, discover a real decision halfway, and keep going because you have already begun. Now an architectural decision has been made inside an implementation session, with no artifact recording it and nobody reviewing it. That is the silent re-deciding from `dev-role-in-bmad`, arrived at from a different direction.

**The correct move when that happens is to stop.** Quick Flow was the wrong call; that is information, not failure. Back out to the planning path. Stopping costs an hour; continuing costs the decision being invisible forever.

**`bmad-dev-auto` deserves one caution.** Unattended means nobody is watching each iteration, so it wants work that is genuinely well specified and verifiable — by `verification-and-ground-truth`, the loop is only as good as the ground truth it can check itself against. Tests that actually cover the change are what make it safe.

## Show

Find both workflows in `{project-root}/_bmad/_config/skill-manifest.csv` and read the descriptions. Note that `bmad-quick-dev` includes review — Quick Flow skips planning, not verification, and that distinction is worth pausing on.

*If unavailable:* the two hook tasks, with the four criteria applied to each out loud.

## Check

1. **What actually decides between Quick Flow and the full path?** Looking for: uncertainty, not size. If they say "how big it is", give them the one-line auth change and ask again.
2. **You are in Quick Flow and hit a real architectural decision. What do you do?** Looking for: stop and back out to planning. Watch for "make the decision and note it" — noting it where, reviewed by whom?
3. **What does Quick Flow skip, and what does it keep?** Looking for: skips phases 1-3, keeps implementation and review. A learner who thinks it skips review has misread it.

## Apply

Have them take the last five tickets they worked on and sort them into Quick Flow and full path, justifying each with the four criteria rather than by size. The disagreements with their own first instinct are the valuable part.

## Misconceptions to expect

- **"Quick Flow is for when you are in a hurry."** It is for when the work is genuinely well understood. Hurry is not a property of the work.
- **"Quick Flow means no process."** It has a defined flow including review. It skips planning phases, not rigour.
- **"Small change means Quick Flow."** Size is not the test. A one-line change to a shared path can be the riskiest thing you do all month.
- **"Once I have started in Quick Flow I should finish there."** Sunk cost. Backing out is cheap compared to an unrecorded architectural decision.
- **"`bmad-dev-auto` means I can walk away from anything."** Only where the work is well specified and the tests genuinely verify it.
