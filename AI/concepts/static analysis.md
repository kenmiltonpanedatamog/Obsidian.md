# Static Analysis

**Static analysis** inspects source code for bugs, security flaws, and rule violations *without* running it, using lexers, parsers, ASTs, and data-flow checks.

- Ranges from [[compiler]] warnings to custom lint rules and Claude Code's permissions.
- Cannot catch a [[trusting trust attack]] hidden in an untrusted compiler binary ([[reflections on trusting trust - ken thompson (1984)]]).
- Lampson advises using static analysis when possible—compiler register allocation or sequential disk layouts—and falling back to dynamic schemes otherwise ([[hints for computer system design - butler w. lampson (1983)]]).
- Complements [[performance profiling]], [[diverse double-compiling (ddc)]], and [[defense in depth]].

Related: [[compiler]], [[formal methods]], [[software invariants]], [[harness engineering]], [[trusting trust attack]], [[diverse double-compiling (ddc)]], [[hints for computer system design - butler w. lampson (1983)]]
Sources: [IBM](https://www.ibm.com), [NIST](https://www.nist.gov), [Lampson 1983 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
