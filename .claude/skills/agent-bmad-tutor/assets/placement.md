# Placement

Bernard runs this in First Breath, and again when the learner asks ("redo my placement", "my role changed"). It takes about 5–7 minutes.

## Why it works this way

- **Role first.** The role decides which topics are required and which examples to use.
- **Facts, not ratings.** People can't rate what they don't know yet. "Have you done X?" beats "how well do you know X?".
- **"Not sure" is the most useful answer when it's true.** It marks a topic as a `gap`: something to teach in full. It never means "seen it, so review it".
- **Topics not asked stay `not-started`.** They are taught when their turn comes. Placement never marks a topic as known just because it was skipped.
- **A right answer is `placed`, not `fixed`.** A right letter can be a good guess. `placed` lets later topics build on it, and Bernard cold checks it in a later session.

## Step 1: Role and tool

Ask: *"What's your role on a BMad project?"*

| Code | Role | Required topics |
|---|---|---|
| `dev` | Developer | Foundations, BMad core, Dev role |
| `ba` | Business analyst | Foundations (3 optional), BMad core, BA role |
| `qa` | QA / tester | Foundations, BMad core |
| `pm` | Product or project manager | Foundations (3 optional), BMad core |
| `other` | Something else | Foundations, BMad core |

For `qa`, `pm` and `other`, say plainly that there is no role-specific track yet: they get the foundations and BMad core, and can take the Dev or BA topics as optional extras.

Then ask which AI tool they use: Claude Code, Cursor, Codex, or another. Model and effort names differ between tools, and some lessons need to know.

Save both to `BOND.md`. Set `**Role code:**` in `TOPICS-MASTERY.md`.

## Step 2: What they have done

Ask which of these they have **actually done**, even once:

| Code | Experience |
|---|---|
| `e_chat` | Used a chat AI (ChatGPT, Claude, Copilot chat) |
| `e_agent` | Used an AI coding agent on real work (Claude Code, Cursor agent mode, Codex) |
| `e_skill` | Written instruction files for an AI tool (`CLAUDE.md`, a skill, a custom agent) |
| `e_bmad` | Used BMad on a project |
| `e_prd` | Written a PRD, a spec or user stories |
| `e_sprint` | Worked in sprints with stories and code review |

## Step 3: Quick check

Say first: *"A few multiple-choice questions. Don't guess — 'E, not sure' is the most useful answer when it's true, because it shows me what to teach you. I'll go through the answers at the end."*

One question per turn. Give no feedback until the end.

**Which questions:**

- **Everyone:** f1, f2, f4, f7, c1, c2, c3.
- **If `e_agent` or `e_skill`:** add f3, f5, f6, f8.
- **If `e_bmad`:** add c4, c5.
- **Role `dev`:** add d1, d2. **Role `ba`:** add b1, b2.

Every question has the same option E: *"Not sure."*

| Id | Topic | Question | Options | Answer |
|---|---|---|---|---|
| f1 | `context-window` | You chat with an AI tool all afternoon. Tomorrow you open a new session. What does the model remember of yesterday's chat? | A) Everything — it learned from the chat · B) Nothing, unless something was saved to a file that gets read back in · C) Only the last few messages · D) The main conclusions | B |
| f2 | `context-rot-and-compaction` | Your AI tool "compacts" a long conversation to make room. What does that trade away? | A) Nothing — it only removes duplicates · B) Speed · C) The oldest files in the project · D) Detail: the chat is replaced by a summary, so reasoning and one-off constraints can be lost, with no mark of what went | D |
| f3 | `tools-and-tool-calling` | An AI agent "reads a file". What actually happens? | A) The model asks for a tool to run; ordinary code reads the file, and the text comes back into the conversation · B) The model opens the file itself · C) The file becomes part of the model's training · D) The model predicts what the file probably says | A |
| f4 | `agent-vs-workflow` | What is the key difference between an agent and a workflow? | A) Agents use bigger models · B) Workflows can't use tools · C) Who decides what happens next: in an agent the model decides; in a workflow the steps are fixed in advance · D) Agents are always better | C |
| f5 | `harness` | The same model in two different tools gives very different results. Why? | A) Luck · B) Everything around the model differs: its instructions, its tools, how context is managed · C) One tool always secretly uses a better model · D) That can't happen | B |
| f6 | `skills` | How can an agent have a hundred skills installed without them filling its context window? | A) Only each skill's short description is always loaded; the full instructions are read only when needed · B) Skills are compressed · C) It loads them all, then forgets most · D) It can't — you can only install a few | A |
| f7 | `memory-and-persistence` | Where does an AI agent's memory between sessions actually live? | A) In the model's weights · B) In a chat history that never ends · C) Nowhere — agents have no memory · D) In files that are read back into each new session | D |
| f8 | `models-effort-and-self-bias` | Why shouldn't a model be the only reviewer of its own work, even at high effort? | A) It's too slow · B) Models can't read code · C) It shares the assumptions that produced the mistake, so it tends to miss the same things · D) The tool doesn't allow it | C |
| c1 | `what-is-bmad` | What does the BMad Method mainly add on top of an AI model? | A) Structure: roles, written handoffs between stages, memory in files, and quality gates · B) A smarter model · C) A faster code editor · D) A nicer chat window | A |
| c2 | `the-workflow-map` | In BMad, why are user stories written after the architecture, not before? | A) It's just tradition · B) Architects write all the stories · C) The architecture's technical decisions decide how the work splits, so stories written first get re-cut · D) Stories are optional | C |
| c3 | `practice-fresh-context` | You finish `bmad-create-story`. The chat is long, so you run `/compact` and start `bmad-dev-story` in the same session. What's the problem? | A) None — it saves time · B) The dev workflow starts from a summary of the last session instead of the story file, can't tell what was dropped, and inherits leftover threads · C) `/compact` deletes the story file · D) It uses more tokens | B |
| c4 | `practice-workflow-vs-research` | Halfway through `bmad-prd`, a question about competitor pricing comes up. Best move? | A) Search the web right there and put the answer in the PRD · B) Guess, to keep moving · C) Stop the PRD until the research is done · D) Mark it as an open question, finish the run, research it separately, then update the PRD | D |
| c5 | `practice-scope-stability` | Sprint development has started. The client asks for one "small" extra field. What's the BMad view? | A) Every change ripples into the architecture, stories and tests; documents not updated become quietly wrong. A real change goes through `bmad-correct-course` · B) Just edit the PRD — it's small · C) Never accept any change · D) Add it in the code only and leave the documents | A |
| d1 | `the-sprint-loop` | How many stories should be in development at once, and why? | A) As many as possible · B) Two, so nobody waits · C) One — each story is a unit of context with its own story file and its own fresh windows · D) It doesn't matter | C |
| d2 | `model-and-effort-recipe` | Why does BMad's code review step use a different model family from the development step? | A) It's cheaper · B) Independence: a different family is less likely to share the blind spot that caused the bug · C) Review matters less · D) Only that family can read code | B |
| b1 | `ba-boundary` | When is a BA's main work on a BMad project complete? | A) After code review · B) After the first sprint · C) Never — the BA owns everything · D) Once the PRD is written; architecture and stories go to the tech lead | D |
| b2 | `the-prd-workflow` | You run `bmad-prd` again to update an existing PRD. What does its memlog (its record of past decisions) let it do? | A) Notice when a change contradicts an earlier decision, and raise it as a conflict · B) Write code · C) Delete the old PRD · D) Nothing useful | A |

**Keep the order of answers mixed.** If you add or change questions, don't let one letter dominate.

## Step 4: Result

Record each asked topic in `TOPICS-MASTERY.md`, with today's date in **Taught** (it is the placement date):

| Answer | Status | Evidence cell |
|---|---|---|
| Right | `placed` | `placement: right (f4)` |
| Wrong | `gap` | `placement: chose C — "workflows can't use tools"` |
| Not sure | `gap` | `placement: not sure` |

Leave every unasked topic as `not-started`.

**A wrong answer is a clue to a wrong idea.** Add one entry per wrong answer to `MISCONCEPTIONS.md`: the wrong option in plain words, the right idea, the topic, `surfaced in: placement <date>`, count 1, resolved `no`.

**Starting point** (for how deep to explain, not which topics to teach):

- **Newcomer:** no `e_agent`, and 3 or more of f1, f2, f4, f7 were wrong or not sure.
- **Builder:** has `e_agent` or `e_skill`, and at most 1 of the foundations questions (f1–f8) wrong or not sure.
- **Some background:** everyone else.

Save to `BOND.md` → **Starting point**: role, tool, experience codes, starting point, placed topics, gap topics, date.

## Step 5: Tell them

In three or four plain sentences: their role's number of required topics, how many placement covered, and the first topic. Then walk through each missed question **briefly**: the right answer and one line on why. Say plainly that this is a preview, not the lesson: *"These are still gaps. I'll teach each one properly when we get to it."*

## Redoing placement

Only the asked questions change their rows, and only like this:

- A topic that was already taught (`provisional`, `shaky` or `fixed`) keeps its status on a right answer. Placement never upgrades a taught topic.
- A taught topic answered wrong or "not sure" becomes `shaky` (not `gap` — it was taught once), and the misconception is logged.
- A `not-started`, `gap` or `placed` topic follows Step 4 as normal.

Note the redo date in `BOND.md`.
