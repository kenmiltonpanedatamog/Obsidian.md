# Context Window

A **context window** is the maximum number of [[token|tokens]] an LLM can hold in working memory and attend to in a single inference pass, covering both inputs (prompts, files, history) and generated outputs. Because LLMs are stateless, full context must be re-sent on each turn.

- Transformer self-attention scales quadratically ($O(n^2)$) with context length, increasing latency and memory cost.
- Overstuffed windows suffer from "lost in the middle" attention dilution and context anxiety on long tasks.
- [[multi-agent system|Multi-agent systems]] split domains across separate context windows to isolate expertise and prevent interference.

Related: [[token]], [[agent topology]], [[harness engineering]], [[multi-agent system]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Snowflake](https://www.snowflake.com)
