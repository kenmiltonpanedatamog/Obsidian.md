# Hints (Computer Systems)

In Butler Lampson's terminology, a **hint** is a saved computation or piece of metadata that speeds up normal execution but may be wrong and must be checked against reliable "truth" before acting on it.

- Alto file systems treat disk labels and leader pages as truth and directory mappings, bitmaps, and page links as reconstructible accelerations.
- Ethernet carrier sensing, ARPANET routing tables, and Smalltalk inline method caches are other hints that occasionally fail.
- The pattern trades occasional verification cost for much faster common-case behavior.

Related: [[caching]], [[buffer cache]], [[just-in-time (jit) compilation]], [[end-to-end principle]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf), [Wikipedia: Cache](https://en.wikipedia.org/wiki/Cache_(computing))
