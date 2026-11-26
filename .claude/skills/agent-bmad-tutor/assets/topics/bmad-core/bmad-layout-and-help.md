# The layout, and bmad-help

**Tier 4** · introduces: bmad-help, project-context.md · builds on: what-is-bmad, skills

Practical and short. The learner needs to find things, and needs to know that a safety net exists before they are dropped into a real project. Teach `bmad-help` properly — it is the single most useful thing a nervous beginner can hold.

## Hook

You have been told your team uses BMad. You open the project. There is a `{project-root}/_bmad/` folder, a `{project-root}/_bmad-output/` folder, some config, and several dozen skills whose names all start with `bmad-`.

Where do you start? Ask them. Then tell them the answer is a command, and that knowing it is most of what this topic is for.

## Explain

**`bmad-help` is the answer.** It inspects what is installed and what has already been done, and tells you what to do next. It takes real questions:

```
bmad-help
bmad-help I just finished the architecture, what do I do next?
bmad-help what's the difference between Quick Flow and the full method?
```

Say plainly that using it is not a beginner's crutch — it adapts to whichever modules are installed, so it stays useful long after they know the map. A learner who remembers only one command from these lessons should remember this one.

**The layout, and why the split matters:**

- **`{project-root}/_bmad/`** — the framework. Skills, configuration, memory. Installed and updated by the installer, not hand-edited.
- **`{project-root}/_bmad-output/`** — your artifacts. PRDs, architecture, stories, reports. This is the work.

The separation means the framework can be updated without touching your project's thinking, and your artifacts can be committed and reviewed without dragging the tooling along.

**Configuration** lives in `{project-root}/_bmad/config.toml`, written by the installer. It records which modules are installed and where artifacts go. Worth showing so they recognise it, not worth studying.

**`project-context.md`** is the one file worth their attention. It holds the conventions every agent should respect on this project — tech stack, naming, deployment targets, code style. It is a **guide** in exactly the sense they will meet in `guides-and-sensors`, and it is the answer to the question `prompt-and-system-prompt` left open: this is where a durable rule belongs. It can be written by hand or generated with `bmad-generate-project-context`.

**Skills are how all of this is delivered**, which they already know from `skills`. Each BMad workflow is a skill folder; the descriptions are loaded and the bodies arrive on demand. Nothing new — just the same machinery, at project scale.

## Show

Walk the real tree:

```
{project-root}/_bmad/config.toml               modules installed, where output goes
{project-root}/_bmad/_config/skill-manifest.csv every skill, one line each
{project-root}/_bmad-output/                    where artifacts land
```

Open the manifest and scroll it. Dozens of workflows, each one line — and by `skills`, only those lines are loaded until one is needed.

Then run the safety net itself, live:

```
bmad-help
```

Let them see it respond to the actual project state. A learner who has watched it work once will use it later; a learner who has only been told it exists will not.

*If `bmad-help` is unavailable:* show the manifest and have them find the workflow they would run to create a PRD. The point is that the map is discoverable.

## Check

1. **What is the difference between the `{project-root}/_bmad/` and `{project-root}/_bmad-output/` folders, and why does the split matter?** Looking for: framework versus your work, so each can change independently.
2. **You are three days into a project and unsure what comes next. What do you do?** Looking for: `bmad-help`, with a real question. This is the answer worth having automatic.
3. **Where does a rule like "we always use snake_case for database columns" belong?** Looking for: `project-context.md`, not a chat message — the callback to `prompt-and-system-prompt`. If they say "tell the agent each time", that topic did not stick.

## Apply

Have them run `bmad-help` with a question about their actual situation, then find one skill in the manifest they would not have guessed existed. Both take a minute and both pay off later.

## Misconceptions to expect

- **"`bmad-help` is for beginners."** It knows what is installed and what stage the project is at, which is more than anyone holds in their head.
- **"I should read all the skills to learn the system."** That is the opposite of how skills work. Load what you need.
- **"The framework folder is where I put my documents."** That is `{project-root}/_bmad-output/`. Getting this backwards causes real confusion later.
- **"`project-context.md` is a readme."** A readme is for humans. This is loaded into the window and shapes what agents do.
