# Traps and Signals

**Traps** are synchronous CPU exceptions from hardware faults (invalid memory, odd addresses, unimplemented instructions), while **signals** are asynchronous notifications sent to processes (such as `interrupt` or `quit`).

- Hardware traps and `quit` default to terminating the process and dumping memory to `core`; `interrupt` halts without a dump.
- Processes can catch or ignore them: the [[unix shell]] ignores `quit`, editors catch `interrupt`, and unimplemented-instruction traps emulate floating-point math.
- Detailed in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]; modern kernels suppress core dumps for [[setuid (set-user-id)|setuid]] processes.

Related: [[unix shell]], [[setuid (set-user-id)]], [[fork-exec model]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Wikipedia](https://en.wikipedia.org)
