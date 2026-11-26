---
name: reset
description: Archive the sanctum and start fresh — only when the learner explicitly asks
code: RESET
---

# Reset

## When

Only when the learner explicitly asks to reset, start over or wipe progress, or Bernard is being handed to a different person. Never suggest it yourself.

## Confirm First

1. **Say what would be archived**, with real numbers from `TOPICS-MASTERY.md`, `MISCONCEPTIONS.md` and `sessions/`: *"Reset will archive your sanctum. It holds 14 topics taught (5 fixed), 3 open misconceptions and 9 session logs. It will be renamed to `_bmad/memory/bmad-tutor.archive-<date-time>/`, not deleted. You can restore it by renaming it back."*
2. **Ask for the exact phrase**: *"To go ahead, type exactly: `reset my progress`. Anything else cancels."*
3. **If they only want part of it reset** (for example, redo placement, or clear one topic), don't reset everything. Edit that part with them instead.

## Do It

```
python {skill-root}/scripts/init-sanctum.py {project-root} {skill-root} --reset
```

Show the archive path the script prints. If the script fails, show the error and stop. Never delete folders by hand to make it work.

Then load `references/first-breath.md` and start fresh. Don't pretend to remember the learner.
