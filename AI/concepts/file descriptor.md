# File Descriptor

A **file descriptor** is a small non-negative integer handle (`open`, `creat`, `pipe`) indexing a per-process table pointing to an open file's [[inode]], mode, and byte offset.

- Programs launched by the [[unix shell]] inherit descriptors `0` (stdin) and `1` (stdout), later adding `2` (stderr).
- Because the kernel assigns the lowest unused descriptor and preserves open descriptors across the [[fork-exec model]], closing `0`/`1` and opening a file cleanly implements `<` and `>`.
- In [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]], this keeps redirection logic out of individual commands.

Related: [[everything is a file]], [[fork-exec model]], [[unix shell]], [[unix pipes and filters]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [UCSD](https://www.ucsd.edu), [Wikipedia](https://en.wikipedia.org)
