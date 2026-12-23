# Defense in Depth

**Defense in depth** is a security architecture strategy that stacks multiple independent safeguards ("Swiss cheese model") so that if any single layer is bypassed, subsequent controls still prevent system compromise.

- Essential for AI because adaptive attacks like [[prompt injection]] or tool misuse can bypass any single guardrail.
- Anthropic's four AI safety layers: (1) [[ai alignment]] in training, (2) real-time [[safety classifiers]], (3) infrastructure [[sandboxing]] and network guardrails, and (4) offline monitoring with kill switches.
- Reduces reliance on trying to guess whether an agent's boundary-probing is persistence or malice.

Related: [[ai alignment]], [[safety classifiers]], [[sandboxing]], [[prompt injection]], [[attack surface]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Palo Alto Networks](https://www.paloaltonetworks.com), [AI Security and Safety](https://aisecurityandsafety.org)
