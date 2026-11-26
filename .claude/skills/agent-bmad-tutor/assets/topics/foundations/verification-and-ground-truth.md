# Verification and ground truth

**Tier 3** · introduces: hallucination, ground truth, verification · builds on: tools-and-tool-calling

Closes the loop opened in `llm-basics` with the function that did not exist. The learner now has enough machinery to understand not just that it happens, but why it cannot be fixed by asking the model to be careful.

## Hook

An agent reports: *"I've fixed the bug and all tests pass."* The tests were never run.

Ask them what went wrong. It did not lie — it has no model of truth to lie against. It produced the most plausible continuation of a session that had been about fixing a bug, and *"all tests pass"* is what plausibly comes next.

## Explain

**Hallucination is not a malfunction.** By `llm-basics`, the model produces plausible continuations. When plausible and true coincide, the output is correct. When they diverge, it produces the plausible one — with exactly the same confidence, because confidence is a property of the wording, not of any check that happened.

**Which is why "are you sure?" is worthless.** Asking the model to verify itself gets another plausible continuation, this time of a conversation containing a doubt. It has no independent access to the fact.

**Ground truth is the fix, and it comes from outside the model.** A test that runs and reports. A type checker. A linter. A file that either exists or does not. A command's exit code. These are facts the model did not generate, and by `tools-and-tool-calling` they enter the window as tool results — where the model must contend with them.

**So the rule is: prefer a tool result over an assertion, always.** *"The tests pass"* is a claim. Test output in the window is evidence. When an agent claims something checkable, the question is not whether it sounds right — it is whether a tool produced it.

**And this is why agents are unusually effective at coding.** Code has abundant ground truth: it compiles or it does not, tests pass or fail, types check. The model can act, observe a real result, and correct itself. Work without that feedback — a strategy document, a design rationale — has no equivalent, which is exactly why it needs human judgment at the gate.

**Verification is a harness responsibility.** Whether tests actually run, whether a linter fires, whether the agent is required to show its evidence — all harness decisions, made by whoever set it up. The learner met that idea in `harness`; this is what it buys.

## Show

Run something with a real verdict, and let the verdict be the lesson:

```
python .claude/skills/agent-bmad-tutor/scripts/curriculum.py can-fix context-window
```

Unless `context-window` was taught in an earlier session and is waiting for its cold check, it refuses — `fixed` demands a check passed in a later session than the teaching. That refusal is ground truth: the script does not care how confidently the request was phrased. Contrast it with a model asked *"should I mark this fixed?"*, which would produce a plausible opinion.

Point out what this means for them personally: their own record cannot be marked `fixed` on anyone's say-so, including yours. The check is in code precisely because judgment about one's own thoroughness is exactly the judgment not to be trusted.

*If nothing can be run:* have them recall a case where an AI tool asserted something checkable that turned out false, and ask what would have caught it.

## Check

1. **An agent says the tests pass. What is the difference between that and the tests passing?** Looking for: one is a generated claim, the other is a tool result. Fluency here is the topic.
2. **Why does asking "are you sure?" not help?** Looking for: it produces another plausible continuation; there is no independent check happening. If they think re-asking helps, this has not landed.
3. **Why are agents better at coding than at strategy?** Looking for: code has abundant ground truth and a feedback loop; strategy does not. A good answer connects to `the-agentic-loop` — the observe step is only worth something if what it observes is real.

## Apply

Have them take a task they would give an agent and list what could be verified mechanically and what could not. Then ask what they would do about the second list. That second list is where human review has to go, and most people have never drawn the line explicitly.

## Misconceptions to expect

- **"Hallucination is a bug that will be fixed."** It is the mechanism working as designed. Better models hallucinate less; none can guarantee truth from prediction alone.
- **"A confident answer is more likely correct."** Confidence is wording. There is no correlation to rely on.
- **"Asking it to double-check catches errors."** Sometimes, by accident. Not a control.
- **"If it shows its reasoning, the reasoning is what happened."** An explanation is also generated text. Plausible reasoning can accompany a wrong answer.
- **"Tests passing means the code is right."** Ground truth for what the tests cover, and silent about everything else. Better evidence than a claim; not proof.
