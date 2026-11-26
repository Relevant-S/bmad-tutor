# Naming the failure modes

**Tier 5** · builds on: practice-fresh-context, practice-workflow-vs-research, practice-scope-stability

The closing topic. Everything here has been taught; nothing new is introduced. The work is **recognition** — turning three rules the learner can explain into five failures they can spot in themselves, under pressure, in the moment.

Run this as an exercise, not a lecture. If you find yourself explaining rather than asking, you have drifted.

## Hook

Knowing a rule and catching yourself breaking it are different skills. Every failure below was committed by someone who could have recited the rule that prevents it — because each one arrives disguised as being efficient, helpful, or accommodating.

Tell them that plainly, then say what this session is: you show short exchanges, they say what went wrong.

## Explain

Five named failures. Give each a name — a named mistake is one you can point at in a standup without accusing anyone.

**The `/compact` shortcut.** Finishing one workflow, compacting, starting the next in the same window. Disguised as: tidiness. Costs: the next workflow starts from a paraphrase and inherits the last one's debris.

**The researching workflow.** A workflow hits a question, so you send it looking. Disguised as: helpfulness. Costs: unreviewed material in the artifact, a polluted window, a run that will not reproduce.

**The churning PRD.** Small changes accepted mid-sprint, one at a time, each reasonable. Disguised as: responsiveness. Costs: stale artifacts nothing flags, compounding until the plan is no longer the plan.

**The marathon session.** Hours in one window across several jobs, quality sliding the whole time. Disguised as: momentum. Costs: context rot, and it is invisible from inside — the work feels the same.

**The self-reviewing model.** The model that wrote the code reviews the code. Disguised as: thoroughness. Costs: shared assumptions mean shared blind spots, so the review sees exactly what the author saw. (From `models-effort-and-self-bias`; their role workflow makes it a daily habit.)

## Show

**This is the beat that carries the topic.** Show short exchanges and ask what went wrong. Do not label them first.

> **Learner:** `bmad-create-story` is done, story file looks good. Context is at 78%. Running `/compact` then starting `bmad-dev-story`.

> **Learner:** I'm in `bmad-prd` and it's asking about compliance requirements for payments in the EU. Hang on — can you search for what applies?

> **Learner:** Client asked for one extra field on the signup form. It's tiny, already added it to the story. I'll update the PRD at the end of the sprint.

> **Learner:** Four hours in, this session has been great. Let's keep going and knock out the review too — the model already knows all this code.

The fourth carries two failures at once — the marathon session *and* the self-reviewing model — and noticing both is a strong signal. If they catch only one, point at the other and ask which rule it breaks.

Then close the loop on the BMad core topics: ask which failure they think they are personally most likely to commit. The honest answer is usually the `/compact` shortcut or the marathon session, because both feel like diligence.

*If they want more:* have them write a fifth exchange for a colleague to diagnose. Constructing one requires understanding the rule from the other side.

## Check

1. **Name three of the five and what each is disguised as.** Looking for the disguise, not just the rule — the disguise is what makes it recognisable in the moment.
2. **Which two failures does the fourth exchange contain?** Looking for the marathon session and the self-reviewing model.
3. **You catch yourself about to run `/compact` between two workflows on a deadline. What do you actually do, and what do you say to yourself?** Looking for: open a new window, and the reason — the state is in files, so it costs almost nothing. This is the practice under pressure, which is the only place it counts.

## Apply

Have them write down the one failure they are most likely to commit and one concrete signal that would catch them — a moment, a number, a habit. "When I notice the context bar past two-thirds" is a signal; "be more careful" is not.

This is the end of the core curriculum, so close by saying so and pointing at their role workflow. They now have everything the role material assumes.

## Misconceptions to expect

- **"I know the rules, so I won't do these."** Everyone who has done them knew the rules. The disguise is the mechanism.
- **"These are edge cases."** These are the common cases. That is why they are named.
- **"The marathon session is fine if the work is going well."** Going well is how it feels from inside a degrading window.
- **"One PRD change won't hurt."** One will not. The pattern will, and it starts with one.
- **"I'll spot these in code review."** Four of the five happen before any code exists.
