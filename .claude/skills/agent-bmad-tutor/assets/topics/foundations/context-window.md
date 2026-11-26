# The context window

**Tier 0** · introduces: context window · builds on: llm-basics

The single most load-bearing topic in tier 0. Three of BMad's practices are consequences of it, and a learner who is fuzzy here will treat those practices as arbitrary rules. Take the time.

## Hook

The agent was excellent for the first half hour. Then it started re-suggesting an approach you had already rejected, and asked you something you had answered twice.

Ask the learner what they would conclude. Almost everyone says some version of "it forgot." Hold that word and come back to it at the end, because it is the wrong one and the right one is the whole topic.

## Explain

**The context window is everything the model can see this turn.** The system prompt, every message either of you has sent, every tool result, the full text of every file that has been read. It is one flat space, and the model has no access to anything outside it.

**It is finite, and measured in tokens.** Large — hundreds of thousands of tokens in current models — but fixed. When it is full, something has to give.

**It is not memory.** This is the beat to slow down on. Memory implies storage that persists and gets recalled. The window is more like a desk: everything you are working with is on it, all at once, and when the session ends the desk is cleared. Nothing carries to the next session on its own. The model did not forget in the hook — either the earlier exchange was pushed out, or it is still on the desk but buried under everything piled on top since.

**Everything on the desk costs the same.** A 2,000-line file you read to find three lines occupies the window as if you needed all 2,000. A log you dumped in to search for one error is still sitting there for the rest of the session. Cost here is not only money — it is space that something more useful could have occupied.

**And everything on the desk competes for attention.** The more that is in the window, the more there is to attend to, and the more chance of attending to the wrong thing. That consequence is the next topic; plant it and move on.

## Show

Two numbers, side by side, using the tutor's token estimator (about four characters per token — an estimate, not the exact count):

```
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/SKILL.md
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/assets/curriculum.json
```

The skill file is a few pages a human would read in a couple of minutes. The curriculum file is machine data a person rarely reads. Compare the token counts, then ask which one they would rather have spent their window on — and point out that reading either one is a single command that feels equally cheap at the time.

*If those files are unavailable:* use any small source file and any generated or lock file in the project. The contrast is what teaches; the specific files do not matter.

## Check

1. **Where does the model's knowledge of this conversation live, and what happens to it when the session ends?** Looking for: in the window, and it is gone. If they say "it's saved" or "it learns from it", that is the misconception this whole topic exists to remove.
2. **You dump a 5,000-line log into the conversation to find one error message. What did that cost you, and what would have been better?** Looking for: it occupies the window for the rest of the session; searching the file and pasting the relevant lines would cost a fraction.
3. **Is the context window the model's memory?** The trap question, and worth asking bluntly. Looking for a clear *no*, with something like "it is what it can see right now" behind it. A hedged answer here is `shaky`, not `solid`, however confident the earlier answers were.

## Apply

Ask them to look back over this conversation and name the single largest thing in the window right now. Usually it is a file that was read, not anything either of you wrote. That realisation lands harder than any explanation.

## Misconceptions to expect

- **"The model remembers me between sessions."** It does not, unless something outside the model writes state down and puts it back. `memory-and-persistence` is where that gets resolved; here, the answer is a flat no.
- **"A bigger window is always better."** More room is more room, not more skill — and the next topic shows a filling window actively costing quality.
- **"Reading a file is free."** The most expensive assumption on this list, and the one most likely to survive the lesson. Test it directly if their answer to question 2 is vague.
- **"It forgot."** Keep correcting this. Precision here is what makes `context-rot-and-compaction` land.
