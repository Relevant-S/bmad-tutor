# Phase 1 — analysis, from the dev's side

**Tier 6** · introduces: product brief, PRFAQ · builds on: dev-role-in-bmad

The shortest phase topic, because a dev rarely runs any of it. The value is knowing what these documents are when one appears, and reading something real into their *absence*.

## Hook

You join a project. There is a PRD and nothing before it. Is that a problem?

Let them answer. It is genuinely fine sometimes and a warning sign other times, and telling the two apart is this topic.

## Explain

**Phase 1 is optional and explores the problem before anyone commits to a solution.** The workflows:

- **`bmad-brainstorming`** — guided ideation when the shape of the idea is still forming.
- **`bmad-forge-idea`** — pressure-tests an idea until it hardens, proves out, or dies cheaply. The point is the cheap death.
- **`bmad-deep-recon`** — research on a subject a decision depends on, verified and cited.
- **`bmad-product-brief`** — captures strategic vision when the concept is already clear. Produces `brief.md`.
- **`bmad-prfaq`** — Working Backwards: write the press release and customer FAQ first, and see whether the product still sounds worth building.

**What a dev takes from these, when they exist:**

- **Why** this is being built, which the PRD often assumes rather than states.
- **What was already ruled out**, which is the genuinely valuable part. A brief that says "we considered a third-party integration and rejected it on cost" saves you proposing it in sprint two and being told no by someone who sounds tired.
- **How firm the thinking is.** A PRFAQ that survived hostile customer questions is a different foundation than a brief written in an afternoon.

**Reading their absence.** Skipped analysis is legitimate when the concept is genuinely clear — an internal tool, a well-understood addition. It is a warning sign when the PRD's *why* is thin, when requirements read as a feature list with no problem behind them, or when nobody can say what was considered and rejected. In that case the thinking may not have happened rather than having happened elsewhere.

That is not a reason to refuse the work. It is a reason to ask more questions early, because the gaps will surface anyway — later, and in code.

## Show

Find the Phase 1 workflows in `{project-root}/_bmad/_config/skill-manifest.csv` and read their one-line descriptions together. Five workflows, one line each — enough for a dev to recognise an artifact when handed one.

If `{project-root}/_bmad-output/` holds a brief or research report, open it and find one thing that was ruled out. That is the artifact paying for itself, in one line.

*If nothing is available:* have them recall a project where something was proposed in month two and rejected because it had already been considered — and ask where that decision was written down. Usually nowhere.

## Check

1. **You are handed a PRD with no preceding brief. When is that fine, and when is it a warning?** Looking for: fine when the concept is genuinely well understood, a warning when the *why* is thin or nobody can name what was rejected.
2. **What is the most useful thing in a brief, for a dev specifically?** Looking for: what was considered and ruled out. Accept "the why" as partial — push for the rejected alternatives.
3. **What is `bmad-forge-idea` for?** Looking for: pressure-testing so a bad idea dies cheaply, before anyone builds it.

## Apply

Have them write the three questions they would ask a PM if handed a PRD with no analysis behind it. Concrete questions, not "tell me more about the vision" — that is a skill worth practising once in a low-stakes setting.

## Misconceptions to expect

- **"Phase 1 is optional, so it does not matter."** Optional means skippable when the thinking is already done, not that the thinking is unnecessary.
- **"Analysis is the PM's business and none of mine."** Its output is context you will otherwise reconstruct badly.
- **"No brief means the team is sloppy."** Sometimes it means the work is well understood. Read the PRD before judging.
- **"A brief is a requirements document."** It captures why and what was rejected. Requirements are Phase 2.
