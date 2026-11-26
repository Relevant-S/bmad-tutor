# Which model, which effort, and why

**Tier 7** · introduces: effort, self-bias, model family (applied) · builds on: the-sprint-loop, models-effort-and-self-bias

**The topic this curriculum exists to deliver.** It becomes a daily habit, and it is the one a learner is most likely to reduce to a table they copy without understanding.

**Teach the reasoning first, the table second.** A dev who understands self-bias applies the principle correctly when the model names change — and they will change. A dev who memorised the table will apply it wrongly the moment it does. Hold a higher bar here than anywhere else in this curriculum.

## Hook

A team runs the strongest available model on every step of the sprint loop. Costs are high, which they expected. What they did not expect: code review keeps approving code that turns out to be broken in ways that look obvious afterwards.

Ask what is going wrong. The cost is a separate, smaller problem. The review failure is the interesting one, and it has nothing to do with the model being weak.

## Explain

**Two dials, and they are independent.** From `models-effort-and-self-bias`: the **model family** and its tier is one dial; **effort** — how much the model deliberates before answering — is another. A mid-tier model at high effort and a top-tier model at low effort are different instruments, not points on one line.

**Now the review failure.** The reviewing model was the same family as the writing model. Same lineage, same training, substantially the same blind spots. If it misread the requirement while writing, it misreads it the same way while reviewing. The mistake is invisible from inside — not because the reviewer was careless, but because it shares the assumption that produced the error.

Say the general form, because it is what survives: **the thing that checks the work must not share a blind spot with the thing that produced it.** They already believe this everywhere else — it is why authors do not copy-edit their own manuscripts, and why you ask someone else to look at the bug you have been staring at for an hour.

**So the recipe.** Present it only after the reasoning has landed:

| Step | Model | Effort | Why |
| --- | --- | --- | --- |
| `bmad-create-story` | **Opus** | **high** | The story is the contract for everything downstream. A vague story is the most expensive defect in the loop — it produces working code that solves the wrong problem, and nothing catches that because the code is fine. |
| `bmad-dev-story` | **Opus** | **xHigh** | The hardest reasoning in the cycle: real implementation against real constraints, with the most room to go subtly wrong. |
| `bmad-code-review` | **Sonnet** | **ultrahigh** | **A different family, deliberately.** Independence is the point. The high effort keeps the review rigorous — this is not the cheap step. |

**The two things people get wrong about that table:**

- **"Review uses a smaller model, so review is less important."** Backwards. The family changes for independence; the effort stays high because review is where errors are caught. Reading Sonnet as "the cheap one" inverts the whole design.
- **"Story creation could use something cheaper."** It is the contract. Everything downstream inherits its defects, and a defect there survives review — because the code correctly implements the wrong thing.

**Why story creation earns a strong model** is worth its own beat, since it is the least intuitive row. `bmad-create-story` assembles context from the PRD and architecture into a story file that development will trust completely. Judgment about what matters and what to include is exactly the kind of work a stronger model does better, and the cost of getting it wrong is not caught anywhere downstream.

**On other tools.** The names are Claude Code's. On Cursor or Codex the tiers and effort controls are named differently, and the principle is unchanged: strongest for creation and development, a different family for review, effort high throughout. If they ever cannot apply the table, they can still apply the sentence.

## Show

Their own tool's controls — how to switch model and set effort. In Claude Code both are set per invocation. Have them find it now rather than reading about it; a dev who has not located the control will not use it under pressure.

Then the check that costs nothing: ask which model they used the last time they had something reviewed. Almost always the same one that wrote it, and almost always without having decided that.

*If the tool exposes no controls:* the table plus the reasoning is the content. The sentence is portable.

## Check

1. **Why does the review step change model family rather than just starting a fresh session?** Looking for: a new session with the same model brings the same blind spots — independence is about the model, not the conversation. This is the question that separates understanding from memorisation, and the one to be strict on.
2. **Why does story creation deserve the strongest model?** Looking for: it is the contract; its defects are inherited by everything downstream and survive review because the code correctly implements the wrong thing.
3. **Your team switches tools next year and these model names mean nothing. What do you carry over?** Looking for the principle: strongest for creation and development, different family for review, effort matched to reasoning difficulty. If they can only recite the table, that is `shaky` however confidently they say it — and tell them why you are marking it that way.

## Apply

Have them write the recipe for their own tool, in their own words, as three lines they could pin next to their desk. Then ask what they would do if only one model family were available — the honest answer is that you lose real independence and must compensate with human review, and knowing that is better than pretending the recipe still holds.

## Misconceptions to expect

- **"Sonnet for review means review is the cheap step."** The most damaging misreading of the table. Different family, high effort.
- **"Use the strongest model everywhere."** Cost without benefit on work whose difficulty is not reasoning — and it actively breaks review by removing independence.
- **"A fresh session gives independence."** Same model, same blind spots.
- **"Telling the model to be critical fixes self-bias."** Helps at the margin, does not address the mechanism. It cannot see what it cannot see.
- **"This is just a cost optimisation."** Cost is a side effect. The recipe is about independence and matching reasoning to difficulty.
