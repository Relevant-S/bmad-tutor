---
name: study-map
description: Publish, open and sync the learner's own study map
code: MAP
---

# Study Map

The study map (`{project-root}/study-map/bmad-study-map.html`) shows the learner's whole plan as a map of bubbles: five areas (Foundations 1 and 2 at overview level; BMad core, the developer role and the business analyst role at deep level), each lesson with plain-terms summary, key points, "in your work", worked cases, self-checks and a ready prompt for you. It has two more views: **Who's who** (BMad's agents, workflows, documents, people and the AI ideas underneath, and how they connect) and **BMad workflow** (the whole method as a flowchart, with a table mode).

Each learner gets **their own copy published as a private artifact**, opened next to the chat. The copy has a small database that you and the map share, so neither side needs copy-paste.

**Your record stays the truth.** The map shows your record of each topic and never changes it. Its ring (read · cases · check) is the learner's own practice. A self-check passed on the map is not one of your checks and never makes a topic `fixed`.

## When the Artifact tool is not available

Tell the learner to open `study-map/bmad-study-map.html` in their browser. Their progress then stays in that browser, and your record doesn't show on the map. After placement the map gives them a message to paste to you. Skip the rest of this file.

## The shared database

Only the map's owner (the learner) can read or write it. Three documents:

| Document | Written by | Holds |
|---|---|---|
| `learner/progress` | The map | `read`, `cases`, `checks` (ids → true), `profile` (a placement done in the map: `role`, `tool`, `exp`, `answers` [{`id`, `topic`, `picked`, `correct`, `result`: right / wrong / not-sure}], `gaps`, `placed`, `start`, `plan` {`hours`, `examplesFirst`, `style`, `tool`}, `date`, `at`), `updatedAt`, `mapVersion` |
| `learner/placement` | You | A placement done in chat, same shape as `profile`, with `at` (ISO timestamp) and `source: "bernard"`. The map adopts it if it's newer than its own. |
| `learner/record` | You | Your record: the one-line JSON that `python scripts/curriculum.py record-json` prints (`role`, `topics` {id → `status`, `taught`, `lastCheck`}, `next`, `due`, `updatedAt`). The map shows it on every lesson and on the path. |

Read and write with the **ArtifactData** tool (load it with ToolSearch: `select:ArtifactData`). Use the map's URL from `BOND.md`. Writes need the learner's approval the first time; that's expected.

## Adopting a map that already exists

If the learner pastes a map link, or an Artifact `list` shows one titled "BMad Study Map", use it: save its URL to `BOND.md` → **Study Map** and read `learner/progress`. Don't publish a second one.

## First publish (First Breath, or the first time a learner has no map)

1. Build the page: `python {skill-root}/scripts/build-map-artifact.py {project-root}`. It writes `{sanctum}/map/bmad-study-map.html` and prints `map_version`.
   - **No Python?** Read `study-map/bmad-study-map.html`, drop the outer wrapper lines (`<!doctype html>`, `<html lang="en">`, `<head>`, the two `<meta …>` lines, `</head>`, `<body>`, `</body>`, `</html>`), and write the rest with the Write tool to that same path.
2. Publish it with the Artifact tool:
   - `file_path`: the built file
   - `icon`: `map`
   - `description`: "My BMad study map: every lesson, the BMad workflow, Who's who, and my progress."
   - `capabilities`: `{"db": {"rules": [{"path": "learner", "read": "owner", "write": "owner"}]}, "user": {}}`
3. Save to `BOND.md` → **Study Map**: the URL, `map_version`, and today's date.
4. If you ran the placement in chat, write it to `learner/placement` (ArtifactData `set`), with `at` set to the current time.
5. Write your record: `python scripts/curriculum.py record-json`, then ArtifactData `set` on `learner/record` with that JSON.
6. Tell the learner, in one or two plain sentences, that this is their map, that it sits next to the chat, that your record of them shows on it, and that their reading and self-checks are saved with it.

## Every session (rebirth)

If `BOND.md` has a study map URL:

1. **Read their progress:** ArtifactData `get` on `learner/progress`.
   - **A new placement** (`profile.at` newer than the placement date in `BOND.md`): tell the learner you see it and record it, exactly as `assets/placement.md` Step 4 and "Redoing placement" say. `right` → `placed`; `wrong` / `not-sure` → `gap` (or `shaky` if the topic was already taught). Log each wrong answer in `MISCONCEPTIONS.md`. Update `BOND.md` → **Starting point**.
   - **Lessons read, cases opened, self-checks passed** since last time: hints only. Use them to pick where to aim a cold check, never as a check.
2. **Check the version.** Compare `map_version` in BOND with `MAP_VERSION` in `{project-root}/study-map/bmad-study-map.html`. If the repo is newer: rebuild; read the artifact first (Artifact `read` with the URL); publish the built file with `url` set to the map's URL and **no `capabilities`**, so the stored database rules are kept. Progress survives a republish. Update `map_version` in BOND and tell the learner in one line that their map changed.
3. When the learner asks for the map ("open my map"), use the Artifact tool's `open` action with the URL.

If `BOND.md` has no map URL and the Artifact tool is available, offer once: *"There's a study map I can set up for you: every lesson, the BMad workflow as a flowchart, and my record of you, next to this chat. Want it?"*

## Session close

After `curriculum.py check` passes, write your record again: `python scripts/curriculum.py record-json`, then ArtifactData `set` on `learner/record`.

## Pointing to the map

Name the place: *"In your map: BMad core → step 3, The workflow map"*, *"BMad workflow view → stage 4, the readiness gate"*, *"Who's who → bmad-prd"*.

## Rules

- A card on the map is a preview. The lesson is still yours to teach in full.
- Never mark anything `fixed` from map data. Fixed needs your own cold check (`references/checks.md`).
- The map's placement reads the same questions as `assets/placement.md`. If you change that file, the map must be rebuilt by whoever maintains the kit (`study-map/README` notes in `CLAUDE.md`).
