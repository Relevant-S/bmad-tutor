# Memory and persistence

**Tier 2** · introduces: memory, persistence, AGENTS.md, CLAUDE.md · builds on: context-window, harness

Resolves the question `context-window` deliberately left open. It is also the topic that makes BMad's whole document-driven approach obvious in retrospect, so land it well.

## Hook

You spend an hour with an agent working out how your project should handle errors. Good session, real decisions. Tomorrow you open a new session and it suggests the pattern you rejected.

They already know why — the window was cleared. So the real question is the useful one: *if the window is not memory, where does memory live?*

## Explain

**Memory is files. There is no other mechanism.** Anything that must survive a session ending has to be written down somewhere outside the conversation and read back in later. That is the whole of it, and it is less sophisticated than people expect.

**Which reframes what an agent's memory actually is:** not a store the model maintains, but a set of files that something writes and something reads back into a fresh window.

**Project instruction files are the common case.** `CLAUDE.md` in Claude Code, `AGENTS.md` as the cross-tool convention. Conventions, constraints and decisions go there, and the harness loads them at the start of every session. This is the answer to the problem `prompt-and-system-prompt` left hanging: that is where a durable rule belongs.

**Structured state files are the other case.** A file that records where work has got to — what is done, what is in progress, what was decided. A new session reads it and knows the state without anyone re-explaining. This is exactly how BMad works: the PRD, the architecture document, the story files, `sprint-status.yaml`. The learner will meet these by name soon, and the important thing to establish now is that they are not paperwork. **They are the memory.** The conversation is disposable; the files are the project.

**And this is why a fresh window costs nothing.** If the state is in files, starting clean loses only the debris. Everything that mattered is on disk and one read away. Say this and let it sit — it is the load-bearing insight behind the practice they meet in `practice-fresh-context`, and it is what makes that practice feel cheap rather than burdensome.

## Show

This module's own memory, which is the tidiest example available:

```
_bmad/memory/bmad-tutor/
├── BOND.md                 who they are — name, language, role, tool
├── TOPICS-MASTERY.md       every topic, its status, the evidence
├── MISCONCEPTIONS.md       wrong ideas that came up, and whether they are fixed
├── GLOSSARY.md             every term introduced, with a one-line gloss
└── sessions/YYYY-MM-DD.md  what happened each session
```

Open `TOPICS-MASTERY.md` with them and find their own entry for a topic they have already done — with the evidence line recording what they actually demonstrated. Then the point: this conversation will end and be gone, and that file will still be there. It is how the next lesson will know not to re-teach this one.

If they have a `CLAUDE.md` or `AGENTS.md` in a project of their own, look at that too — it is the same idea aimed at conventions instead of progress.

*If the memory folder is unavailable:* the learner has not been onboarded and this lesson should not have started. Otherwise use any project instruction file.

## Check

1. **Where does an agent's memory actually live?** Looking for: files, read back into a fresh window. A hedged or magical answer here means `context-window` did not fully land — say so and check it.
2. **You want a coding convention respected in every session from now on. What do you do?** Looking for: put it in the project instruction file, not in a chat message. This is the practical payoff.
3. **If the state of a piece of work is in files, what does it cost to start a completely fresh session?** Looking for: almost nothing — you re-read the files. This is the insight the whole method rests on; if they get here, they will accept the fresh-window practice without argument later.

## Apply

Have them look at a project they work on and name three things a new session would need to know that are currently nowhere but in their head or in an old chat. That list is a first draft of an `AGENTS.md`, and most learners find it uncomfortably long.

## Misconceptions to expect

- **"The model learns from our conversations."** It does not. Nothing you say changes the model. Something outside it may write notes.
- **"Memory means the tool remembers automatically."** Some tools do write notes for you — but the mechanism is still a file being written and re-read, and knowing that is the difference between using it well and being surprised by it.
- **"Documentation is overhead."** In this setting documentation *is* the memory. That reframing is the topic's real work.
- **"If it's in the chat history, it's saved."** History is not context. A long conversation still gets cleared, compacted, or simply not reloaded.
