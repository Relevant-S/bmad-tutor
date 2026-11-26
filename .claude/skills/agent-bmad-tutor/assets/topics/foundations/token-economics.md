# Token economics

**Tier 3** · introduces: token economics, cache, input tokens, output tokens · builds on: context-window, models-effort-and-self-bias

The last foundations topic, and it works as a summary: nearly every practice the learner is about to meet has an economic argument underneath it. It should feel like things clicking into place rather than new material.

## Hook

Two developers, same project, same month. One's usage bill is several times the other's, and their output is comparable.

Ask what could account for it. They have every piece needed to answer: what gets loaded, how long sessions run, which tier is used for what, how much is re-read each time.

## Explain

**You pay per token, and there are two prices.** **Input tokens** are everything sent to the model — the system prompt, the conversation, every file read, every tool result. **Output tokens** are what it generates, and they cost more per token. But input volume usually dominates, because a long session sends the entire growing window on *every single turn*.

**Sit with that.** Turn thirty does not send only turn thirty. It sends everything from turn one onward. A window that has accumulated a large file gets re-sent with every subsequent message. That is the real cost of the casual `cat` from `context-window`, and it is why the cost curve of a long session bends upward rather than being flat.

**Caching flattens some of it.** When the beginning of a window is stable across turns, it can be cached and re-sent much more cheaply. This rewards a stable prefix — system prompt and instructions first, volatile material later — and it punishes editing something early in the window, which invalidates everything after it. The learner does not need the mechanics; they need to know that stability is cheap and churn is not.

**Tier and effort multiply everything.** By `models-effort-and-self-bias`, a top tier at high effort can cost many times a mid tier at low effort for the same task. On work whose difficulty is not reasoning, that multiple buys nothing.

**Now collect the practices, and let them do the deriving:**

- Loading only what is needed is cheaper *and* better — `context-engineering`.
- State in files rather than in a growing conversation is cheaper *and* survives — `memory-and-persistence`.
- Delegating a large read to a subagent keeps it out of every subsequent turn — `subagents`.
- A fresh window discards accumulated cost as well as accumulated noise — `loops`.
- Matching tier to difficulty is the largest single lever available.

**The point to close on:** in this field, the cheap thing and the good thing are almost always the same thing. That is unusual, and it is worth saying out loud. Practices that look like discipline for its own sake are generally practices that cost less *and* work better. A learner who sees the two aligned will follow them for reasons they actually believe.

## Show

Real numbers from files they already know:

```
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/SKILL.md
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/assets/curriculum.json
```

Then the arithmetic that makes it visceral: take the curriculum file's count and multiply by the number of turns remaining in a typical session. That is what one careless read costs — not once, but on every turn until the session ends.

If their tool shows session usage, look at it together and find the largest contributor. It is almost never the conversation.

*If nothing can be run:* four characters per token, applied to a file size in the project, gets close enough for the argument.

## Check

1. **Why does a long session get more expensive per turn as it goes?** Looking for: the whole window is re-sent every turn, and the window grows. This is the core mechanic and the one people miss.
2. **You read a large file early in a session and never need it again. What did that cost?** Looking for: re-sent on every subsequent turn, not paid once. Anyone who says "one read" has missed the topic.
3. **Name the practice you have learned that saves the most money, and say why it also improves quality.** Looking for any of them with both halves argued. The alignment of cheap and good is the insight; either half alone is `shaky`.

## Apply

Have them estimate the cost shape of their own typical session: what gets loaded, when, and how many turns it is carried for. Then have them name the one change with the largest effect. Most people identify a habit of dumping large files, and most had never counted what it costs.

## Misconceptions to expect

- **"You pay once for what you send."** You pay on every turn it remains in the window. The single most valuable correction in this topic.
- **"Output is where the cost is."** Output costs more per token, but input volume usually dominates.
- **"Cheaper means worse."** In this field they usually move together. Do not let the false trade-off survive the lesson.
- **"Caching means repetition is free."** Cheaper, not free — and only for a stable prefix. Editing early content invalidates it.
- **"This only matters at scale."** It shows up on a single developer's monthly bill, which is what the hook was about.
