# Idempotence

**Idempotence** is the property of an operation that applying it repeatedly has the same effect as applying it once, such as setting a variable to a value rather than incrementing it.

- Lampson requires log entries to be restartable (idempotent) so recovery can replay them partially or repeatedly without changing the result.
- It makes retries safe; end-to-end duplicate suppression and transactional replays both depend on recognizing whether repeated requests were already applied.
- Purely functional updates are easier to replay because their result depends only on arguments.

Related: [[atomic actions]], [[two-phase commit]], [[referential transparency]], [[end-to-end principle]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Idempotence), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
