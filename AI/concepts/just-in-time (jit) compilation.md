# Just-in-Time (JIT) Compilation

**Just-in-time compilation** translates code into a faster machine representation at run time, usually one procedure or bytecode block at a time, and caches the result for reuse.

- Lampson describes "dynamic translation" as a spectrum from incremental compilation to translating a procedure on first call.
- An experimental Smalltalk system translated bytecodes on invocation into a few-thousand-instruction code cache; the C-machine translated stack-relative operands as instructions loaded.
- JIT pays off when cached code runs often enough to amortize translation, though it complicates reasoning about memory and control.

Related: [[compiler]], [[caching]], [[hints (computer systems)]], [[abstraction layers]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Just-in-time_compilation), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
