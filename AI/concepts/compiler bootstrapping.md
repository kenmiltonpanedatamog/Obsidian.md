# Compiler Bootstrapping

**Compiler bootstrapping** builds a **self-hosting** [[compiler]]—written in the language it compiles—by compiling it first with a seed compiler and then using the resulting binary to compile future versions of itself.

- Solves chicken-and-egg language updates: once trained with a literal definition (like ASCII `11` for `\v`), portable self-referencing source (`'\v'`) perpetuates that knowledge solely across binaries.
- Lets language upgrades feed directly back into the compiler, akin to toolchain [[dogfooding]].
- Stage II of [[reflections on trusting trust - ken thompson (1984)]], enabling the [[trusting trust attack]].

Related: [[compiler]], [[quine (self-reproducing program)]], [[trusting trust attack]], [[diverse double-compiling (ddc)]], [[reflections on trusting trust - ken thompson (1984)]]
Sources: [Wikipedia](https://en.wikipedia.org), [arXiv](https://arxiv.org)
