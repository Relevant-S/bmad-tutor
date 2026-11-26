# Subagents

**Tier 2** · introduces: subagent, context isolation · builds on: harness, context-window

Marked optional for BA and PM learners — check the role in the profile before scheduling it. For a Dev it is genuinely useful, because it explains a capability they will otherwise use badly or not at all.

## Hook

You need to know which of forty files touch a particular function. An agent could read all forty — and then be carrying forty files' worth of text for the rest of the session, to answer one question whose answer is a short list.

Ask what they would do instead. The instinct — *someone else should read them and just tell me the answer* — is exactly right, and it is the whole topic.

## Explain

**A subagent is a separate agent, with its own context window, given a task by the main agent.** It works, it returns a result, and its window is discarded.

**Context isolation is the point.** The subagent reads forty files in *its* window. The main window receives only the answer. Forty files were read; forty files were never in the conversation. By `context-window` and `context-rot-and-compaction`, that is the difference between a session that stays sharp and one that slopes.

**The trade-off is real.** The subagent starts cold: it knows only what it was told. If the task needs context the main agent holds, that context has to be handed over explicitly, and a poorly briefed subagent confidently returns something useless. Delegation is cheap in window and expensive in briefing.

**Which decides when it is worth it.** Delegate when the work involves reading a lot to produce a little, when the result is a conclusion rather than material you need in full, and when the task is describable without the whole conversation. Do not delegate when you need the material itself, or when the briefing would be longer than the work.

**Parallelism is a side benefit, not the point.** Several subagents can work at once, which is faster. But the reason to reach for one is the window, not the clock.

## Show

If this environment supports subagents, the cleanest demonstration is the shape of the exchange rather than a live run: the main agent sends a task description, receives back a short structured result, and the intermediate reading never appears in the transcript.

This project offers a closer parallel that costs nothing to run:

```
python .claude/skills/agent-bmad-tutor/scripts/curriculum.py list
```

The script reads the curriculum catalogue and the mastery file and returns a summary. Neither file entered the window — only the answer did. That is the same economics as a subagent, achieved with a script. Point out that the script version is deterministic and free, and that when the job needs judgment rather than parsing, a subagent is the version that can do it.

*If neither is available:* the forty-files scenario from the hook, worked through out loud, is enough.

## Check

1. **What does delegating to a subagent actually save you?** Looking for: the intermediate reading happens in a different window and never enters yours. If they say "it's faster", that is the side benefit — push for the window answer.
2. **When is delegating a bad idea?** Looking for: when you need the material itself, or when briefing costs more than doing it. A learner who sees no downside will over-delegate and get confident nonsense back.
3. **What is the main risk of a subagent's answer?** Looking for: it started cold and may have been briefed badly, and you cannot see the work it did. You get a conclusion without the evidence.

## Apply

Have them take a real task and split it: what should happen in the main window, and what should be handed off. Then have them write the brief they would send. The briefing is where people discover how much unstated context they were relying on.

## Misconceptions to expect

- **"Subagents share the main agent's context."** They do not. That is the entire point, and it is why briefing matters.
- **"More subagents means better results."** More subagents means more cold starts and more briefings to get right.
- **"A subagent is a smaller or weaker model."** It is a separate context, not necessarily a different model.
- **"Delegating is always cheaper."** Cheaper in the main window. The work still happens and is still paid for.
