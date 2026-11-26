# Models, effort, and self-bias

**Tier 3** · introduces: effort, reasoning budget, self-bias · builds on: llm-basics

The topic that turns into a daily habit for a Dev. **Self-bias is the part that matters most** and the part most likely to be waved through as obvious — it is not obvious, and a learner who only half-believes it will let a model review its own work forever.

## Hook

A team runs the strongest available model on everything and is puzzled that quality has not improved as much as the bill. Meanwhile their review step keeps approving code that turns out to be broken.

Two separate mistakes, and the second is the interesting one.

## Explain

**Tiers are a cost and capability dial.** Within a **model family** there are tiers — larger, slower, more expensive at the top. Reaching for the top tier on everything is not a strategy: a mechanical transformation gains nothing from it, while a genuinely hard design decision may be entirely decided by it. Match the tier to the difficulty of the *reasoning*, not to the importance of the task.

**Effort is a second, separate dial.** Many tools expose a **reasoning budget** — how much thinking the model does before answering, under names like effort levels. Higher effort means more deliberation, more time and more cost. Tier and effort are independent: a mid-tier model at high effort and a top-tier model at low effort are genuinely different instruments.

**Self-bias is the third idea and the one to slow down on.** A model reviewing its own output is a poor reviewer. Not because it is agreeable — because the assumptions that produced the mistake are the same assumptions it brings to the review. If it misread the requirement while writing, it will misread it the same way while checking. The blind spot is shared, so the error is invisible from the inside.

**And by `llm-basics`, tiers of one family share a lineage.** Same training, same tendencies, therefore substantially the same blind spots. Two tiers of one family reviewing each other is better than nothing, but it is not independence.

**So: a different model family for review.** Not a different session, not a lower temperature, not a sterner prompt — a different family, which brings different assumptions to the same code. This is why BMad's sprint loop specifies one family for building and another for reviewing, and the learner will meet the exact recipe in their role workflow. What they need here is the reason, because a recipe outlives its model names and a principle does not.

**Say the general form plainly:** *the thing that checks the work should not share a blind spot with the thing that produced it.* That is an old engineering idea — it is why authors do not copy-edit their own manuscripts — and the learner probably already believes it in every other context.

## Show

Their own tool's controls. In Claude Code, the model can be switched and effort levels set per invocation. Show where, and name the current setting — most learners have never looked.

Then the concrete recipe their role will formalise, presented as an illustration rather than a rule to memorise:

| Step | Model | Effort | Why |
| --- | --- | --- | --- |
| Story creation | Opus | high | The story is the contract for everything downstream |
| Story development | Opus | xHigh | The hardest reasoning in the cycle |
| Code review | **Sonnet** | ultrahigh | **A different family, deliberately** — independence, not weakness |

Ask them why the review row changes family but keeps a high effort level. That question tests whether self-bias landed, because the obvious-but-wrong reading is that review is the cheap step.

*If the tool exposes no controls:* the table alone works. The reasoning is the content.

## Check

1. **Why is a model a poor reviewer of its own work?** Looking for: shared assumptions, therefore shared blind spots — the mistake is invisible from inside. Reject "it is biased towards itself" without a mechanism; that is the vocabulary, not the idea.
2. **Two tiers of the same family — one writes, the other reviews. Good enough?** Looking for: better than self-review, but they share a lineage and therefore much of the blind spot. Different family is the real answer. This question is the whole topic.
3. **When is the top tier the wrong choice?** Looking for: mechanical or well-specified work where the reasoning is not the hard part. If they cannot name a case, they have kept "bigger is better" from `llm-basics`.

## Apply

Have them take a piece of work they have done with AI and assign a tier and effort to each step, with a reason for each. Then ask which step should change family and why. Doing it on their own work is what makes it stick.

## Misconceptions to expect

- **"Use the best model for everything."** Expensive, slower, and no better on work whose difficulty is not reasoning.
- **"A fresh session is enough independence."** A new window with the same model brings the same assumptions. Independence is about the model, not the session.
- **"Review is the cheap step."** Review is where errors are caught. It earns a high effort budget — it just should not share a family with the author.
- **"Prompting it to be critical fixes self-bias."** It helps at the margin and does not address the mechanism. It cannot notice what it cannot see.
- **"Self-bias means models are sycophantic."** Related but different. This is about shared blind spots, not agreeableness.
