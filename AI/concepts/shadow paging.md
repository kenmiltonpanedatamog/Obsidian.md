# Shadow Paging

**Shadow paging** is a database and file-system technique that provides atomicity by writing modified pages to new locations and atomically switching a root pointer, leaving old pages intact until commit.

- Lampson cites the Juniper file system's use of shadow pages to move data pages from a log into files by changing B-tree pointers.
- Because live data is not overwritten during a transaction, a crash before commit leaves the previous consistent state reachable.
- Old unreferenced pages must later be reclaimed; many systems instead favor write-ahead logging.

Related: [[atomic actions]], [[idempotence]], [[data independence]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Shadow_paging), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
