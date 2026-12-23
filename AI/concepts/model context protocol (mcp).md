# Model Context Protocol (MCP)

**Model Context Protocol (MCP)** is an open client-server standard introduced by Anthropic (November 2024) on JSON-RPC 2.0 that connects AI applications to external tools, databases, and files—often called a "USB-C port for AI."

- Reduces $N \times M$ custom model-to-tool glue code into an $N + M$ ecosystem of reusable MCP hosts, clients, and servers.
- Exposes three core primitives: **Resources** (read-only context), **Tools** (executable actions), and **Prompts** (reusable workflows).
- Runs inside [[distributed systems]] platform layers alongside [[harness engineering]] for [[ai agent|AI agents]] ([[lex fridman podcast - boris cherny and katelyn lesse]]).

Related: [[ai agent]], [[harness engineering]], [[distributed systems]], [[computer use]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com), [Model Context Protocol](https://modelcontextprotocol.io)
