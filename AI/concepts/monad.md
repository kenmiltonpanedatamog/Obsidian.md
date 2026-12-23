# Monad

In functional programming (inspired by category theory), a **monad** is a design pattern that wraps values in a computational context (e.g., `Maybe`, `List`, `Promise`, or `IO`) and chains operations sequentially (`return`/`unit` and `bind`/`flatMap`) while safely isolating side effects.

- Preserves pure, deterministic functions while handling errors, state, asynchronous work, and I/O cleanly.
- Native to languages like Haskell (which shares roots with [[universal computation|lambda calculus]]) and [[lean (theorem prover)|Lean]].
- Mentioned humorously by Boris Cherny as an example of clever human abstractions that once made code unreadable—contrasted with simple, readable AI-generated code.

Related: [[universal computation]], [[lean (theorem prover)]], [[abstraction layers]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Wikipedia](https://en.wikipedia.org), [Baeldung](https://www.baeldung.com)
