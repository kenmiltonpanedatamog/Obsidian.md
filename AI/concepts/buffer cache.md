# Buffer Cache

A **buffer cache** is an in-kernel RAM cache of disk blocks that intercepts filesystem reads and writes to minimize slow physical disk I/O.

- Presents seemingly synchronous, unbuffered byte-level I/O to user programs while batching reads and deferring dirty block writes asynchronously.
- Absorbs small-unit I/O in memory, so reading full 512-byte blocks mostly saves syscall overhead rather than extra disk trips.
- Described for 512-byte blocks in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]; modern kernels largely unify it with the virtual-memory page cache.

Related: [[inode]], [[everything is a file]], [[abstraction layers]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Cambridge](https://www.cam.ac.uk), [Wikipedia](https://en.wikipedia.org)
