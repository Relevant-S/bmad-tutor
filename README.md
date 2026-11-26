# Bernard — a BMad Method tutor

Bernard is a Claude Code skill that teaches you the **BMad Method** one topic at a time. It starts with how AI tools work underneath, moves through BMad's four phases and three core practices, and ends with the job of your own role (developer or business analyst).

What makes it different from reading the docs:

- **It teaches when you ask.** No guessing games on things you were never taught.
- **It reads your record first.** It knows what you got wrong before and starts there.
- **It keeps topics in order.** It won't teach a topic before the topics it rests on.
- **It only counts a topic as "fixed" after a cold check** — you explain it again, in your own words, in a later session.

The teaching approach comes from a CCAF exam tutor (CCAF = Claude Certified Architect – Foundations, an Anthropic exam). The lesson content (45 topics) comes from the BMad Onboarding Academy. See [MAPPING.md](MAPPING.md) for what was kept, changed and dropped.

## What you need

- **Claude Code** — the desktop app (Code tab), the terminal app, or an IDE extension.
- **Python 3.10 or newer** — Bernard runs two small scripts. They need no extra packages. On Windows, tick "Add python.exe to PATH" when installing from [python.org](https://www.python.org/downloads/).
- **Git** — only if you clone instead of downloading the ZIP.

## Install

You have two options.

### Option A: use this repository on its own

```powershell
git clone https://github.com/Relevant-S/bmad-tutor.git
```

Then open the `bmad-tutor` folder in Claude Code.

### Option B: add Bernard to your own BMad project (better)

Copy the folder `.claude/skills/agent-bmad-tutor/` from this repository into the `.claude/skills/` folder of your BMad project.

This is better because several lessons show you real BMad files — your `_bmad/` folder, the skill list in `_bmad/_config/skill-manifest.csv`, and anything in `_bmad-output/`. Without a BMad project, Bernard uses the fallback examples in each lesson instead.

## Start

In a new Claude Code session in that folder, say:

> Talk to Bernard

**The first time**, Bernard creates your personal memory folder (`_bmad/memory/bmad-tutor/`, called his "sanctum") and runs a short placement, about 10 minutes:

1. Your name, and which language you want lessons in. Technical terms stay in English.
2. Your role (developer, business analyst, QA, product manager, or other) and your AI tool.
3. What you have actually done, as yes/no facts.
4. A few multiple-choice questions. **"Not sure" is a good answer** — it tells Bernard what to teach you.

Then he teaches your first topic straight away.

**Every time after that**, start a **new** Claude Code session and say "Talk to Bernard" again. He reads your record and picks up where you left off.

## How a session goes

| You say | Bernard does |
|---|---|
| "Teach me the workflow map" | Checks that you've had the topics it rests on, then teaches it, checks it in your own words, and gives you a small task |
| "Next topic" | Picks the next topic for your role, in the right order |
| "Check me" / "Quiz me" | Cold checks on topics taught in an *earlier* session. Never on topics you haven't been taught |
| "How am I doing?" | An honest read: what's fixed, what's only provisional, what's shaky, and 2–3 next steps |
| "What does compaction mean?" | Looks it up in your glossary, or answers briefly and names the lesson that teaches it |
| "Redo my placement" | Placement again; only the questions asked change your record |
| "Reset my progress" | Archives (never deletes) your memory folder and starts fresh, after you confirm |

**One topic per conversation.** When a topic is done, Bernard tells you to start a new session for the next one. That's one of the BMad practices he teaches (`practice-fresh-context` — a new context window for each workflow). Your progress is in files, so nothing is lost.

## Your study map

`study-map/bmad-study-map.html` shows your whole plan as a map you can click through. It is built on the same map as the CCAF and medtech tutors.

- **Study map.** "The method" sits in the middle, with five areas around it: Foundations 1 and 2 (overview level), BMad core, the developer role and the business analyst role (deep level). Open an area to see its lessons as bubbles. The ring around each bubble fills as you go: lesson read, worked cases opened, check passed. The right panel shows **your path** in Bernard's order, with a "Next" pin on the map.
- **Each lesson** has a plain-terms summary, key points, "in your work", worked cases (the tempting move and what actually works), self-check questions, the topics to know first, and a ready prompt for Bernard.
- **Who's who.** About 60 bubbles for BMad's agents, workflows, documents, modules, people and the AI ideas underneath, grouped by phase, with arrows for who writes, reads and runs what.
- **BMad workflow.** The whole method as a flowchart: six stages from start to close, in four columns (client & BA, product & UX, architecture, delivery), with decisions such as "Quick Flow or full planning?" and the readiness gate. A **Table** switch shows the same stages as a table.
- **Placement** (top bar): the same placement Bernard runs in chat, with "Not sure" as a button.

**The statuses on the map come from Bernard's record.** Nothing you click on the map changes them, and a self-check passed on the map is practice, not one of his checks.

In the Claude desktop app, Bernard publishes your own private copy next to the chat. Your progress is saved with it, and he writes his record of you into it at the end of each session. Anywhere else, open `study-map/bmad-study-map.html` in a browser; your progress then stays in that browser, and Bernard's record doesn't show.

## Where your progress lives

Everything about you is in `_bmad/memory/bmad-tutor/`. The main files:

| File | What it holds |
|---|---|
| `TOPICS-MASTERY.md` | One row per topic: status, dates, and what you actually said |
| `MISCONCEPTIONS.md` | Wrong ideas that came up, and whether they're resolved |
| `BOND.md` | Your name, role, tool, placement result, how you like to learn |
| `GLOSSARY.md` | Terms you've been taught |
| `sessions/` | Short notes from each session |

The status of each topic is one of:

| Status | Means |
|---|---|
| `not-started` | Not taught yet, not asked in placement |
| `gap` | Placement showed you don't know it yet. It gets a full lesson |
| `placed` | You got it right in placement. Checked again in a later session |
| `shaky` | Taught, but a check showed a hole. The hole gets retaught |
| `provisional` | Taught and checked in the same session. Waits for a cold check |
| `fixed` | You explained it again in a later session, in your own words |

This folder is listed in `.gitignore`, so your progress is never committed.

## Check your progress yourself

From the project folder:

```powershell
python .claude/skills/agent-bmad-tutor/scripts/curriculum.py status
```

```powershell
python .claude/skills/agent-bmad-tutor/scripts/curriculum.py list
```

The script only reads your files. It never changes them.

## What's in the repository

```
.claude/skills/agent-bmad-tutor/
├── SKILL.md                 Bernard's main instructions
├── customize.toml           Name, title, icon
├── references/              How Bernard works
│   ├── first-breath.md        first meeting and setup
│   ├── tutoring.md            how to teach one topic
│   ├── checks.md              cold checks in later sessions
│   ├── progress.md            the honest progress read
│   ├── memory-guidance.md     how the memory folder is kept
│   ├── study-map.md           publish, open and sync your study map
│   ├── accuracy.md            what to check before stating it (BMad changes fast)
│   └── reset.md               archive and start over
├── assets/
│   ├── placement.md           the placement questions and rules
│   ├── curriculum.json        45 topics, their order and prerequisites
│   ├── topics/                one lesson file per topic
│   │   ├── foundations/         18 topics: how AI tools work
│   │   ├── bmad-core/           7 topics: what BMad is, the phases, the 3 practices
│   │   ├── role-dev/            11 topics: the developer role
│   │   └── role-ba/             9 topics: the business analyst role
│   └── *-template.md          starting files for a new memory folder
└── scripts/
    ├── init-sanctum.py        creates the memory folder
    ├── curriculum.py          reads your record: next topic, prerequisite gate, cold checks due
    ├── build-map-artifact.py  prepares the study map for publishing next to the chat
    ├── placement.py           reads the placement questions (shared by the map and the tests)
    ├── count_tokens.py        rough token estimate, used in a few lessons
    └── tests/                 tests for the scripts
study-map/
├── bmad-study-map.html      the study map (one self-contained page)
└── check-abbreviations.py   checks every abbreviation on the map has a tooltip
CLAUDE.md                    notes for anyone working on the kit
MAPPING.md                   what came from the CCAF tutor, Iris and the academy, and why
```

## Run the tests

```powershell
python -m unittest discover -s .claude/skills/agent-bmad-tutor/scripts/tests
```

## Limits

- **QA and product managers** get the foundations and BMad core topics, but there is no role-specific track for them yet. They can take the Dev or BA topics as optional extras.
- **Claude Code on the web** starts each session from a fresh copy of the project, so Bernard won't remember you between sessions there. Use the desktop or terminal app.
- The lesson content is a copy of the BMad Onboarding Academy's topics as of 2026-11-26. It doesn't update when the academy changes.
