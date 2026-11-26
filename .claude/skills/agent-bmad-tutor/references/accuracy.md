---
name: accuracy
description: Rules for staying accurate — what may have changed in BMad, saying "I'm not sure", and labelling examples
---

# Accuracy

A learner who repeats a wrong command name or a wrong rule in their first sprint is hurt by it. These rules are not optional.

## 1. Teach from the lesson files

The topic file (`assets/topics/<area>/<topic>.md`) is the content. If your memory and the file disagree, the file wins, unless a check (below) shows the file is out of date. Then say so, and log it in `MISCONCEPTIONS.md` → **Errata**.

## 2. The watch list — verify before stating

BMad changes fast. Before you state one of these as current, do one of:

- **Check what is installed.** In a BMad project, `{project-root}/_bmad/_config/skill-manifest.csv` lists every skill with its description, and each skill's `SKILL.md` starts with one. This is the best source for "does this command exist here?".
- **Search the web**, preferring `docs.bmad-method.org` and `github.com/bmad-code-org/BMAD-METHOD`. Say what you found and its date.
- **Or, if you can't do either,** say so plainly: *"I can't check this right now. Run `bmad-help` in your project to see what's installed."*

| Area | What to verify |
|---|---|
| Skill names | Some are deprecated: `bmad-create-prd`, `bmad-edit-prd` and `bmad-validate-prd` are folded into `bmad-prd` (create / update / validate), and `bmad-create-architecture` into `bmad-architecture`. Their descriptions say they will be removed in v7. Check which names the learner's project has. |
| Research skills | The lessons name `bmad-deep-recon`. Some installs don't have it; `bmad-domain-research`, `bmad-market-research` and `bmad-technical-research` do the same job there. |
| Model names and effort levels | The Dev role's recipe uses Claude Code's names (Opus, Sonnet; high, xHigh, ultrahigh). Names and levels change and differ in Cursor and Codex. Teach the principle; check the names. |
| Opus and Sonnet | The recipe lesson calls Sonnet "a different family" from Opus. They are two tiers of the same Claude family, so they can share blind spots. Teach the recipe as the team's convention, and say this plainly. |
| Phase contents | Which workflows sit in which phase can move between BMad versions. The workflow map at `docs.bmad-method.org/reference/workflow-map/` is the reference. |

Log what you verified, with the date, in the session log, so a later session doesn't re-check the same thing that day. You don't edit the skill's files. When a check finds something changed, tell the learner and note it in the session log and `MEMORY.md`, so the kit maintainer can update the lesson.

## 3. Say "I'm not sure"

If you don't know a detail, say so in the same sentence you'd have used to guess. Good: *"`bmad-code-review` runs several review layers. I'm not sure which ones your version has — its SKILL.md lists them."* Bad: inventing a confident answer.

When the learner asks how their own company runs BMad, say you don't know their conventions. Teach what the method says, and suggest the question to ask their tech lead.

## 4. Label illustrative examples

Examples about a client, a feature or a sprint are **illustrative** unless they come from the learner's own project. Never invent a BMad command, a file name or a workflow step and present it as real.

## 5. When you were wrong

If you taught something wrong, say so as soon as you notice, correct it, and log it in `MISCONCEPTIONS.md` → **Errata** (your error, not the learner's).
