# Atomic Actions

An **atomic action** (transaction) is an operation that either completes fully or has no effect, so recovery never has to handle intermediate states.

- Lampson explains database atomicity using unique action identifiers, log entries, commit records, and undo/redo recovery; restartable entries may be re-applied safely.
- Examples include Juniper's shadow pages, the Alto file system's atomic directory updates, and Grapevine's eventually consistent updates.
- Atomicity is central to reliable storage, [[two-phase commit]], and [[distributed systems]].

Related: [[idempotence]], [[two-phase commit]], [[shadow paging]], [[distributed systems]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Atomicity_(database_systems)), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
