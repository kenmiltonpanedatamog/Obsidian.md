# Diverse Double-Compiling (DDC)

**Diverse Double-Compiling (DDC)** is David A. Wheeler's verification method (2005–2009) for defeating the [[trusting trust attack]] by proving an untrusted [[compiler]] binary matches its claimed source code.

- Compiles the compiler's source twice with an independent trusted compiler and twice with the untrusted binary, then compares final binaries bit-for-bit.
- Under deterministic builds, bit-for-bit equivalence rules out hidden self-propagating backdoors unless both compilers share identical colluding Trojans.
- Complements **reproducible builds** to defend modern [[supply chain attack|software supply chains]] against the dilemma in [[reflections on trusting trust - ken thompson (1984)]].

Related: [[trusting trust attack]], [[compiler bootstrapping]], [[supply chain attack]], [[compiler]], [[reflections on trusting trust - ken thompson (1984)]]
Sources: [David A. Wheeler](https://dwheeler.com), [arXiv](https://arxiv.org)
