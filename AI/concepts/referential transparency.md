# Referential Transparency

**Referential transparency** is the property that an expression or function call always produces the same result for the same arguments, so it can be replaced by its value without changing program behavior.

- Moseley and Marks argue it removes one major weakness of testing—hidden dependencies—and makes informal reasoning far more reliable.
- It requires avoiding [[mutable state]] and side effects; Haskell pursues it via purity and [[monad|monads]].
- Even with transparency, a single giant state parameter can erase practical understanding, and testing still cannot cover all inputs.

Related: [[functional programming]], [[mutable state]], [[declarative vs imperative programming]], [[monad]], [[out of the tar pit - ben moseley and peter marks (2006)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Referential_transparency), [Moseley & Marks 2006](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
