# The practices in a BA's day

**Tier 10** · builds on: practice-fresh-context, practice-workflow-vs-research, the-prd-workflow

Practices 1 and 2 in planning work. Nothing new — practice 3 got its own topic because for a BA it is a client conversation rather than a habit. This one is shorter and concrete.

Run it as application. If you find yourself re-explaining what compaction is, the prerequisite was shaky and should have been refreshed first.

## Hook

A Wednesday. The BA is deep in `bmad-prd` and two things happen.

- The context is long — it has been a thorough session — and there is still the validate run to do.
- The workflow asks about data-retention requirements for EU users. They do not know. The client has not said.

Two pressures, two practices. Ask what they would actually do, not what the rule says.

## Explain

**The long session, with validate still to come.** The pull is to compact and carry on.

But validate is a separate workflow, so it starts in a new window regardless — and it does not need the session. It needs the PRD file. The `.memlog.md` carries the reasoning between runs, which is exactly what `the-prd-workflow` said it was for.

The reframe worth giving them: **a long context at the end of a create run is normal.** A thorough facilitated session produces a lot of conversation. That is the work happening, not a problem to manage.

**The unknown requirement.** The pull is to ask the agent to go and research EU data-retention rules mid-workflow.

That is `practice-workflow-vs-research`, and for a BA the consequence is sharper than for a dev: a regulatory finding pulled from a mid-run search lands in the PRD **without a citation, without review, and stated with the same confidence as everything the client actually told you.** The tech lead cannot tell which requirements came from the client and which came from a search. That is a serious problem in a document people architect from.

What to do instead:

- **If you can proceed without it**, mark it as an open question and continue. By `what-good-looks-like`, a marked open question is a legitimate output.
- **If you are genuinely blocked**, stop the workflow. Research deliberately — `bmad-deep-recon` produces a cited report — then return with the update intent. The finding arrives as an artifact someone can check.
- **If it is a client question rather than a research question** — and data retention usually is — it belongs to the client, not to a search. Mark it and ask them.

**That third case is worth pausing on.** A BA's unknowns are more often client unknowns than world unknowns, and research is a tempting way to avoid an awkward email. The client's actual retention policy is not on the internet.

**The pattern:** each shortcut is locally reasonable and moves a cost from now to later while making it invisible. A compacted session loses reasoning nobody notices is gone; an unsourced requirement looks exactly like a sourced one.

## Show

If a PRD with a `.memlog.md` exists in `{project-root}/_bmad-output/`, show that the memlog is what a later update run reads — the state that survives the window closing.

Otherwise walk the hook. The most useful question: ask them to look at a requirements document they have written and say, for each requirement, where it came from. Most people find one they cannot source, and that is the topic landing without you arguing for it.

## Check

1. **You have run a long create session and validate is next. Why is compacting the wrong instinct?** Looking for: validate is a separate workflow in a new window anyway, and it reads the PRD and memlog rather than the session.
2. **The workflow asks something you do not know. What are your three options?** Looking for: mark it open and continue; stop and research deliberately; or recognise it is a client question and ask them. Two of three is `solid`.
3. **Why is a mid-run search particularly bad in a PRD specifically?** Looking for: the finding enters unsourced and unreviewed, indistinguishable from what the client actually said. This is the BA-specific consequence and the best check here.

## Apply

Have them write the two sentences they would actually use: one to themselves when a session is long and validate is pending, one to a client when a requirement turns out to be a question only the client can answer. The second is the one they will need most and dread most.

## Misconceptions to expect

- **"A long context means I did something wrong."** A thorough facilitated session is long. That is the method working.
- **"Looking it up is faster than asking the client."** Faster and wrong, if the answer is the client's policy rather than a fact about the world.
- **"An open question makes the PRD look incomplete."** It makes a decision visible. A guess makes it invisible.
- **"Research is banned."** It has its own workflow and its own place — after the workflow tells you what you need.
- **"These practices are for developers."** Both failures here happen in planning, and both land in a document other people build from.
