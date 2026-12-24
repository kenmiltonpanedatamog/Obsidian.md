# Performance Profiling

**Performance profiling** is dynamic program analysis that measures how software consumes CPU time, memory, function calls, and I/O while executing, revealing concrete bottlenecks for optimization.

- Uses instrumentation or statistical sampling instead of guessing hotspots.
- Enables AI-driven optimization loops: Boris Cherny used Claude with continuous profiling to rewrite [[fuzzy search]] from Rust to TypeScript, cutting cross-language I/O and beating Rust by 80–90%.
- Lampson notes intuition rarely finds the 20% of code consuming 80% of time; tools enabled a 10x Interlisp-D speedup ([[hints for computer system design - butler w. lampson (1983)]]).

Related: [[distributed systems]], [[fuzzy search]], [[static analysis]], [[compiler]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Profiling_(computer_programming)), [Grafana](https://grafana.com), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
