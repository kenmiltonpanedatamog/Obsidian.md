# Fork-Exec Model

The **fork-exec model** is UNIX's two-step process architecture separating process duplication (`fork`) from loading a new executable (`exec`), paired with `wait` and `exit` for synchronization.

- `fork()` clones memory and inherits open [[file descriptor|file descriptors]] (sharing offsets); `exec()` replaces code and data while keeping open descriptors and cwd intact.
- The gap between `fork` and `exec` makes I/O redirection, [[unix pipes and filters|pipelines]], and background jobs (`&`, skipping `wait`) trivial in user space.
- Credited to Berkeley's SDS 930 in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]], powering both `init` and the [[unix shell]].

Related: [[unix shell]], [[file descriptor]], [[unix pipes and filters]], [[time-sharing system]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [UCSD](https://www.ucsd.edu), [UC Berkeley](https://www.berkeley.edu), [Wikipedia](https://en.wikipedia.org)
