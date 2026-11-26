# Where Bernard came from

Bernard combines three sources:

- **The teaching approach** comes from Richard, a CCAF exam tutor (CCAF = Claude Certified Architect – Foundations, an Anthropic certification exam). Source: `ccaf-practice-exam/.claude/skills/agent-ccaf-tutor/`.
- **The study map and some house rules** come from Iris, a medtech BA tutor built the same way as Richard (`medtech-ba-tutor`). Her map is Richard's map, extended with a "Who's who" view and a flowchart view.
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
| Study map (HTML page published next to the chat, with placement, lessons and progress) | **Kept, taken from Iris's version** | The same page and engine: bubbles with rings that fill (read · cases · check), a "Next" pin, your path in the right panel, Placement / Fit map / Reset progress in the top bar, and a shared database with the tutor. Content replaced with BMad: five areas, 45 lessons with worked cases and self-checks, six work settings. Changed: the path follows Bernard's order and the prerequisite gate; each lesson shows Bernard's record (status and dates) and "Know these first"; the check part of the ring also completes once Bernard has taught and checked the topic; the map's placement asks the same questions as Bernard's. A first attempt of mine with a different design was dropped |
| Decision map (exam rules as yes/no charts) | **Replaced by Iris's flowchart view** | Exam-specific. Instead, the "BMad workflow" view (adapted from Iris's "Transplant journey") shows the whole method as a flowchart and a table |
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

## Iris (medtech-ba-tutor), part by part

| Iris part | Kept / Changed / Dropped | Why |
|---|---|---|
| Study map engine, Who's who view, journey flowchart and table | **Kept** | See the study map row above. Who's who now holds BMad's agents, workflows, documents, modules, people and AI ideas. The journey became "BMad workflow": six stages, four columns, decisions and dead ends |
| Tooltip rule and `check-abbreviations.py` | **Kept** | Every abbreviation on the map gets a plain definition on hover, checked before publishing |
| House rules (plain language, never a bare code, check what may have changed, say when unsure, label examples) | **Kept** | In `SKILL.md`. They match the owner's own writing rules |
| `accuracy.md` with a watch list | **Kept, rewritten for BMad** | BMad renames and retires skills, and model names change. The watch list covers deprecated skill names, the research skills, model and effort names, and the Opus/Sonnet note |
| "Where we left off" in `MEMORY.md`, and asking before teaching | **Kept** | Better continuity: Bernard asks "last time we finished X; start Y?" before teaching |
| Map-first placement in First Breath | **Kept** | Placement is easier with buttons than in chat |
| `learner/practice` (quiz scores the tutor writes into the map) | **Changed** | Bernard writes `learner/record` instead: his status for every topic, the next topic and the cold checks due |
| Two depth levels (overview and deep) | **Kept** | Foundations is the overview level; BMad core and the roles are the deep level |
| "If the learner says 'I don't know', try one prompting question first" | **Dropped** | The owner's rule: teach directly on anything not yet taught |
| Generated quiz bank and question history | **Dropped** | The owner asked to drop the question bank. The map's self-checks and Bernard's cold checks cover it |
| A light prerequisite rule ("offer a 2-sentence bridge") | **Replaced** | Bernard's gate blocks the topic and names the one to teach first |
| Interview practice, cheat sheets, sources register | **Dropped for now** | Not part of this request. Easy to add later |
