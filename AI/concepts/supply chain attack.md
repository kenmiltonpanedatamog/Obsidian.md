# Supply Chain Attack

A **supply chain attack** compromises software or hardware indirectly by infiltrating upstream dependencies, build toolchains, package registries, CI/CD pipelines, or firmware rather than final application source code.

- Exploits transitive trust across [[abstraction layers]]: clean source still yields malicious binaries if a [[compiler]], dependency, or hardware layer is subverted.
- Modern defenses combine [[defense in depth]], signing, SBOMs, reproducible builds, and [[diverse double-compiling (ddc)]].
- Generalizes [[reflections on trusting trust - ken thompson (1984)]]: trusting software reduces to trusting the people and infrastructure behind its toolchain.

Related: [[trusting trust attack]], [[diverse double-compiling (ddc)]], [[attack surface]], [[microcode]], [[defense in depth]], [[reflections on trusting trust - ken thompson (1984)]]
Sources: [NIST](https://www.nist.gov), [KTH](https://www.kth.se)
