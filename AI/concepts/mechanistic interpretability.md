# Mechanistic Interpretability

**Mechanistic interpretability** is an AI safety field that reverse-engineers a neural network's learned weights and **neural activations** into human-understandable features and circuits—analogous to decompiling a binary back into source code.

- **Linear probes** (activation probes) train lightweight classifiers on internal hidden states to detect concepts like truthfulness, deception, or [[prompt injection]] before unsafe text is even emitted.
- Sparse Autoencoders (SAEs) disentangle overlapping ("polysemantic") neurons into distinct interpretable features.
- Used at Anthropic in runtime monitors and next-generation [[safety classifiers]] to halt hijacked generations mid-stream.

Related: [[ai alignment]], [[prompt injection]], [[safety classifiers]], [[defense in depth]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Anthropic](https://www.anthropic.com)
