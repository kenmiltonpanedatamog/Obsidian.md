# Performance Profiling

**Performance profiling** is dynamic program analysis that measures how software consumes CPU time, memory, function calls, and I/O while executing, revealing concrete bottlenecks for optimization.

- Uses instrumentation or statistical sampling rather than guessing where time is spent.
- Enables AI-driven optimization loops: Boris Cherny used Claude with continuous profiling to rewrite fuzzy file search from Rust back into TypeScript—removing cross-language I/O overhead and beating the original Rust speed by 80–90%.
- Shifts language choice from static dogma to empirical measurement across [[distributed systems]].

Related: [[distributed systems]], [[fuzzy search]], [[static analysis]], [[compiler]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Wikipedia](https://en.wikipedia.org), [Grafana](https://grafana.com)
