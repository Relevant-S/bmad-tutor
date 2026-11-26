# Phase 2 — planning, from the dev's side

**Tier 6** · introduces: PRD, SPEC, acceptance criteria · builds on: phase-1-analysis

The PRD is the document a dev reads most and interrogates least. This topic teaches reading it as something with gaps rather than as a specification handed down.

## Hook

Two PRDs, same feature.

> **A:** "Users can reset their password via email."
>
> **B:** "A user who cannot sign in can request a reset link by email. The link expires after 30 minutes. Requesting a second link invalidates the first. Requesting a reset for an address that is not registered shows the same confirmation as one that is — we do not disclose whether an account exists."

Ask which one they would rather implement, then ask the sharper question: **what did B's author do that A's did not?** They thought about the failure paths and the security posture. A's author thought about the happy path.

## Explain

**The PRD is the contract.** `bmad-prd` produces it, and it is what every later phase reads. It states what must be true when the work is done — the requirements, the scope, and explicitly what is out of scope.

**What good looks like from the consuming side**, which is the useful frame:

- **Requirements are testable.** Someone can tell whether it was met. "The system is fast" is not testable; "search returns in under 300ms at the 95th percentile" is.
- **Failure paths are named.** Expired, invalid, absent, concurrent, unauthorised. This is where B beat A.
- **Scope edges are explicit, including what is out.** Absent out-of-scope statements are how scope creeps without anyone deciding to expand it.
- **Open questions are marked open** rather than papered over. A PRD honest about an unknown is more useful than one where a gap was quietly filled.

**`bmad-ux`** covers experience where it matters, producing a visual spine and a behavioural one. When it exists, a dev reads it for the states they must build — loading, empty, error — which are exactly the ones a PRD tends to skip.

**`bmad-spec`** distils intent into a tight `SPEC.md` contract, locking the *what* before the *how*. When present, it is often the most precise thing a dev has.

**Acceptance criteria** are the testable statements attached to a requirement or story. They are the closest thing to a definition of done, and a dev should read them as the checklist a reviewer will use — because that is what they are.

**What to do when the PRD does not give you enough**, which is the part they will actually need:

1. **Distinguish an ambiguity from a gap.** Ambiguity means it is stated but unclear — re-read, it is usually there. A gap means nobody decided.
2. **A gap is a product decision.** Not yours to make quietly. Ask, or record it as an open question on the story.
3. **Never fill a gap in code and move on.** That is the silent re-deciding from `dev-role-in-bmad`, and it is invisible until it is expensive.
4. **If gaps are systemic, that is a planning problem**, and `practice-scope-stability` says the cheap moment to fix it is now.

## Show

If `{project-root}/_bmad-output/` holds a real PRD, read it against the four "good looks like" points and find one place it is thin. Every real PRD has one, and finding it is the skill.

Otherwise, put PRD A and PRD B side by side and have them list every question A leaves open — expiry, reuse, unregistered addresses, rate limiting, what the email says. Six or seven questions from one sentence is normal, and the count is the lesson.

Also find `bmad-prd` in `{project-root}/_bmad/_config/skill-manifest.csv` and note it has create, update and validate intents — the same workflow validates a PRD, which is worth knowing exists.

## Check

1. **What makes a requirement testable, and why does it matter to you specifically?** Looking for: someone can determine whether it was met — and the dev is the one who will be told it was not.
2. **What is the difference between an ambiguity and a gap, and does your response differ?** Looking for: ambiguity is stated-but-unclear (re-read, then ask), gap is undecided (surface it, never fill it silently). This distinction is the topic.
3. **A PRD says nothing about what happens when the payment provider times out. What do you do?** Looking for: surface it as an open question. Watch for "implement a sensible retry" — sensible to whom, and who reviewed it?

## Apply

Have them take a real ticket they have implemented and write the acceptance criteria it should have had, including at least two failure paths. Most people find the criteria they write now are better than the ones they were given, which is the point.

## Misconceptions to expect

- **"The PRD is the PM's document, I just implement it."** It is the contract you are being held to. Read it like one.
- **"If it is not in the PRD, it is not required."** True for scope, dangerous for failure paths — an unnamed failure path is usually an oversight, not a decision.
- **"Asking about gaps slows the sprint."** Filling them wrongly slows it more, later, with rework.
- **"A long PRD is a good PRD."** Testable and honest about gaps beats long.
