# The agentic loop

**Tier 1** · introduces: agentic loop, ReAct, turn · builds on: tools-and-tool-calling

Short, mechanical, and the direct set-up for the keystone topic. Get the learner to see the loop clearly and — more importantly — to notice that something has to decide when it ends.

## Hook

You give an agent one instruction: *"find out why the tests are failing and fix it."* It then reads six files, runs the test suite twice, edits two files, runs the suite again, and reports back. You typed one sentence and it took perhaps thirty actions.

Ask them: who chose those thirty actions? You did not. Nothing in your sentence listed them.

## Explain

**The loop is the answer, and it is simpler than it looks.** The model reasons about what to do, emits a tool call, receives the result in the window, and reasons again with that new information. Repeat.

> reason → act → observe → reason → act → observe → …

This pattern is often called **ReAct** (reason + act), and it is the basic engine of every coding agent the learner has used.

**Each pass adds to the window.** Every action taken and every result received is now text the model can see — and text it must attend to. Thirty actions is thirty results accumulating. This is why long agent runs slope in quality, and it connects the loop directly back to `context-rot-and-compaction`.

**The loop needs a stopping condition, and this is the question that matters.** Something must decide the work is done. Possibilities: the model judges the goal met and stops emitting tool calls; the code running the loop stops it after a fixed number of steps or at the end of a predefined sequence; a human interrupts.

**Ask them which of those is in charge, and make them sit with it.** Do not resolve it. That question — *who decides when to stop* — is precisely the keystone of the next topic, and the learner arriving at it with genuine curiosity is worth more than any explanation you could give here. Say plainly that the answer splits the entire field in two and that they will meet the split next.

## Show

This session, replayed. Look back with them at the actions taken so far in this lesson — files read, commands run — and lay them out as reason/act/observe passes. It is the same loop, and they are inside it.

Then the counter-example, which teaches as much: `curriculum.py` does not loop. It runs once, deterministically, and returns. Not everything in an agentic system is agentic, and noticing which parts are not is the beginning of the next topic.

*If nothing is available to point at:* have them narrate the last coding-agent session they ran, in reason/act/observe passes. Their own transcript works fine.

## Check

1. **Describe the loop in your own words.** Looking for reason → act → observe → repeat, however they phrase it. Watch for an account with no observe step; a learner who omits it has not grasped that results re-enter the window and change what happens next.
2. **Why does a long agent run tend to get worse the longer it goes?** Looking for: every pass adds to the window, and a fuller window slopes. Reaching back to context rot unprompted is a strong signal.
3. **What could bring the loop to an end?** Looking for at least two: the model judging it done, code stopping it, a human interrupting. Do not grade the "right" answer — there is not one yet. Grade whether they see that it is a real question with different possible answers.

## Apply

Have them pick a task they would give an agent and predict the loop: roughly how many passes, and what the observe step would return each time. Then ask what would happen if nothing ever decided to stop. The infinite-loop intuition is a useful thing to own before meeting `loops` in tier 2.

## Misconceptions to expect

- **"The model plans all thirty steps at the start."** It does not. It decides the next action with what it can see, then sees more. Step four is chosen after step three's result arrives.
- **"The loop is the model running continuously."** The model is invoked afresh each pass. The loop is in the harness around it.
- **"More passes means more thorough."** More passes also means a fuller window. Thoroughness and degradation grow together.
- **"Agentic just means it uses tools."** Tool use is necessary, not sufficient. The next topic draws the line properly — resist drawing it early.
