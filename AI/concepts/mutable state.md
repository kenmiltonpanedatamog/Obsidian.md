# Mutable State

**Mutable state** is stored information that can be changed after creation, often hidden inside objects or global variables, so a system's behavior depends on its history as well as its current inputs.

- Moseley and Marks identify it as the largest cause of software complexity: each added bit doubles possible states and breaks local testing and reasoning.
- Stateful procedures contaminate callers, while concurrency adds interleavings that make repeated tests non-reproducible.
- They propose avoiding state except essential inputs, separating any necessary cached state, and applying [[referential transparency]].

Related: [[referential transparency]], [[functional programming]], [[object-oriented programming (oop)]], [[functional relational programming (frp)]], [[out of the tar pit - ben moseley and peter marks (2006)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/State_(computer_science)), [Moseley & Marks 2006](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
