# AI Agent

An **AI agent** is a system where a language model directs its reasoning, tool use, and execution loop toward a goal instead of a fixed path. Anthropic distinguishes agents (LLM-directed control flow) from workflows (code-directed steps).

- Operates in an observe-decide-act loop using [[harness engineering]], tools ([[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], [[computer use]]), and [[agent memory and dreaming|memory]].
- Trades predictability, latency, and [[token]] cost for flexibility; deterministic scripts still win for routine automation.
- Scales into [[multi-agent system|multi-agent systems]] governed by [[agent topology]] and [[human-in-the-loop (hitl)]] or [[safety classifiers|classifier]] guardrails.

Related: [[AI/concepts/core capabilities of an ai agent|core capabilities of an ai agent]], [[harness engineering]], [[multi-agent system]], [[agent topology]], [[human-in-the-loop (hitl)]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com), [Prompting Guide](https://www.promptingguide.ai)
