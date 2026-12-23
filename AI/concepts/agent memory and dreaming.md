# Agent Memory and Dreaming

**Agent memory** enables an [[ai agent]] to persist facts, user preferences, and project context across sessions instead of starting blank each time. **Dreaming** (auto-memory consolidation) is a background process—inspired by sleep-time compute—that reviews past transcripts to prune, merge, and reorganize memory files.

- Early dedicated read/write memory tools struggled to distinguish generalizable rules from one-off edits (e.g., assuming a button must *always* be red).
- Simple plain-text files searched via `grep` often outperform complex [[vector database]] or [[retrieval-augmented generation (rag)|RAG]] setups, echoing [[AI/concepts/the bitter lesson]].
- Dreaming prevents "memory rot" by resolving contradictions and keeping memory indexes lean.

Related: [[harness engineering]], [[AI/concepts/the bitter lesson]], [[retrieval-augmented generation (rag)]], [[context window]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com)
