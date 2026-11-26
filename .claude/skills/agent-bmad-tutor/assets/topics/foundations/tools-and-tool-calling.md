# Tools and tool calling

**Tier 1** · introduces: tool, tool call, tool result · builds on: prompt-and-system-prompt

Where the learner stops thinking of the model as a thing that talks and starts seeing it as a thing that acts. Everything in tier 1 depends on this being concrete rather than hand-wavy.

## Hook

Ask them: when an agent reads a file from your project, what actually happened? Most people picture the model reaching into the filesystem.

It cannot. A model takes text and produces text — that has been true since the first topic. So how does a file get read?

## Explain

**A tool is a capability the harness offers and the model can request.** Read a file, run a command, search the web, query a database. Each comes with a name, a description of what it does, and the shape of the arguments it takes.

**The model does not execute anything.** This is the beat that matters, and it is the answer to the hook. The model emits a **tool call** — structured text saying *"read the file at this path"*. Something outside the model reads that, performs the action, and puts the result back into the window as a **tool result**. Then the model continues, now with the file contents in front of it.

Walk it slowly, because the mental model people arrive with is wrong in a way that matters:

1. The model writes: *use `read_file` with path `config.toml`*.
2. The harness — not the model — actually reads the file.
3. The contents are placed into the window as a tool result.
4. The model continues, now able to see them.

**So a tool result is just more text in the window.** Which means everything from tier 0 applies to it. A tool that returns 5,000 lines has spent 5,000 lines of window, and the model cannot un-see it. This connects directly to the file-reading cost they met in `context-window` — now they know why it lands there.

**Tools are described, and descriptions are chosen.** The model decides which tool to use by reading its description. A vaguely described tool gets used at the wrong moment; a well-described one gets used correctly. Someone wrote those descriptions. That is a design surface, and it belongs to the harness.

**Without tools, a model can only talk.** With them it can inspect, change, verify. Every capability the learner associates with "AI agents" — editing code, running tests, browsing — is tools. There is no other mechanism.

## Show

The real thing, in this session. When you read the topic file for this lesson, that was a tool call: a request naming a path, a result placed into the window.

Better still, run one in front of them:

```
python .claude/skills/agent-bmad-tutor/scripts/curriculum.py list
```

That command is a tool call away from being something an agent does on its own — and its output is now text in the window, exactly like any other tool result.

*If nothing can be run:* point at the file read that produced this very lesson. It happened, it was a tool call, and its result is in the window.

## Check

1. **An agent reads a file from your project. Describe what actually happened, step by step.** Looking for: the model requested it, something else performed it, the contents came back as text in the window. If the model "reads the file" in their account, the topic has not landed — this is the whole point.
2. **Why does a tool that returns a lot of output cost you something?** Looking for: the result is text in the window and competes with everything else. Connecting it back to `context-window` unprompted is a strong signal.
3. **How does the model decide which tool to use?** Looking for: from the names and descriptions it was given. Bonus if they see that a bad description causes a bad choice.

## Apply

Have them look at the output of the `curriculum.py list` command above and identify which parts an agent would actually need in order to decide what to teach next — and how much of the rest is noise it is paying for. That distinction is the beginning of thinking like a harness designer.

## Misconceptions to expect

- **"The model runs the commands."** It requests; something else runs. Correct this every time — several later topics collapse without it.
- **"Tools are plugins the model installs."** Tools are offered to it by whatever is running it. It does not go and get them.
- **"More tools make an agent more capable."** More tools also means more descriptions in the window and more chances to pick wrong. The trade shows up properly in `skills`.
- **"A tool result is different from a message."** In the window it is all just text. That sameness is why tool output can crowd out a conversation.
