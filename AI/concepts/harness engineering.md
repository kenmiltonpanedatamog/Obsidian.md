# Harness Engineering

**Harness engineering** is the discipline of building the software scaffolding, execution loops, tool interfaces, memory systems, and guardrails around a raw language model so it operates reliably as an [[ai agent]] ($\text{Agent} = \text{Model} + \text{Harness}$).

- Solves model limitations like context exhaustion (via compaction/handoffs), permission fatigue, and self-evaluation bias.
- Core components include tool definitions (e.g., bash, [[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], `send_message`), [[agent memory and dreaming|memory]], [[sandboxing]], and permission probes.
- Guided by [[AI/concepts/the bitter lesson]]: as models improve, engineers repeatedly strip away scaffolding and prompt complexity.

Related: [[ai agent]], [[AI/concepts/the bitter lesson]], [[context window]], [[agent memory and dreaming]], [[computer use]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com), [Claude](https://claude.com)
