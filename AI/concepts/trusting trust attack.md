# Trusting Trust Attack

The **Trusting Trust attack** is a self-propagating [[compiler]] backdoor unveiled by Ken Thompson in his 1983 [[turing award]] lecture, proving malware can persist indefinitely in binaries with zero trace in source code.

- Combines a [[quine (self-reproducing program)|quine]] with [[compiler bootstrapping]]: an infected compiler backdoors `login` *and* reinserts both Trojans whenever recompiling itself.
- Once installed and erased from source, neither [[static analysis]] nor code review can detect it.
- Presented in [[reflections on trusting trust - ken thompson (1984)]] (inspired by Karger and Schell's 1974 [[multics]] audit) and countered by [[diverse double-compiling (ddc)]].

Related: [[compiler]], [[compiler bootstrapping]], [[quine (self-reproducing program)]], [[diverse double-compiling (ddc)]], [[supply chain attack]], [[reflections on trusting trust - ken thompson (1984)]]
Sources: [ACM](https://www.acm.org), [Cambridge](https://www.cam.ac.uk), [David A. Wheeler](https://dwheeler.com)
