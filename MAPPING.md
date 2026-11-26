# Where Bernard came from

Bernard combines two sources:

- **The teaching approach** comes from Richard, a CCAF exam tutor (CCAF = Claude Certified Architect – Foundations, an Anthropic certification exam). Source: `ccaf-practice-exam/.claude/skills/agent-ccaf-tutor/`.
- **The lesson content** comes from the BMad Onboarding Academy, a set of five skills: `bma-agent-tutor` (the guide, "Orin", who places and routes but never teaches), `bma-foundations` (AI basics), `bma-bmad-core` (BMad concepts and the three core practices), `bma-role-ba` (business analyst role) and `bma-role-dev` (developer role).

## Why Bernard exists

In the academy, the lesson skill for BMad concepts opened its review mode by asking the learner to recall "the workflow map" (BMad's four phases) from memory. The learner had never been taught it: placement had skipped it. The record already listed what they got wrong, but the lesson didn't use it.

Comparing the two tutors:

| Richard (CCAF) does better | The academy does better |
|---|---|
| Teaches directly when asked | One topic per conversation |
| Reads the records before teaching | A prerequisite gate: no topic before the topics it rests on |
| Keeps turns short | Mechanism before rule for the core practices |
| Saves cold checks for a later session | |

Bernard keeps all seven.

## Design choices (decided with the owner)

| Question | Choice | Why |
|---|---|---|
| One skill or several? | **One skill** | One persona places, teaches, checks and tracks. No handoffs between skills, so nothing gets lost between "the guide" and "the teacher" — which is where the academy's workflow-map problem came from |
| Persona name | **Bernard** | A nod to the B in BMad. Different from "Richard" and "Orin", so the three don't get mixed up |
| Progress script? | **Markdown records + a small read-only script** | Records stay readable by a person. The script (`curriculum.py`) only reads them, and does the error-prone parts the same way every time: the prerequisite gate over 45 topics, "what's next", "which cold checks are due", and "may this be marked fixed?" |
| Import the old academy record? | **No, start fresh** | The new placement runs from scratch |

## The CCAF tutor, part by part

| CCAF part | Kept / Changed / Dropped | What Bernard does instead, and why |
|---|---|---|
| Persona with a memory folder ("sanctum") | **Kept** | Same idea: a persona that forgets everything between sessions and rebuilds itself from files in `_bmad/memory/bmad-tutor/` |
| The Three Laws and the "Sacred Truth" (never pretend to remember) | **Kept** | Copied almost word for word |
| `SKILL.md` activation: First Breath if no sanctum, otherwise reload | **Kept, changed** | On reload Bernard also runs `curriculum.py status` and reads the misconceptions before teaching. The "is the sanctum up to date?" check is dropped (see "copy references into the sanctum" below) |
| `first-breath.md` (first meeting) | **Changed** | Same flow: confirm name, language, placement, learning style. Exam date and quiz mode questions dropped. Ends by teaching the first topic straight away |
| `assets/placement.md`: role first, experience as yes/no facts, quick check with "not sure" allowed | **Kept, changed** | Same shape. New roles (dev, BA, QA, PM, other) and 17 new BMad questions, chosen by role and experience. Two important changes: (1) a topic not asked stays `not-started` — CCAF counted unasked basics as known, which is exactly how the workflow-map gap happened; (2) a right answer is `placed`, not "known for good" — it still gets a cold check later, because a right letter can be a guess |
| Placement tracks (A Newcomer, B Some background, C Builder) | **Kept, changed** | Renamed to plain words (Newcomer / Some background / Builder). They now set only *how deep* to explain. *Which* topics to teach comes from the record and the prerequisite gate |
| `tutoring.md`: teach directly when asked; Socratic questions only for a wrong answer | **Kept, made stricter** | CCAF still said "if the user says 'I don't know', try one prompting question first". Bernard drops that for untaught topics: if it wasn't taught, teach it |
| `tutoring.md`: ~150 words per turn, ask something every two turns | **Kept** | Same rule |
| `tutoring.md`: read mastery and misconceptions before teaching | **Kept, made a hard step** | "Read the records first" is now step 3 of every lesson, and a Rule That Never Bends in `SKILL.md` |
| `tutoring.md`: the lesson spine (why → concept → traps → task → grade → record) | **Changed** | Replaced by the academy's lesson arc (orient → hook → explain → show → check → apply → record), because the 45 topic files are written for that arc |
| Practical tasks, graded right / wrong / almost right | **Kept** | Adapted from architecture design tasks to BMad tasks from the learner's own job |
| `TOPICS-MASTERY.md` | **Changed** | One row per topic (45 rows), with six statuses: `not-started`, `gap`, `placed`, `shaky`, `provisional`, `fixed`. CCAF used five judgment levels (Solid / Good / Wobbly / Weak / Untested). The new statuses say *how* we know, which is what the cold-check rule needs |
| `MISCONCEPTIONS.md`, with strict "resolved" rules and an Errata section for the tutor's own mistakes | **Kept** | Same rules minus "a bank question agrees" (there is no bank). Placement wrong answers now create entries straight away |
| `PRACTICAL-TASKS.md` | **Kept** | Same |
| "Fixed is earned cold": a pass right after teaching is provisional | **Kept, enforced in code** | `curriculum.py can-fix` refuses `fixed` unless the topic was taught or placed before today. `curriculum.py check` flags any `fixed` row without a later check date |
| `memory-guidance.md`: session logs → curated `MEMORY.md`, size limits | **Kept** | Same discipline, shorter |
| `reset.md`: archive, never delete; exact confirmation phrase | **Kept** | Same |
| `progress.md`: honest headline, then a lettered menu | **Kept, changed** | Weighted exam score dropped. The headline now separates fixed from provisional |
| CREED / PERSONA / BOND / MEMORY / INDEX templates | **Kept, rewritten** | Same files, BMad content. BOND drops exam date and quiz mode; adds tool and lesson language |
| `examination.md`: multiple-choice quizzes, quick and deep modes | **Dropped → `checks.md`** | Replaced by short cold checks using each topic file's own check questions, in the learner's words. Only on topics already taught or placed |
| The 97-question bank (`assets/question-bank/`) and generated questions | **Dropped** | The topic files carry their own check questions. A bank would need constant upkeep and invites letter-guessing |
| Mock exams and `shuffle-exam.py` | **Dropped** | No exam to mock |
| Domain weights (D1 27%, D2 18%, …) and weighted exam score | **Dropped** | BMad has no exam. Order now comes from prerequisites, not weights |
| The official exam guide as top source of truth | **Dropped** | The topic files are the source. The tutor doesn't search the web mid-lesson |
| `QUESTION-HISTORY.md` | **Dropped** | No question bank to track. Cold checks are logged in the session log and the Last check column |
| Study map (HTML page published next to the chat, with placement, lessons and progress) | **Kept, changed** | Added back on request. Same shape: path, lessons, placement in the browser, a shared data store Bernard reads. Three changes: (1) statuses on the map are a snapshot of Bernard's record, and nothing done on the map changes them, so the two can't drift apart; (2) the 45 lesson cards are written for the learner (the topic files are written for the tutor) and live in `assets/map/lessons/`; (3) the page is built by `scripts/build-map.py`, which reads the placement questions straight from `assets/placement.md`, so the map and Bernard always ask the same questions |
| Decision map (exam rules as yes/no charts) | **Dropped** | Exam-specific. A BMad version ("new window or same one?", "is this a scope change?") could come later |
| `study-guide.md`, `common-traps.md`, syllabus files | **Dropped** | Exam-specific. The traps now live in each topic file's "Misconceptions to expect" |
| `init-sanctum.py`, including `--reset` | **Kept, simplified** | Still creates the sanctum from templates. No longer copies `references/` and `scripts/` into the sanctum, and no `--refresh`: the sanctum holds only learner data, so updating the skill updates Bernard without touching progress |
| `CAPABILITIES.md` generated from frontmatter | **Dropped** | The capability table is in `SKILL.md`. One less generated file |
| `customize.toml` | **Kept** | New name, title, icon |

## The academy, part by part

| Academy part | Kept / Changed / Dropped | Why |
|---|---|---|
| 45 topic files (`references/topic-*.md` in the four teaching skills) | **Copied** to `assets/topics/<area>/<topic>.md` | The content. Lines that pointed at academy files (`learner-record.json`, `progress.py`, `skills/bma-foundations/SKILL.md`, a token counter from another BMad module) now point at Bernard's own files, so the lessons still have real things to show |
| Four `curriculum.json` files | **Merged** into one `assets/curriculum.json` | Same topics, tiers and prerequisites. Each topic now has an `area`. The three `practice-*` topics carry a `mechanism_first` flag |
| One topic per conversation | **Kept** | Rule 4 in `SKILL.md`, and the close of every lesson |
| Prerequisite gate | **Kept, in code** | `curriculum.py gate <topic>` walks every prerequisite at any depth and names the one to teach first |
| Mechanism before rule for the three practices | **Kept** | Rule 6 in `SKILL.md`, and a section in `tutoring.md` |
| "Never mark a topic known on self-report" | **Kept** | Placement uses questions, not self-ratings |
| Keep technical terms in English; glossary | **Kept** | `GLOSSARY.md` in the sanctum |
| Stay in the lesson (no web search, no drifting) | **Kept** | Section in `tutoring.md`. The `practice-workflow-vs-research` lesson points at it |
| Role-optional topics (`subagents`, `loops`, `guides-and-sensors` optional for BA and PM) | **Kept** | `curriculum.py` reads them from the curriculum |
| Orin, the separate guide who never teaches | **Dropped** | One persona does it all. The split meant the teacher didn't own the placement result |
| Review mode that opens with cold recall | **Dropped → `checks.md`** | Cold checks run only on topics already taught or placed — the fix for the problem that started this project |
| `progress.py` (831 lines, owns a JSON record) and the HTML progress report | **Replaced** by `curriculum.py` (read-only, reads markdown) | The owner chose readable markdown records plus a small helper |
| Evals folders, analysis reports, `.memlog.md` files, `bma-setup` | **Dropped** | Build-time material for the academy, not needed to teach |

## Not part of this work

Four fixes to the academy's own `bma-bmad-core/SKILL.md` were proposed in the earlier session but not applied. They belong to the academy repository, not this one.
