# What a model actually is

**Tier 0** · introduces: LLM, token, model family, knowledge cutoff, non-determinism

The first topic. The learner may have used a chatbot but never asked what is underneath. Everything in this curriculum is a consequence of the mechanism taught here, so do not rush it — but do not turn it into a machine-learning lecture either. They need the mechanism, not the mathematics.

## Hook

Two things that make no sense until you know how a model works:

- You ask the exact same question twice and get two different answers.
- It tells you, with total confidence, to call a function that does not exist.

Ask the learner what they make of that. Most people assume a bug, or that the model "looked something up and got it wrong." Both explanations are wrong, and the real one explains both at once.

## Explain

**It predicts the next token. That is the whole mechanism.** An **LLM** is a system that, given some text, produces the most plausible continuation — one chunk at a time, each chunk appended and fed back in. Everything else in this curriculum is a consequence of that one fact.

**A token is a chunk of text, not a word.** Common words are one token; longer or unusual ones split into several. Code, punctuation and whitespace all become tokens too. This matters because tokens are the unit of everything — what things cost, how much fits, how long a response takes.

**It is non-deterministic.** The model does not pick the single best next token; it samples from a range of plausible ones. Same input, different output. This is why "it worked when I tried it yesterday" is not evidence that something is fixed, and why a process that depends on the model behaving identically every time is built on sand.

**It has a knowledge cutoff.** Training stopped on some date. Anything after that — a library version, an API change, your company's codebase — it simply does not have. Worse: it does not experience the gap as a gap. Asked about a function released last month, it produces the most plausible-looking function, because that is the only thing it can do. That is the second half of the hook.

**Families and tiers.** A **model family** is a lineage from one lab — Claude, GPT, Gemini. Within a family there are tiers of capability and cost. Two tiers of the same family share training and therefore share blind spots; two different families do not. Flag this now without explaining it fully: it becomes load-bearing later, when the learner meets the rule about who is allowed to review whose work.

## Show

Make "token" concrete rather than abstract. The tutor ships a small token estimator (about four characters per token — an estimate, not the exact count):

```
python .claude/skills/agent-bmad-tutor/scripts/count_tokens.py .claude/skills/agent-bmad-tutor/SKILL.md
```

It returns a number. That file is a few pages of text, and now it has a size in the model's own unit. Contrast it with something larger — `.claude/skills/agent-bmad-tutor/assets/curriculum.json` works well.

*If the script is unavailable:* have them estimate instead — roughly four characters per token in English — and count a paragraph by hand. The point is that text has a measurable size in tokens, not the exact figure.

## Check

Their own words, not the phrasing you used.

1. **Why might the same question produce two different answers?** Looking for: it samples from plausible continuations rather than picking one fixed answer. If they say "it's random", push — is it random, or is it choosing among things that all look reasonable?
2. **It tells you to call a function that does not exist in the library. What happened?** Looking for: it predicted a plausible continuation. Either the function postdates its knowledge cutoff, or it never existed and merely looks like it should. Watch for "it lied" or "it searched and got a bad result" — neither is right, and the second reveals a real misconception worth correcting now.
3. **What is the difference between a model family and a tier within one?** Looking for: family is the lineage, tier is capability within it. Bonus if they reach for the consequence: two tiers of one family think alike.

## Apply

Run the token counter on two files of very different sizes and compare the numbers to their intuition about "long" and "short". Most people are surprised by how expensive a data file is compared to prose that looks longer on screen.

## Misconceptions to expect

- **"It looks things up."** It does not, unless something explicitly gave it that ability. Bare, it only continues text. Do not go deep here — `tools-and-tool-calling` owns it — but correct the assumption now or it distorts everything.
- **"It knows when it doesn't know."** It does not. Confidence in the wording is unrelated to correctness. This is the seed of `verification-and-ground-truth`.
- **"Different answers means it's broken."** Non-determinism is how it works, not a defect.
- **"A bigger model is a better model for everything."** Bigger tiers cost more and are slower. `models-effort-and-self-bias` handles the trade properly; here just avoid letting "bigger is better" harden.
