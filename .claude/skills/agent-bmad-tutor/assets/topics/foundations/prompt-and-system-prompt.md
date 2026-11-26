# Prompt and system prompt

**Tier 0** · introduces: prompt, system prompt · builds on: llm-basics

Short topic, and the learner may think it is obvious. The value is not the definition — it is killing the idea that some instructions have magical binding force, and planting where durable rules actually belong.

## Hook

You tell the agent, in your first message, to always answer in your language. Three exchanges later it drifts back to English. You did not change anything, and it did not refuse — it just stopped doing it.

Ask what they think happened. Nobody guesses right, and the honest answer is more useful than it sounds: nothing happened. The instruction is still there. It just has a lot more company than it did.

## Explain

**A prompt is what you type in a turn.** Nothing more mysterious than that.

**A system prompt is the instruction set placed before the conversation begins** — written by whoever built the tool, not usually by you. It establishes who the model is acting as, what it can reach, and how it should behave. It is present for every single turn.

**Both are just text in the window.** This is the beat that matters. The system prompt is not a switch the model is physically incapable of contradicting; it carries weight because of its placement and its standing, and because it is there every turn rather than fading into conversational history. Your instruction from forty turns ago is still technically present, but now it competes with everything that arrived after it.

That reframes the hook. The instruction did not expire. It got outnumbered.

**So durable rules do not belong in chat messages.** If something must hold for a whole project, it needs to live somewhere that gets placed into the window reliably — a project instruction file, a skill, a configured system prompt. Name that this problem has a real solution and that `memory-and-persistence` is where they will meet it; do not teach it here.

## Show

Point at the skill running this very lesson: `.claude/skills/agent-bmad-tutor/SKILL.md`.

Open it with them. The frontmatter `description` is what a tool reads to decide this skill is relevant; the body is instructions addressed to the model — not to the learner. Then say the quiet part: those instructions are in the window right now, shaping this conversation. The learner is looking at part of their own system prompt.

*If this file is unavailable:* any installed `SKILL.md` works — in Claude Code they sit under `.claude/skills/<skill-name>/SKILL.md`, and `bmad-help` is a good short one.

## Check

1. **What is the difference between a prompt and a system prompt — and is either one binding in a way the other is not?** Looking for: placement and persistence, not magic. If they say the system prompt "cannot be overridden", that is exactly the misconception to correct.
2. **You need a rule that holds for an entire project — say, a convention every piece of code must follow. Where should it go, and why is a chat message a bad home for it?** Looking for: somewhere reliably loaded; a chat message gets outnumbered as the conversation grows and is gone entirely in a new session.
3. **Why did the instruction in the hook stop being followed?** Looking for: it was still present but competing. Watch for "it forgot" — nothing was forgotten, and that distinction sets up `context-window` next.

## Apply

Have them scan `.claude/skills/agent-bmad-tutor/SKILL.md` and pick out two lines that are instructions to the model and one that is content for a human. Noticing the difference is a real skill — it is what makes a skill file readable later.

## Misconceptions to expect

- **"The system prompt is a setting the model obeys absolutely."** It is text with strong standing, not a hard constraint.
- **"Capitals or 'IMPORTANT' make an instruction stick."** Emphasis helps a little; placement and repetition-by-reload help far more.
- **"It forgot my instruction."** Nothing was forgotten. Resist letting this slide — the next topic depends on the learner being precise about what the model can and cannot see.
