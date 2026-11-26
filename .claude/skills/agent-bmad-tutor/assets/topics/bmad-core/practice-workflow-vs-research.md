# Practice 2 — workflow mode and research mode

**Tier 5** · introduces: workflow mode, research mode · builds on: agent-vs-workflow, the-workflow-map

The practice that stops a workflow quietly turning into a conversation. The learner has the distinction already from `agent-vs-workflow`; this topic gives it operational teeth and adds an ordering rule that is not obvious at all.

**Mechanism first.** A learner who only holds "don't research inside a workflow" will break it the moment a workflow asks something they cannot answer — which is exactly when it feels most reasonable.

## Hook

You are running `bmad-prd`. It asks about your competitors' pricing. You do not know, so you ask the agent to go and look it up. It does, helpfully, and the answer goes into the PRD.

Ask what is wrong with that. Nearly everyone says nothing — it was efficient and the information was needed. Something is wrong, and it is not the research.

## Explain

**Two modes, and BMad keeps them apart on purpose.**

- **Workflow mode.** Strictly linear. The workflow does exactly what it is defined to do, in the order it defines, and nothing more. This is `agent-vs-workflow` applied: the sequence is the value, and a workflow that improvises is failing to be a workflow.
- **Research mode.** Genuinely open-ended. You use BMad's research agents and workflows — `bmad-deep-recon`, `bmad-domain-research`, `bmad-market-research` — to go and find things out. Model-directed, exploratory, unbounded.

**What went wrong in the hook, precisely.** The research was fine; doing it *inside* the workflow was not.

- The workflow's window now carries search results, pages, and dead ends it did not need. That is the `context-rot-and-compaction` slope, bought for nothing.
- The finding entered the PRD without ever being examined on its own. Mid-workflow research is optimised for unblocking the next question, not for being right — and nobody reviewed it, because it never existed as an artifact.
- The run stopped being reproducible. The same workflow on the same inputs now depends on what a search returned that afternoon.

**And the ordering rule, which is the part nobody guesses:** research happens **after** a workflow has been executed, never before.

The reasoning matters here. Research before any workflow has run is unbounded — you do not yet know what you need, so you gather what seems interesting and arrive at planning with a pile of material shaped by nothing in particular. Run the workflow first and it tells you exactly where the gaps are. Then research is a targeted question with a known consumer, and its output is an artifact the next run can read.

So the hook's correct sequence: let `bmad-prd` surface that competitor pricing is an open question. Finish the run with it marked open. Research it deliberately. Return with `bmad-prd`'s update intent. Longer on paper; far less rework.

**The general shape:** a workflow that hits something it cannot answer should record it as an open question and keep going. Open questions are a legitimate output. A PRD honest about what is unknown is more useful than one where a gap was quietly filled by a mid-run search.

## Show

This tutor, obeying its own rule. Open `.claude/skills/agent-bmad-tutor/references/tutoring.md` and find the **Stay in the lesson** section: the workflow is forbidden from searching the web or wandering into an adjacent concept, and told to defer tangents to the topic that owns them.

Then say the quiet part: this lesson has been in workflow mode the entire time. If they asked something off-topic earlier, they were given a sentence and a deferral — not a research expedition. They have been inside the practice for twenty minutes.

For the research side, find the research workflows in `{project-root}/_bmad/_config/skill-manifest.csv` — separate skills, separately invoked, exactly as the separation implies.

*If those files are unavailable:* walk the hook's corrected sequence and have them name what artifact each step leaves behind.

## Check

1. **The research in the hook was useful and accurate. Name two things that still went wrong.** Looking for any two of: window polluted with material the workflow did not need, finding entered the artifact unreviewed, run no longer reproducible. One is `shaky`; two is `solid`.
2. **Why research after a workflow rather than before?** Looking for: the workflow tells you what you actually need, so the research is targeted and has a consumer. If they say "you need information before you can plan", the ordering argument has not landed — go again.
3. **A workflow asks something you cannot answer. What do you do?** Looking for: record it as an open question and continue. Not "go find out", and not "guess".

## Apply

Have them take a real planning conversation they have had with an AI and split it: what was workflow-shaped, what was research, and where the two got tangled. Then ask what the research would have looked like as its own artifact. Most people discover their research was never written down anywhere.

## Misconceptions to expect

- **"No research at all in BMad."** Research is first-class and has its own workflows. The rules are about *where* and *when*.
- **"Answer the workflow's questions however you can."** An honest "open question" is a better answer than a hurried one, and the artifact records it.
- **"This is about token cost."** Cost is real but secondary. The problem is unreviewed material entering an artifact.
- **"Research first, so planning is well-informed."** The inversion this topic exists to correct. Unbounded research before a workflow produces volume, not answers.
- **"A quick lookup doesn't count."** The quick lookup is exactly the hook. Size is not the variable.
