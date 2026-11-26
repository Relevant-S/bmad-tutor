# The handoff, and what comes after

**Tier 10** · introduces: correct-course (applied) · builds on: ba-boundary, ba-scope-conversation

The last topic in the BA curriculum. The boundary said where the work ends; this is how to end it well, and what the BA's continuing role actually is once it has.

## Hook

A BA finishes the PRD, sends it to the tech lead, and moves to the next project.

Three weeks later a message arrives: *"The client's changed their mind about the approval flow — can you update the PRD?"*

Ask what they should do. Nearly every instinct here is wrong in some way. Updating it quietly is wrong. Ignoring it is wrong. Saying "not my problem, I've handed over" is wrong. There is a correct move and it takes about a minute.

## Explain

**Handing over well.** The handoff is not sending a file. Three things make it clean:

- **Validate first.** Run `bmad-prd`'s validate intent and fix what it finds. Handing over a document you have not graded is handing over your own unfinished work.
- **Say what is open.** Walk the tech lead through the open questions and what depends on each. They are not defects — they are decisions someone must make, and the tech lead needs to know which ones block architecture.
- **Point at the memlog.** The rejected alternatives are there. It saves the tech lead re-proposing something already considered, and it saves you re-explaining.

**What continues after the handoff**, which is where most BAs are unclear:

- **You answer questions about intent.** What a requirement meant, what the client actually cares about. Being available is not owning — `ba-boundary` was explicit about that.
- **You do not own the decisions being made from it.** Architecture belongs to the tech lead.
- **You are the reference for the client's meaning**, which nobody else can be.

**Now the hook.** A change request arrives after handover. The move:

**Do not edit the PRD quietly.** By `practice-scope-stability`, sprint development is running and the PRD is being built from. A silent edit means the artifacts diverge and nobody knows which version anyone is working from — and by `memory-and-persistence`, those artifacts *are* the project's memory, so a quiet edit corrupts it invisibly.

**Route it.** The change goes to the tech lead and through `bmad-correct-course`, which assesses the impact, updates what must be updated, and re-sequences. That is a scope change with a cost, and the cost is the point: someone should see it before it is absorbed.

**Then do your part of it.** Once the change is agreed and routed, the PRD does get updated — through `bmad-prd`'s update intent, which reads the memlog and surfaces conflicts with earlier decisions. That is exactly the case that intent exists for. The difference is that it happens as part of a decision, not instead of one.

**And say what it costs.** This is where `ba-scope-conversation` pays off after the fact: the BA is usually the only person in the conversation who can say what a mid-sprint change actually costs. Saying it is not obstruction — it is the information the client needs to decide properly. They may still want it, and that is fine, because now they are choosing with the price visible.

**The thread:** the correct move always keeps the artifacts true and the decision visible. Quiet edits break both.

## Show

Find `bmad-correct-course` in `{project-root}/_bmad/_config/skill-manifest.csv` and read the description — *manage significant changes during sprint execution*. Note **significant**, and that it is a whole workflow rather than a note saying "update the PRD".

Then find `bmad-prd` again and point at the update intent. Two workflows for one change: one decides, one records. Understanding which does which is this topic.

*If unavailable:* the hook, with them naming the sequence of moves.

## Check

1. **What are the three things that make a handoff clean?** Looking for: validate first, walk the open questions, point at the memlog.
2. **A change request arrives three weeks after handover. What do you do first, and what do you not do?** Looking for: route it to the tech lead and `bmad-correct-course`; do not quietly edit the PRD. Both halves.
3. **Once the change is agreed, who updates the PRD and how?** Looking for: the BA, using the update intent — it reads the memlog and surfaces conflicts. The BA is still the PRD's author; what changed is that a decision was made first.

## Apply

Have them write the reply they would send to that three-weeks-later message: acknowledging the change, routing it, and naming that it has a cost — in three sentences, to a real person they actually work with.

Then close the curriculum. Run `python .claude/skills/agent-bmad-tutor/scripts/curriculum.py status` with them and name what they now hold: the ownership, the boundary and why it sits there, the analysis choices, the PRD workflow and its three intents, how to answer a facilitated workflow, the quality bar their consumers apply, the scope conversation, and the practices in planning work.

## Misconceptions to expect

- **"Handing over means I am finished with the project."** You are finished owning it. You keep answering.
- **"Updating the PRD when asked is being helpful."** It is helpful after the change is agreed and routed. Before that, it hides a decision.
- **"Routing it makes me look obstructive."** It makes the cost visible so the client can choose. That is the service.
- **"If the tech lead asks me to update it, that is the routing."** Not unless the impact was assessed. Ask whether correct-course has run.
- **"Open questions are the tech lead's problem now."** They are decisions someone must make. Naming who and what depends on each is part of the handoff.
