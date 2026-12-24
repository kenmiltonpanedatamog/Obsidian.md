# Information Hiding

**Information hiding** is the design principle that modules should conceal the design decisions most likely to change—their internal data structures and algorithms—behind stable interfaces.

- Lampson separates an interface, the assumptions clients may rely on, from implementation "secrets" clients must not assume.
- He frames every interface as a small programming language and warns that keeping secrets trades off against exposing enough power for performance.
- Stable basic interfaces matter because changing shared assumptions across a large system is costly.

Related: [[abstraction layers]], [[object-oriented programming (oop)]], [[hints for computer system design - butler w. lampson (1983)]], [[no silver bullet - frederick p. brooks jr. (1986)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Information_hiding), [Wikipedia: Interface (computing)](https://en.wikipedia.org/wiki/Interface_(computing)), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
