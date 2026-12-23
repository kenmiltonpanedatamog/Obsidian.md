# AI Agent

An **AI agent** is an autonomous system in which a language model dynamically directs its own reasoning, tool usage, and execution loop to accomplish a goal, rather than following a fixed, pre-coded path. Anthropic distinguishes agents (LLM-directed control flow) from deterministic workflows (code-directed steps).

- Operates in an observe-decide-act loop via [[harness engineering]], tools ([[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], [[computer use]]), and [[agent memory and dreaming|memory]].
- Trades predictability, latency, and [[token]] cost for flexibility on open-ended tasks; deterministic scripts still win for routine automation.
- Scales into [[multi-agent system|multi-agent systems]] governed by [[agent topology]] and [[human-in-the-loop (hitl)]] or [[safety classifiers|classifier]] guardrails.

Related: [[AI/concepts/core capabilities of an ai agent|core capabilities of an ai agent]], [[harness engineering]], [[multi-agent system]], [[agent topology]], [[human-in-the-loop (hitl)]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com), [Prompting Guide](https://www.promptingguide.ai)
