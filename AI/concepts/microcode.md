# Microcode

**Microcode** is a processor-internal instruction layer in a CPU's control store that translates [[machine code and assembly|machine-code]] opcodes into primitive hardware control signals.

- Sits beneath assembly and OS kernels in computing's [[abstraction layers]]; modern CPUs load signed microcode updates (via firmware or OS boot) to patch silicon errata and side-channel flaws.
- Because higher software cannot easily inspect internal CPU execution, compromised microcode is a severe [[supply chain attack]] vector.
- Cited in [[reflections on trusting trust - ken thompson (1984)]] as the deepest, nearly undetectable layer for a [[trusting trust attack]].

Related: [[machine code and assembly]], [[abstraction layers]], [[trusting trust attack]], [[supply chain attack]], [[reflections on trusting trust - ken thompson (1984)]]
Sources: [Wikipedia](https://en.wikipedia.org), [NIST](https://www.nist.gov)
