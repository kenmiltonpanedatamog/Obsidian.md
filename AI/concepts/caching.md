# Caching

**Caching** stores the results of expensive computations or fetched data in faster storage so repeated accesses can be served without redoing the work.

- Lampson recommends caching answers only for functional computations or invalidating entries when underlying values change; small edits should invalidate few entries.
- Hardware caches, virtual memory, and [[buffer cache|buffer caches]] are canonical examples; Bravo's editor caches line layouts and paragraph shapes.
- Adaptive cache sizes and careful invalidation prevent thrashing and stale results; [[hints (computer systems)|hints]] add fast paths verified before use.

Related: [[buffer cache]], [[hints (computer systems)]], [[performance profiling]], [[abstraction layers]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Cache_(computing)), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
