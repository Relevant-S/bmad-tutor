# Facilitated discovery

**Tier 10** · introduces: facilitation, elicitation · builds on: the-prd-workflow

Short, and it changes how the BA experiences every planning workflow from here on. The insight: the workflow is not trying to write the PRD for them, and treating it as though it were produces a bad PRD efficiently.

## Hook

Two BAs run `bmad-prd` on the same project.

The first answers each question as briefly as possible to get through it. Twenty minutes, a complete-looking document.

The second treats the questions as prompts to think, pushes back on one, says "I don't know" to another and marks it open. Ninety minutes, a document the tech lead can build from.

Ask what the first one actually produced. A transcript of their first draft, formatted like a PRD.

## Explain

**Facilitation means the workflow holds the process and you hold the knowledge.** It asks, structures, pushes back and checks for gaps. It does not know your client, your domain or your constraints — and it cannot. **Elicitation** is what it is doing: drawing out what you know, including things you had not articulated.

**This is the deliberate design.** BMad's workflows are built to bring out your thinking rather than to think for you, because a workflow that simply generated a PRD would produce the average of everything it has read. Average is exactly what a real project cannot use.

**So the quality of the output is bounded by the quality of your answers.** The workflow can structure a thin answer beautifully. It cannot know the answer was thin.

**How to answer well:**

- **Answer the question that was asked.** If it asks who the users are and you describe the feature, it will structure the wrong thing.
- **Say "I don't know" when you don't**, and let it be recorded as an open question. This is the single highest-value move available to a BA, and the hardest — a marked open question is a decision someone will make deliberately, where a plausible guess is a decision nobody knows was made.
- **Push back when a question does not fit.** You know the domain. If a question assumes something untrue, say so rather than answering it as asked.
- **Volunteer the constraint it did not ask about.** The regulation, the legacy system, the client's immovable deadline. It cannot ask about what it does not know exists.
- **Do not compress for speed.** A short answer is not an efficient answer if it produces a document that generates eleven questions later.

**On being pushed back at.** The workflow will challenge — asking for a metric on something vague, or what happens in a failure case. That is the value, not friction to route around. A BA who finds the pushback annoying is usually being asked something they cannot yet answer, and that is worth knowing before the tech lead finds it.

## Show

If `{project-root}/_bmad-output/` holds a PRD with a `.memlog.md`, open the memlog and find a place where a direction changed mid-run. That is elicitation working — something surfaced that was not in the BA's head at the start.

Better, if the environment allows: start `bmad-prd` on a throwaway topic, answer two questions, and stop. Two questions is enough to feel the difference between being interrogated and being facilitated.

*If unavailable:* the two BAs from the hook, with them naming three questions the first one probably under-answered.

## Check

1. **Why does the workflow ask so much instead of just drafting the PRD?** Looking for: it holds process, you hold domain knowledge — a generated PRD would be generic and unusable.
2. **You genuinely do not know the answer to a question. What is the right move, and why is it not a failure?** Looking for: say so and let it be recorded open — a marked unknown gets decided deliberately, a guess gets decided by accident.
3. **The workflow pushes back on a requirement you thought was fine. What does that usually mean?** Looking for: something is vague or untestable and you have just found it early, which is the cheapest time.

## Apply

Have them take a requirement they have written and answer three facilitation-style questions about it out loud: who needs this, how would you know it worked, and what happens when it fails. Most requirements do not survive the third question intact, and that is the demonstration.

## Misconceptions to expect

- **"A faster run is a more efficient one."** Speed measured in the wrong place. The cost lands downstream.
- **"The AI should write the PRD; that is the point of the tool."** Then it writes the average PRD. The tool exists to structure your thinking.
- **"Saying I don't know looks unprepared."** It is the most professional answer available when it is true.
- **"Pushback means I am doing it wrong."** It means a gap was found. That is the job working.
- **"I should answer in the workflow's vocabulary."** Answer in your own. Structuring is its job.
