# End-to-End Principle

The **end-to-end principle** (or end-to-end argument) holds that functions needed for correctness of a distributed application—reliability, security, duplicate suppression, ordering—must be implemented at the application endpoints, because only they have the complete knowledge required.

- Low-level network mechanisms may still be useful as performance optimizations, not as substitutes for endpoint checks.
- Saltzer, Reed, and Clark illustrate with file-transfer checksums, delivery acknowledgements, encryption, FIFO ordering, SWALLOW, and [[two-phase commit]].
- The argument is a guideline for placing functions across [[abstraction layers]], not an absolute rule; endpoint choice matters.

Related: [[two-phase commit]], [[atomic actions]], [[datagram]], [[distributed systems]], [[abstraction layers]], [[end-to-end arguments in system design - saltzer, reed, and clark (1984)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/End-to-end_principle), [Saltzer, Reed & Clark PDF](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf)
