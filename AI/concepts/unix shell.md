# Unix Shell

The **Unix shell** (`sh`) is a command-line interpreter that parses user commands, wires I/O redirection and [[unix pipes and filters|pipelines]], and runs programs via the [[fork-exec model]].

- Runs as an ordinary, swappable user-space program—consuming no wired-down kernel memory and letting login entries substitute custom interfaces (editors or restricted games).
- Supports sequencing (`;`), backgrounding (`&`), grouping (`(...)`), and scripts (`sh < script`), exiting on EOF so `init` respawns login.
- Inspired by [[multics]] and TENEX in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]].

Related: [[fork-exec model]], [[unix pipes and filters]], [[file descriptor]], [[unix philosophy]], [[multics]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Wikipedia](https://en.wikipedia.org), [Harvard](https://www.harvard.edu)
