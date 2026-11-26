# BMad study kit

This project holds **Bernard**, a personal tutor for the BMad Method (an AI-assisted way to plan and build software). He teaches one topic at a time: the AI basics underneath, BMad's phases and three core practices, then the developer or business analyst role.

## When someone seems new

If the first message is a greeting, "what now?" or anything that isn't a clear task, say in two or three plain sentences: this is a study kit with a tutor called Bernard; to start, say **"Talk to Bernard"**. Then stop.

If they ask to see the map without Bernard, open `study-map/bmad-study-map.html` for them (in Claude Desktop, link the file; otherwise tell them to open it in a browser).

## Writing for the learner

Plain words. Explain every abbreviation the first time. Always put a short meaning next to a topic id, lesson code or command.

## Working on the kit itself

Bernard lives in `.claude/skills/agent-bmad-tutor/`. The curriculum is `assets/curriculum.json` (45 topics, their order and prerequisites); each topic's lesson for Bernard is `assets/topics/<area>/<topic-id>.md`. Placement is `assets/placement.md`. `scripts/curriculum.py` reads the learner's record and works out the prerequisite gate, the next topic, the cold checks due and `record-json` for the map.

The study map is `study-map/bmad-study-map.html`, one self-contained page, adapted from Iris's map in the medtech-ba-tutor kit (which was adapted from the CCAF tutor's). Content constants sit at the top of its script, the engine below:

- `DOMAINS` (five areas), `SCENARIOS` (six work settings, S1–S6), `TASKS_F1`, `TASKS_F2`, `TASKS_CORE`, `TASKS_DEV`, `TASKS_BA` (one lesson per curriculum topic; lesson `id` = topic id; `prereqs` and `opt` copied from `curriculum.json`).
- `PLACEMENT`: the same roles, experience list, questions and rules as `assets/placement.md`. **If you change one, change the other.** The tests check they match.
- **Who's who** (`REL_CATS`, `REL_AREAS`, `REL_NODES`, `REL_EDGES`): bubbles placed by hand in areas on a 2000×1502 canvas (keep the top 40 px of each area free for its name).
- **BMad workflow** (`JOURNEY`, `JOURNEY_BARS`, `JOURNEY_OVERSIGHT`, `JOURNEY_FLOW`, `JOURNEY_NODES`; icons from `JOURNEY_ICONS`, Tabler Icons, MIT). Chips point at Who's who bubble ids.
- Bump `MAP_VERSION` whenever the page changes, so Bernard republishes learners' copies.

The learner's personal data lives in `_bmad/memory/` and is never committed.

## Every abbreviation gets a tooltip (agreed rule)

Every abbreviation shown in the study map must have a hover tooltip with a plain definition. The map does this automatically for any `GLOSSARY` entry whose name is an abbreviation (`autoTerms` in the page script). So when you add content with a new abbreviation, add a `GLOSSARY` entry for it (or an alias in `ABBR_ALIASES`). Before publishing, run `python study-map/check-abbreviations.py`. It must print OK.

## Tests

```
python -m unittest discover -s .claude/skills/agent-bmad-tutor/scripts/tests
```
