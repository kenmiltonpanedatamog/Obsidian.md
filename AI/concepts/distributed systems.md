# Distributed Systems

A **distributed system** is a collection of independent networked computers (nodes) that coordinate via message passing so they appear to users as a single, unified service.

- Must handle concurrency, lack of a global clock, network latency, consensus, and partial node failures.
- Powers the Claude Platform API across multiple clouds and regions—handling auth, routing, and [[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]] traffic at massive scale.
- Harder to fully automate than product code, though AI-assisted migration to Rust cut CPU by ~70%, memory by ~80%, and latency by ~20%.

Related: [[performance profiling]], [[software invariants]], [[attack surface]], [[AI/concepts/model context protocol (mcp)|model context protocol (mcp)]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Microsoft](https://www.microsoft.com)
