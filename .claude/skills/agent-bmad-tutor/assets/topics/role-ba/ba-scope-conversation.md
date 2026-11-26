# The scope conversation

**Tier 10** · introduces: scope, rework (applied) · builds on: practice-scope-stability, what-good-looks-like

**The other topic this curriculum exists for, and the highest-leverage thing a BA learns here.** Hold a higher bar.

**Run it as role-play, not exposition.** The learner already knows *why* scope stability matters — they proved it in `practice-scope-stability` by tracing a change through the artifact chain. What they cannot yet do is hold the line in a room with a client who is being perfectly reasonable. Reasoning they agree with is worth nothing at the moment they need a sentence. So most of this session is them talking, and you being the client.

## Hook

A client, entirely pleasant, at the end of a good kickoff:

> "Let's map out the whole thing now — all the modules, everything we'll want eventually. Then we can adjust as we go, right? I'd rather have the full picture than keep coming back."

Ask them what they would say. Let them answer before anything else, and hold on to what they said — you will come back to it at the end and they will want to change it.

Note what makes this hard: the client is being *cooperative*. They are offering to do more work up front. Refusing sounds like refusing to plan.

## Explain

**What the client is actually proposing**, translated: define a large scope now, then revise it repeatedly as reality lands. They hear "thorough". By `practice-scope-stability` the learner can already name the consequence — every revision after sprint start invalidates artifacts, and the invalidation compounds until the plan stops being the plan.

**Why "we'll adjust as we go" is the expensive part, not the size.** A large scope agreed once and built is survivable. A scope revised weekly is not, because each revision touches the PRD, the architecture, the stories, the tests — and whatever it fails to reach is now silently wrong.

**The position to hold: a small fixed scope, completed, then the next one.** Not less ambition — the same ambition delivered in increments that each finish.

**Why this is a stronger offer for the client, which is the reframe that makes it sayable:**

- They get working software sooner, and it stays working.
- They keep the right to change direction — at each boundary, deliberately, with the cost visible.
- They stop paying for rework they cannot see on an invoice.
- "Five things, done" is a promise you can keep. "Everything, adjusted as we go" is a promise nobody has ever kept.

**Never argue this from process.** *"BMad says the PRD shouldn't change"* is the weakest available move: it makes your method the client's problem and invites them to overrule it. Argue from what they get. The method is why you know it works; it is not the argument.

**Sentences that work.** Have them adapt these into their own words — a borrowed sentence delivered stiffly is worse than a clumsy one that sounds like them:

> "I'd rather commit to a smaller piece and actually finish it. If we define everything now, most of it gets rewritten before we build it, and you pay for that twice."

> "Let's fix the first release properly and keep a list for the rest. Nothing gets lost — it just doesn't get built until we're ready to commit to it."

> "We can absolutely change direction. The cheapest moment is between releases rather than mid-sprint, and I'd like to set it up so those moments come round often."

**The parking lot matters.** A client who fears being told "no" needs to see their idea recorded, not rejected. "That goes on the list for the next round" does most of the work of this conversation.

**And the mid-sprint version**, which is the harder one: *"just one small field"*. The BA's move is not to refuse and not to absorb — it is to **route** it. It goes through the tech lead and `bmad-correct-course`, not into the PRD quietly on a Thursday. Ten seconds: *"That's a scope change — let me price it properly rather than slipping it in."*

## Show

Role-play, properly. **You are the client.** Do not narrate what a client might say; say it. Take the pleasant, reasonable position throughout, because a hostile client is easy and a reasonable one is not.

Run three rounds:

1. **The kickoff**, from the hook. Push gently twice — *"but we know we want all of it eventually"*, then *"other suppliers have given us a full plan"*.
2. **The mid-sprint field.** Small, obvious, the client cannot see why it is a problem.
3. **The one that should be accepted.** A genuine regulatory change. Check they do not reflexively refuse — the answer is `bmad-correct-course`, done deliberately. A BA who blocks everything has learned the wrong lesson.

After each round, ask what they would change. Then return to their answer from the hook and ask whether they still want it.

*If role-play is impossible:* have them write all three responses out. Written is much weaker than spoken, so say so and suggest they rehearse aloud.

## Check

1. **A client wants the whole project defined now, adjusting as you go. Make the case for a small fixed scope — to them, not to me.** Looking for: an argument from what the client gets, not from process. Any mention of BMad or "our method" in the answer means it has not landed.
2. **What is the actual cost of "we'll adjust as we go", in terms they would accept?** Looking for: rework they pay for twice, and a plan that stops being trustworthy. Not "it violates practice 3".
3. **A genuine regulatory change arrives mid-sprint. What do you do?** Looking for: route it through the tech lead and `bmad-correct-course`, deliberately. If they refuse it outright, correct that now — scope stability is not obstruction.

## Apply

Have them write their own three sentences — the kickoff, the small mid-sprint change, and the genuine change — in their own voice, for a real client they actually deal with. Then have them say all three out loud.

The sentences are the deliverable. The reasoning is useless if it cannot survive the meeting, and it survives the meeting only if it has been said before.

## Misconceptions to expect

- **"This means saying no to clients."** It means offering something better and keeping a list. Nothing is refused; things are sequenced.
- **"Clients won't accept a small scope."** Clients accept delivery. They have been disappointed by full plans before.
- **"I should explain the method so they understand."** The method is why you know. It is not the argument, and it makes your process their problem.
- **"Scope stability means never changing anything."** `bmad-correct-course` exists. Routine use means the scope was wrong; zero use means nobody is being honest.
- **"This is the account manager's conversation, not mine."** The BA is in the room when scope is discussed, and is usually the one who knows what it costs.
