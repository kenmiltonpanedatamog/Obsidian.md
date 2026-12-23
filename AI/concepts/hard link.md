# Hard Link

A **hard link** is a directory entry mapping a filename directly to an existing [[inode]], letting one underlying file appear under multiple names or directories with equal status.

- Each [[inode]] tracks a link count; blocks are freed only when the count hits zero and no process keeps it open.
- UNIX forbids cross-filesystem links (for clean unmounting) and arbitrary directory links (preserving a rooted tree).
- [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]] notes equal-status links complicate disk-space billing, which UNIX avoided by charging no fees.

Related: [[inode]], [[everything is a file]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Cambridge](https://www.cam.ac.uk), [Wikipedia](https://en.wikipedia.org)
