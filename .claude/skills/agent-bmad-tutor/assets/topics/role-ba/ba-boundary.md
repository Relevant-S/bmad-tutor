# The boundary — PRD written means done

**Tier 9** · introduces: handoff, tech lead · builds on: ba-role-in-bmad

**One of the two topics this curriculum exists for.** Hold a higher bar here.

**Teach it as a team convention, and say so out loud.** BMad's Phase 2 also contains `bmad-ux` and `bmad-spec`, and nothing in the BMad docs says a BA stops at the PRD. This is how *this team* divides the work. A learner who reads ahead will discover that, and if you presented it as a BMad rule you have lost their trust on everything else. A boundary held as "the tool says so" also collapses the first time a client pushes; one held with its reasoning survives.

## Hook

A BA finishes the PRD. Good document, signed off. Rather than stopping, they keep going — they know the domain best, and there is obviously more to decide. They sketch the screens. They suggest the data model, since the reporting requirements imply it.

Three weeks later the tech lead is building around decisions the BA made in passing, in a document nobody treated as architecture, that was never reviewed as architecture.

Ask what went wrong. Nothing the BA did was lazy or ill-intentioned — the opposite. That is what makes this failure hard to see coming.

## Explain

**The boundary: the BA's work is complete once the PRD is written.**

- **Remaining planning phases → the tech lead.** Architecture, the rest of solutioning, epics and stories.
- **Sprint development → the project dev.**

**Why the line sits exactly there**, which is the part they must be able to reproduce:

- **The PRD is the last artifact whose content is purely domain knowledge.** What the client needs, what the constraints are, what is in and out of scope. Everything after it is a technical decision that needs technical ownership and technical review.
- **Decisions made outside their phase do not get reviewed as what they are.** The data model in the hook was never reviewed as a data model. It arrived inside a requirements document and was absorbed as background. That is the mechanism, and it is worth saying slowly.
- **A clean handoff makes ownership legible.** When the tech lead owns architecture, someone is accountable for it. When it drifted in from the PRD, nobody is.
- **It protects the BA too.** Being responsible for decisions you were never resourced or reviewed to make is a bad position, and it is usually invisible until something breaks.

**What the boundary does not mean**, and get this in before they over-correct — over-correcting is as common as overstepping:

- Not that the BA disappears. They answer questions, clarify intent, and are the reference for what the requirement meant.
- Not that they must not have opinions. An opinion offered to the tech lead is useful; a decision embedded in the PRD is not.
- Not that a thin PRD is acceptable. Stopping early is a different failure and the topic `what-good-looks-like` exists to prevent it. **Under-delivering pushes discovery work downstream, which is exactly as expensive as overstepping.**

**The honest framing for a learner who reads the docs:** BMad's Phase 2 is broader than the PRD. This team assigns the rest of it to the tech lead. Other teams draw the line elsewhere, and that is legitimate. What matters is that the line is drawn somewhere explicit, so the work between the PRD and the architecture has an owner rather than being done by whoever feels most responsible.

## Show

The workflow map with the boundary drawn on it: the PRD is the BA's last artifact; architecture and everything after belongs to the tech lead and dev.

Then the docs, honestly. Find `bmad-ux` and `bmad-spec` in `{project-root}/_bmad/_config/skill-manifest.csv` — both Phase 2. Say plainly: *these are Phase 2 and this team does not assign them to the BA.* Showing the learner the seam yourself is what makes the convention credible; letting them find it later is what makes it look like something you concealed.

*If unavailable:* the hook, with them naming which of the BA's three extra contributions was genuinely out of bounds and why. The screens are arguable; the data model is not.

## Check

1. **Where does the BA's work end, and is that a BMad rule or a team convention?** Looking for both halves: PRD written, and *convention*. If they call it a BMad rule, correct it now — that is the failure this topic is built to prevent.
2. **The BA in the hook knew the domain best. So why was suggesting the data model a problem?** Looking for: it was never reviewed as a data model, and nobody owned it. Knowing the domain is not the issue; the artifact it landed in is.
3. **A tech lead asks what a requirement meant. Does the boundary say you decline?** Looking for: no — clarifying intent is exactly the BA's continuing role. The boundary is about owning decisions, not about refusing to talk.

## Apply

Role-play it. You are the tech lead: *"You know this domain better than me — how do you think we should model the pricing tiers?"* Have them answer in a way that helps without taking ownership. The useful shape is offering the domain constraint and leaving the modelling decision where it belongs, and most people need one attempt before they find it.

## Misconceptions to expect

- **"This is a BMad rule."** It is not. The most important correction in this topic.
- **"The boundary means I stop caring after the PRD."** You stop *owning*. You keep answering.
- **"Stopping early is safer than overstepping."** Both are failures. A thin PRD pushes discovery downstream, where it is more expensive.
- **"If I know the answer I should put it in the PRD."** If it is a domain fact, yes. If it is a technical decision, it needs a technical owner and a technical review.
- **"The tech lead will not know the domain well enough."** Which is why you stay available. Availability is not ownership.
