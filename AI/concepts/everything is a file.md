# Everything Is a File

**Everything is a file** is UNIX's unifying I/O abstraction: ordinary files, directories, hardware devices (`/dev` special files), and pipes share one namespace, permission model, and byte-stream syscall interface.

- Eliminates sequential-vs.-random splits and system record sizes via `open`, `read`, `write`, `seek`, and `close` on [[file descriptor|file descriptors]].
- Pushes device handling into the kernel so any program works with files, terminals, printers, or [[unix pipes and filters|pipes]].
- Highlighted in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]] for unifying I/O, naming, and protection.

Related: [[unix philosophy]], [[file descriptor]], [[inode]], [[abstraction layers]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Wikipedia](https://en.wikipedia.org), [Cambridge](https://www.cam.ac.uk)
