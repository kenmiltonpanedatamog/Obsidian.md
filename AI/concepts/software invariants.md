# Software Invariants

A **software invariant** is a logical condition or property about a system's state that must always remain true across execution steps, class boundaries, or loop iterations. Violation of an invariant signals a bug or corrupted state.

- Enforced via type systems, runtime assertions, central database "choke points," or [[formal methods]].
- As AI writes implementation code, engineers move up [[abstraction layers]] to specify invariants and edge cases rather than line-by-line logic.
- The [[relational model]] and [[functional relational programming (frp)]] state invariants declaratively as constraints every update must satisfy.

Related: [[formal methods]], [[lean (theorem prover)]], [[attack surface]], [[abstraction layers]], [[relational model]], [[functional relational programming (frp)]]
Sources: [MDN](https://developer.mozilla.org), [Wikipedia](https://en.wikipedia.org), [Moseley & Marks 2006](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
