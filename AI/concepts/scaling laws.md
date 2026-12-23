# Scaling Laws

**Scaling laws** are empirical power-law relationships showing that a neural language model's [[pre-training]] loss decreases predictably as model parameters ($N$), training dataset [[token|tokens]] ($D$), and compute ($C$) scale up together.

- **Kaplan et al. (2020)** showed smooth scaling across orders of magnitude; **Chinchilla (Hoffmann et al., 2022)** showed parameters and data should scale equally (~20 tokens per parameter).
- Extended beyond training to [[test-time compute]] and potentially [[multi-agent system]] token budgets ("fourth kind of scaling").
- Closely linked to [[AI/concepts/the bitter lesson]] and [[emergent behavior]].

Related: [[pre-training]], [[test-time compute]], [[AI/concepts/the bitter lesson]], [[emergent behavior]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [arXiv](https://arxiv.org), [Wikipedia](https://en.wikipedia.org)
