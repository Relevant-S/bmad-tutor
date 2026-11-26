# MCP

**Tier 2** · introduces: MCP, MCP server · builds on: tools-and-tool-calling, harness

A short topic. The learner needs to recognise the term, know what problem it solves, and understand the cost — not to be able to build a server.

## Hook

An agent should be able to query your database, read your issue tracker, and search your documentation site. Three integrations. Now the next tool comes along, and someone has to build all three again for it. And the next.

Ask them what that pattern is called in ordinary software. It is the missing-standard problem, and it has the usual solution.

## Explain

**MCP — Model Context Protocol — is a standard way to expose tools to an AI agent.** Write the integration once as an **MCP server**, and any tool that speaks MCP can use it. The alternative is a custom integration per tool, per capability, forever.

**An MCP server offers tools, and by `tools-and-tool-calling` the learner already knows what happens next:** the tools appear with names and descriptions, the model emits a tool call, something else executes it, the result lands in the window as text. MCP is the plumbing that gets the tools there; it changes nothing about how they are used. Say this plainly — most of the mystique around MCP dissolves once they see it is a delivery mechanism for something they already understand.

**MCP servers are harness, not model.** They are one of the things a harness can offer, and connecting one is a harness decision.

**The cost is real, and it is the part usually skipped.** Every connected server puts its tool descriptions into the window at startup — before any work begins. A handful of servers with generous tool lists can consume a serious slice of the window and leave the model choosing among dozens of similar-sounding options. More available capability is not automatically better; by `context-rot-and-compaction`, it can be worse. Connect what the work needs.

## Show

Whatever this environment actually has. In Claude Code, MCP servers are configured per project or globally, and their tools appear alongside the built-in ones. Show a configured server if there is one and name the tools it contributes.

This project has search tooling available through MCP, which is a good concrete case: something outside the model, offering a capability the model cannot have on its own, reaching it through a standard interface.

*If nothing is configured:* describe two or three servers someone might connect — a database, an issue tracker, a documentation site — and ask what each would let an agent do that it otherwise could not.

## Check

1. **What problem does MCP solve?** Looking for: one standard interface instead of a custom integration per tool. If they say "it lets AI use tools", push — tools existed before MCP.
2. **Once a server is connected, how does the model use its tools?** Looking for: exactly like any other tool — name, description, call, result in the window. Recognising there is nothing new here is the right answer.
3. **What does connecting five MCP servers cost you?** Looking for: their tool descriptions occupy the window from the start, and more similar options means more chance of a wrong choice. Learners who see no cost have not connected this to tier 0.

## Apply

Have them name one system they use daily that an agent cannot currently reach, and what they would want it to do there. Then ask what could go wrong if that access were read-write rather than read-only. The security instinct is worth planting early.

## Misconceptions to expect

- **"MCP makes the model smarter."** It gives it reach, not intelligence.
- **"MCP is how skills work."** Different mechanisms. Skills are instructions and bundled files; MCP delivers tools. A skill can tell the model to use an MCP tool, but they are not the same layer.
- **"Connect everything available, just in case."** Every server costs window and adds choices. This is the one to correct.
- **"MCP servers are safe because they're a standard."** A standard interface says nothing about what is on the other side of it, or what it does with what it is given.
