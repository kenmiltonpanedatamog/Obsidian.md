# Two-Phase Commit

**Two-phase commit** is an atomic commitment protocol that coordinates cooperating participants in a distributed transaction, ensuring they all commit or all abort.

- A coordinator first asks participants to prepare (vote) and, if all agree, instructs them to commit; failures can leave participants blocked until recovery.
- Saltzer, Reed, and Clark cite it as the sophisticated end-to-end acknowledgement required when several sites must act together.
- Lampson presents [[atomic actions]] built from logging, commit records, and restartable updates.

Related: [[end-to-end principle]], [[atomic actions]], [[idempotence]], [[distributed systems]], [[end-to-end arguments in system design - saltzer, reed, and clark (1984)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Two-phase_commit_protocol), [Saltzer, Reed & Clark PDF](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf)
