# Data Independence

**Data independence** is the separation of a database's logical data model from its physical storage and access mechanisms, so applications are insulated from storage changes.

- Codd made it a core goal of the [[relational model]]; logical and physical schemas can evolve separately.
- Moseley and Marks compare it to their essential/accidental split: logical structure expresses meaning, while indexing, caching, and layout are performance hints.
- Poor separation lets physical performance concerns invade logical design, one reason they distrust conventional database implementations.

Related: [[relational model]], [[abstraction layers]], [[functional relational programming (frp)]], [[essential and accidental complexity]], [[out of the tar pit - ben moseley and peter marks (2006)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Data_independence), [Moseley & Marks 2006](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
