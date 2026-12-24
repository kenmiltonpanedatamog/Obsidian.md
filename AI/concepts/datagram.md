# Datagram

A **datagram** is a self-contained, connectionless packet carrying source and destination addresses, dispatched independently through a packet-switched network without guaranteed delivery, ordering, or duplicate suppression.

- The end-to-end debate contrasts datagrams with virtual circuits: reliable FIFO streams simplify some applications, but others must build those functions anyway.
- Lampson notes ARPANET's guaranteed-delivery rule was abandoned because applications still had to recover from host and network failures.
- Best-effort datagram networks let higher-level protocols add reliability only where required.

Related: [[end-to-end principle]], [[distributed systems]], [[two-phase commit]], [[end-to-end arguments in system design - saltzer, reed, and clark (1984)]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Datagram), [Wikipedia: Best-effort delivery](https://en.wikipedia.org/wiki/Best-effort_delivery), [Saltzer, Reed & Clark PDF](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf)
