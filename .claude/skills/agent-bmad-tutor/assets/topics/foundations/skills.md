# Skills

**Tier 2** · introduces: skill, SKILL.md, progressive disclosure · builds on: harness, context-window

The most self-demonstrating topic in the curriculum: the thing being explained is the thing doing the explaining. Use that shamelessly.

## Hook

An organisation has two hundred procedures it wants its agent to follow. Loading all two hundred into the window would fill it before a single question was asked — and by `context-rot-and-compaction`, that is not merely wasteful but actively degrading.

Ask them how to give an agent access to two hundred procedures without paying for two hundred procedures. The answer is the topic.

## Explain

**A skill is a folder.** It contains a `SKILL.md` file with instructions, and optionally scripts, reference files and templates. That is genuinely all it is — no framework, no registration ceremony, just a directory the agent can find and read.

**`SKILL.md` opens with metadata:** a `name` and a `description` saying what the skill does and when to use it.

**Progressive disclosure is the mechanism, and it works in three levels:**

1. **Metadata — always loaded.** Only the name and description of every skill sit in the window. A hundred skills costs a hundred short lines. This is what makes the hook's problem tractable.
2. **Instructions — loaded when triggered.** When the description matches what the user wants, the agent reads the full `SKILL.md`. Only then does its body enter the window.
3. **Bundled files — loaded only if needed.** Reference files and scripts sit on disk costing nothing. The agent reads one when the instructions point at it.

**So a skill can bundle far more content than would ever fit in a window,** because the content is not in the window — it is on disk, one hop away, fetched on demand. This is `context-engineering` made into machinery.

**Scripts are the other half.** A skill can bundle code. When an agent runs a script it gets the *output*; the code itself never enters the window. And code is deterministic — it gives the same answer every time, which a model by its nature cannot. Anything that is counting, parsing, validating or transforming is better as a script than as reasoning.

## Show

Three levels, live, in the file structure they are inside right now.

**Level 1** — `{project-root}/_bmad/_config/skill-manifest.csv`. Every skill in this project, one line each: name, description, path. Dozens of skills, and none of their contents are in the window.

**Level 2** — `.claude/skills/agent-bmad-tutor/SKILL.md`. This tutor's instructions. It got read because the description matched.

**Level 3** — the directory listing:

```
.claude/skills/agent-bmad-tutor/
├── SKILL.md                     loaded (level 2)
├── references/tutoring.md       loaded — how to run a lesson
├── assets/curriculum.json       read by the script, not by the model
├── scripts/curriculum.py        run, never read into the window
└── assets/topics/               45 files; exactly ONE of them is loaded
```

Then the closing move: forty-four topic files are sitting on disk right now, costing nothing. The forty-fifth is in the window because they asked for it. They are inside the example.

*If the tree is unavailable:* describe the same three levels against any skill their tool exposes, and have them find its description.

## Check

1. **How can an agent have access to a hundred skills without a hundred skills filling its window?** Looking for progressive disclosure in their own words — descriptions always loaded, bodies on demand. This is the topic.
2. **Why bundle a script rather than have the model do the work in its head?** Looking for two reasons: the code never enters the window, only its output; and code is deterministic where the model is not. One reason is `shaky`, both is `solid`.
3. **What makes an agent choose one skill over another?** Looking for: the description. Bonus if they see that a vague description means the skill fires at the wrong time or never — that is a real failure mode, and noticing it means they understand the mechanism rather than the story.

## Apply

Have them open `{project-root}/_bmad/_config/skill-manifest.csv` and pick two descriptions — one that clearly says when to use the skill and one that is vaguer. Ask which would misfire and why. Reading descriptions critically is the practical skill this topic buys.

## Misconceptions to expect

- **"A skill is a plugin the model installs."** It is a folder of instructions someone wrote. Nothing is installed into the model.
- **"All the skills are loaded and the model picks one."** Only descriptions are loaded. The body arrives after the choice — which is exactly why the description carries so much weight.
- **"Bundling more files makes a skill heavier."** Unread files cost nothing. A skill can carry a great deal of content cheaply — that is the design.
- **"Skills are just prompts with extra steps."** The progressive disclosure and the ability to bundle deterministic code are both real differences from a prompt.
