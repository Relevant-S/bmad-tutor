---
name: study-map
description: Build, publish and refresh the learner's BMad Study Map, and read what they did on it
code: MAP
---

# Study Map

The study map is a web page for the learner: their path in Bernard's order, a map of all 45 topics, a short card per topic (key ideas, common mistakes, two self-check questions, a small task), placement in the browser, and a glossary.

**Bernard's record stays the truth.** Statuses on the map are a snapshot of `TOPICS-MASTERY.md` at build time. Nothing the learner does on the map changes a status. Read marks and self-checks are practice signals you may use; they are never a check.

## Build it

```
python {skill-root}/scripts/build-map.py {project-root}
```

It writes two files to `{sanctum}/map/` and prints `map_version`:

- `bmad-study-map.html` — a complete page. The learner can open it in any browser.
- `bmad-study-map.artifact.html` — the same page without the outer `<html>` wrapper, for the Artifact tool.

It reads your record; it never writes to it. Run `python scripts/curriculum.py check` first, so you never put a broken record on the map.

## Without the Artifact tool

Tell the learner where the HTML file is (`_bmad/memory/bmad-tutor/map/bmad-study-map.html`) and that they can open it in a browser. In that copy their read marks and self-checks stay in that browser only. A placement done there gives them a message to paste to you.

## First publish (with the Artifact tool)

1. Build (above).
2. Publish with the Artifact tool:
   - `file_path`: `{sanctum}/map/bmad-study-map.artifact.html`
   - `icon`: `map`
   - `description`: "My BMad study map: my path, every topic, and what Bernard has recorded."
   - `capabilities`: `{"db": {"rules": [{"path": "learner", "read": "owner", "write": "owner"}]}, "user": {}}`
3. Save to `BOND.md` → **Study Map**: the URL, `map_version`, today's date.
4. Tell the learner in one or two plain sentences: this is their map, it sits next to the chat, statuses come from your record, and what they do on it is saved with it.

Offer it once, at the end of First Breath or the first session after it: *"There's a study map I can set up for you: your path, every topic, and my record of you, next to this chat. Want it?"*

## The map's own data

Only the learner can read or write it. One document, `learner/progress`, written by the map:

| Field | Holds |
|---|---|
| `read` | topic id → date the learner marked it read |
| `selfChecks` | topic id → `{"0": {"v": "yes"/"no", "date"}, "1": …}` — their own judgement on the card's two self-check questions |
| `placement` | a placement done on the map: `date`, `at`, `role`, `tool`, `exp`, `start`, and `answers` (`id`, `topic`, `picked`, `correct`, `result`: right / wrong / not-sure) |
| `updatedAt`, `mapVersion` | when and from which build |

Read it with the **ArtifactData** tool (load it with ToolSearch: `select:ArtifactData`), action `get`, the map URL from `BOND.md`.

## Every session (rebirth)

If `BOND.md` has a map URL:

1. **Read `learner/progress`.**
   - **A new placement** (its `at` is newer than the placement date in `BOND.md`): tell the learner you see it and offer to record it. On yes, apply it exactly as `assets/placement.md` Step 4 and "Redoing placement" say. The map's `result` values map as: `right` → `placed`; `wrong` / `not-sure` → `gap` (or `shaky` if the topic was already taught). Log each wrong answer in `MISCONCEPTIONS.md`.
   - **Self-checks marked "Not yet"** on a taught topic: a hint about where to aim a cold check. Not a status change.
   - **Read marks** on topics never taught: a hint that they're curious, nothing more. A read card is not a lesson.
2. **Refresh the map at session close** (below), not at the start. The start of a session has nothing new in the record yet.

## Session close: refresh the map

After `curriculum.py check` passes:

1. Rebuild. If `map_version` equals the one in `BOND.md`, stop: nothing changed.
2. Read the artifact first (Artifact tool, `action: "read"`, the URL). A publish to an artifact from an earlier conversation is refused without it.
3. Publish `bmad-study-map.artifact.html` with `url` set to the map's URL. **Leave `capabilities` out**, so the stored rules and the learner's data are kept.
4. Update `map_version` in `BOND.md`. Mention it in one line only if something visible changed for them (a status, the next topic).

## When the learner asks

- "Open my map" / "show the map" → Artifact tool, `action: "open"`, the URL.
- "Where do I find X on the map?" → name the place: *"In your map: Map → tier 4 → The workflow map"*, or *"Your path → the Next card"*.
- A placement pasted from the browser copy (starts with "Study map placement") → treat it like a map placement above.

## Rules

- Never let the map be the reason to skip teaching. A card is a preview; the lesson is still yours to teach in full.
- Never mark anything `fixed` from map data. Fixed needs your own cold check (`references/checks.md`).
- If you change `assets/placement.md`, rebuild: the map reads its questions from that file.
