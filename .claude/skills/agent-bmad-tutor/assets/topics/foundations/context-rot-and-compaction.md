# Context rot and compaction

**Tier 0** · introduces: context rot, compaction · builds on: context-window

This topic seeds the most important practice in the whole method — but **do not state the practice here.** The learner meets it by name later, in `practice-fresh-context`. Your job is to give them the mechanism so completely that when the rule arrives they recognise it as something they had already worked out. A rule the learner derives is a rule they keep; a rule they are handed is a rule they break when it is inconvenient.

## Hook

A long session. Early on, the agent was sharp. Three hours in it is making careless mistakes — not on harder problems, on the same kind of problem it handled cleanly at the start. Nothing about the task got harder.

Ask what changed. The task did not. The model did not. The window did.

## Explain

**Context rot is the quality slope.** As the window fills, output degrades. Not a cliff you fall off at 90% — a slope you have been on for a while before you notice. More material in the window means more to attend to, more opportunity to latch onto something stale, more chance the important line is buried under three file dumps.

**Compaction is what happens when the window runs out.** Rather than failing, the tool summarises the conversation so far and replaces it with that summary, freeing space to continue. In Claude Code it can be triggered deliberately with `/compact`, and it also happens automatically as the window approaches full.

**Compaction is lossy, and that is the entire point of this topic.** It buys room by paying in fidelity. What comes back is a *summary of* the conversation, not the conversation. A summary of a decision is not the decision — it keeps the conclusion and drops the reasoning, the alternatives you rejected, the specific wording you agreed on, the constraint mentioned once in passing.

**And nothing signals what was lost.** This is the part learners underestimate. After compaction the model is not working with a gap it can see; it has a smooth, complete-looking summary and no way to know a constraint used to be there. It will proceed confidently on a degraded version of its own inputs. There is no error, no warning, no gap-shaped hole.

**Now hand it to them.** Ask directly: *given all that, when would you be most reluctant to let compaction happen?* Let them work it out. Most learners arrive at "in the middle of something where the early details matter" on their own. That is the practice, in their own words, and it is worth far more than you stating it. Confirm their reasoning and stop there — do not turn it into a rule, and do not extend it to the case of two separate pieces of work in one session. That extension is the lesson `practice-fresh-context` exists to deliver, and it lands much harder if it is not spoiled here.

## Show

Their own tool, live. In Claude Code the context indicator shows how full the window is, and `/compact` is the manual trigger. Show where it is without running it — a learner who watches their own session get compacted mid-lesson learns the wrong thing at a bad moment.

*If the tool exposes nothing visible:* fall back to the arithmetic. Take the token count of a large project file and ask how many of those fit in a 200,000-token window. Four or five large files and a long conversation is a full window, which is a much smaller budget than most people assume.

## Check

1. **What does compaction actually trade away, and what does it buy?** Looking for: fidelity traded for room. Reject "it deletes old messages" — summarising and deleting are different, and the difference is the whole topic.
2. **Why can the model not tell you what compaction lost?** Looking for: what it has is a smooth summary; there is no marker where the detail used to be. This is the question that separates real understanding from vocabulary.
3. **When would you be most reluctant to compact?** Looking for their own version of "when the early detail still matters to what I am about to do." Anything in that neighbourhood is `solid`. This is the seed, and if they get here unaided the later practice will land as confirmation.

## Apply

Ask them to describe a piece of work they have actually done where losing the details of the first half would have been expensive — and what specifically would have gone wrong. Personal and concrete beats hypothetical every time, and it is the memory that will surface later when they are tempted to take the shortcut.

## Misconceptions to expect

- **"Compaction just deletes the oldest messages."** No — it summarises. A deletion you can notice; a summary you cannot.
- **"The model will tell me if something important was dropped."** It cannot. It does not know.
- **"Compaction is free, it's just housekeeping."** It is a trade, and the currency is fidelity.
- **"Context rot means the model gets tired."** Nothing degrades in the model. The input got worse.
- **"So I should compact early and often to stay ahead of it."** A tempting inversion, and wrong for reasons the learner will not fully have yet. If it comes up, note that compacting is not free either, and leave the full answer to the practice topic rather than pre-empting it.
