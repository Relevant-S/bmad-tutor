# Analysis, and when to skip it

**Tier 9** · introduces: product brief, PRFAQ, deep recon · builds on: ba-role-in-bmad

The BA is the role that actually runs Phase 1 workflows, so this is a doing topic rather than a reading one. The judgment to build is which to run — and when to run none.

## Hook

A client says: *"We need a customer portal."*

Ask what the BA does next. Most people reach for requirements gathering. But there are at least three different situations behind that sentence, and they call for different opening moves:

- The client has thought about this for a year and knows exactly what they want.
- The client has a frustration and has guessed that a portal is the answer.
- The client has been told by someone else that they need a portal.

Only the first is ready for a PRD.

## Explain

**Phase 1 is optional, and the BA decides.** The workflows:

- **`bmad-brainstorming`** — guided ideation when the shape is still forming. For the client who has a frustration but not a solution.
- **`bmad-forge-idea`** — pressure-tests an idea until it hardens, proves out, or dies cheaply. For the client who has been told they need something. Its value is the cheap death: far better to discover in a session than in a sprint.
- **`bmad-deep-recon`** — research a subject a decision depends on, verified and cited. For a real unknown: a regulation, a market, a technical constraint.
- **`bmad-product-brief`** — captures strategic vision when the concept is already clear. Produces `brief.md`, which feeds the PRD.
- **`bmad-prfaq`** — Working Backwards. Write the press release and customer FAQ first, then ask whether it still sounds worth building. Ruthless on features nobody can explain the value of.

**Choosing between them, which is the actual skill:**

| The situation | Reach for |
| --- | --- |
| Frustration, no solution yet | `bmad-brainstorming` |
| A solution proposed with thin reasoning | `bmad-forge-idea` |
| A decision blocked on something nobody knows | `bmad-deep-recon` |
| Clear concept, needs capturing | `bmad-product-brief` |
| Long feature list, unclear value | `bmad-prfaq` |
| Clear concept already captured | Skip to `bmad-prd` |

**Skipping is legitimate and often correct.** Running a brainstorming session for a client who already knows what they want is patronising and wastes goodwill you will need later for the scope conversation. The test is not thoroughness — it is whether there is genuine uncertainty that analysis would resolve.

**What analysis leaves you**, and this is why it pays off later: the *why* behind the requirements, and a record of **what was considered and rejected**. That record is what stops the same idea returning in month two, and it is the thing the tech lead and dev most often wish existed.

**One caution, from `practice-workflow-vs-research`:** research is a mode of its own, and it happens *after* a workflow has told you what you need — not as an unbounded sweep before anything has run. `bmad-deep-recon` is for a specific question with a known consumer, not for reading around the domain.

## Show

Find the five Phase 1 workflows in `{project-root}/_bmad/_config/skill-manifest.csv` and read their descriptions against the table. Note that `bmad-forge-idea` explicitly says an idea may *die* — worth pausing on, because a BA who can kill an idea cheaply is worth a great deal.

If `{project-root}/_bmad-output/` holds a brief or research report, open it and find what was ruled out.

*If unavailable:* the three portal situations, with them naming the opening move for each.

## Check

1. **A client describes a frustration and proposes a solution in the same sentence. What do you run?** Looking for: pressure-test the proposed solution, or brainstorm the problem — with a reason. Reject "start the PRD".
2. **When is skipping Phase 1 entirely the right call?** Looking for: when the concept is genuinely clear and captured, and analysis would resolve no real uncertainty.
3. **What does analysis leave behind that the PRD alone does not?** Looking for: the why, and what was considered and rejected.

## Apply

Have them take a real request they have received — from a client, a manager, anyone — and name which Phase 1 workflow they would run and what they expect it to change. Then ask what they would do if the answer is "nothing, we already know".

## Misconceptions to expect

- **"More analysis is more professional."** Analysis a client does not need costs goodwill you will want for the scope conversation.
- **"Phase 1 is optional so it is rarely worth it."** The opposite failure. A day of forging beats a sprint building the wrong thing.
- **"`bmad-forge-idea` is for weak ideas."** It is for testing whether an idea is what its author thinks it is. Strong ideas survive and come out sharper.
- **"Research means reading widely about the domain."** Targeted questions with a known consumer. `practice-workflow-vs-research` is explicit about this.
