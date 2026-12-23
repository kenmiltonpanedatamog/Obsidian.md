# Computer Use

**Computer use** is an agentic capability pioneered by Anthropic that lets a multimodal model operate desktop software directly through its graphical user interface (GUI), perceiving screenshots and emitting mouse clicks, keystrokes, and scroll actions.

- Operates in an observe-decide-act loop without needing custom APIs or [[model context protocol (mcp)|MCP]] integrations for legacy apps.
- Always requires a [[harness engineering|harness]] layer to capture screens and execute low-level OS inputs inside a [[sandboxing|sandboxed]] VM.
- Heightens [[prompt injection]] and unintended-action risks, requiring [[human-in-the-loop (hitl)]] or automated classifier safeguards.

Related: [[ai agent]], [[harness engineering]], [[sandboxing]], [[prompt injection]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com), [Claude](https://claude.com)
