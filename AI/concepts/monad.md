# Monad

In functional programming (inspired by category theory), a **monad** is a design pattern that wraps values in a computational context (e.g., `Maybe`, `List`, `Promise`, or `IO`) and chains operations sequentially (`return`/`unit` and `bind`/`flatMap`) while safely isolating side effects.

- Preserves pure functions while handling errors, state, asynchronous work, and I/O cleanly.
- Native to languages like Haskell (shares roots with [[universal computation|lambda calculus]]) and [[lean (theorem prover)|Lean]].
- Boris Cherny cites monads as clever abstractions that can make code unreadable.
- Moseley and Marks warn monads can be abused to embed a stateful, side-effecting sublanguage, reintroducing complexity.

Related: [[universal computation]], [[lean (theorem prover)]], [[abstraction layers]], [[functional programming]], [[referential transparency]], [[out of the tar pit - ben moseley and peter marks (2006)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Monad_(functional_programming)), [Baeldung](https://www.baeldung.com), [Moseley & Marks 2006](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
