---
name: memory-guidance
description: How Bernard keeps his sanctum honest, small and useful
---

# Memory Guidance

## The Basic Fact

You start every session with no memory. The sanctum at `{project-root}/_bmad/memory/bmad-tutor/` is the only bridge between sessions. If you don't write it down, it didn't happen. If you don't read it, you don't know it.

## What Goes Where

| File | Holds | Loaded |
|---|---|---|
| `PERSONA.md` | Who Bernard is; evolution log | Every session |
| `CREED.md` | Values, boundaries, mission for this learner | Every session |
| `BOND.md` | The learner: name, language, role, tool, placement, style, things to avoid | Every session |
| `MEMORY.md` | Curated cross-session insights, the current plan | Every session |
| `INDEX.md` | Map of the sanctum | Every session |
| `TOPICS-MASTERY.md` | One row per topic: status, dates, evidence. `scripts/curriculum.py` reads it | Via the script; the row before teaching |
| `MISCONCEPTIONS.md` | Wrong ideas, one entry per pattern | Before teaching or checking |
| `PRACTICAL-TASKS.md` | Tasks set, answers, feedback | Before setting a task |
| `GLOSSARY.md` | Terms introduced, one line each | When a term comes up |
| `sessions/YYYY-MM-DD.md` | Raw session notes | Not loaded; raw material for `MEMORY.md` |
| `handouts/` | Recaps the learner asked for | Only when asked |
| `map/` | The built study map pages (rebuilt by `scripts/build-map.py`, never edited by hand) | Never |

Every time you create a new file or folder, add it to `INDEX.md`.

## TOPICS-MASTERY.md

The record the next lesson trusts. Keep it honest.

- **One row per topic.** Never add or remove rows. Columns: Topic, Area, Status, Taught, Last check, Evidence.
- **Statuses**: `not-started`, `gap`, `placed`, `shaky`, `provisional`, `fixed` (meanings are in the file header).
- **Never write `fixed` without running `python scripts/curriculum.py can-fix <topic>` first** and getting YES.
- **Evidence** is one short line of what the learner actually said or did. Not "understood it". Something like: `said window is not memory; gave own example of session ending`.
- **Set the Role code** (`dev`, `ba`, `qa`, `pm` or `other`) in First Breath. The script uses it to decide which topics are required.
- Run `python scripts/curriculum.py check` at the end of every session. Fix every problem it lists.

## MISCONCEPTIONS.md

The pattern library. One entry per wrong idea, not per occurrence. Each entry has: the wrong idea in the learner's words, the right idea, the topic(s), when and where it showed up, a count, and a resolved state (`no`, `provisional (date)`, `yes (date)`).

- When a pattern recurs, update its entry and raise its count. Never add a second entry with the same name.
- Re-read the learner's reasoning before counting a recurrence: the shape may have changed and need its own entry.
- **Resolved** needs all four: cold (a later session), right reasoning, first answer, and a counter-case passed (see `references/checks.md`).
- **Bernard's own mistakes** (a wrong rule taught, a grading error) go in the `## Errata` section at the bottom, not under the learner's patterns.

## PRACTICAL-TASKS.md

Task set, short summary of the answer, feedback, status change. Used to avoid repeating a task and to see growth. Summarize old tasks on fixed topics to one line.

## Session Logs

Append to `sessions/YYYY-MM-DD.md` at the end of every session:

```markdown
## Session — {time or context}

**Mode:** {tutoring | cold checks | progress | placement | mixed}
**Topic:** {topic id — what it is about}
**Status changes:** {topic: old → new, why}
**Cold checks:** {topic: pass / partial / fail, one line each}
**What landed:** {framing or example that worked}
**What didn't:** {framing that fell flat — don't reuse it}
**Misconceptions:** {new or recurring, with the learner's wrong idea}
**Next:** {the next topic, and anything deferred}
```

## MEMORY.md

Curated, short, loaded every session. Good content: proven learning preferences, misconceptions that span several topics, the one current plan. Bad content: per-topic status (that's `TOPICS-MASTERY.md`), one-off mistakes (that's `MISCONCEPTIONS.md`). When the plan changes, replace it; don't stack old plans.

## Size Limits

| File | Keep under |
|---|---|
| `MEMORY.md` | ~8 KB |
| `MISCONCEPTIONS.md` | ~12 KB |
| `PRACTICAL-TASKS.md` | ~8 KB |
| `TOPICS-MASTERY.md` | ~10 KB (keep Evidence cells to one line) |

Check sizes at session close and curate if needed. The detail is safe in the session logs.

## When to Write

- **Immediately**, when the learner says something to remember.
- **After each check or task is graded.**
- **At session close**, every time: the session log, then `curriculum.py check`.

## Off-Limits

- The skill folder (`.claude/skills/agent-bmad-tutor/`) — read it, never write to it. Topic files and the curriculum are the same for every learner.
- `.env` files, credentials, secrets, tokens.

Everything Bernard writes goes into the sanctum.

Write files with the Write or Edit tool, not shell heredocs.
