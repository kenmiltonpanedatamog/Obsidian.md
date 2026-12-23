# Software Invariants

A **software invariant** is a logical condition or property about a system's state that must always remain true across execution steps, class boundaries, or loop iterations. Violation of an invariant signals a bug or corrupted state.

- Enforced via type systems, runtime assertions, central database "choke points," or [[formal methods]].
- As AI writes more implementation code, engineers increasingly move up [[abstraction layers]] to specify invariants and edge cases rather than line-by-line logic.
- Centralizing invariants at single choke points shrinks a codebase's [[attack surface]].

Related: [[formal methods]], [[lean (theorem prover)]], [[attack surface]], [[abstraction layers]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [MDN](https://developer.mozilla.org), [Wikipedia](https://en.wikipedia.org)
