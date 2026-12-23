# Continual Backpropagation

**Continual backpropagation** is a variation of standard gradient-descent backpropagation (Dohare, Sutton et al., *Nature* 2024) designed to stop **loss of plasticity**—where neural networks trained on continual streams gradually lose their ability to learn new tasks.

- Standard backpropagation initializes weights randomly only once; dead or saturated units eventually freeze network adaptability.
- Continual backpropagation periodically re-initializes a small fraction of low-utility neurons to small random weights, sustaining [[blind variation and selective retention (bvsr)|variation]] and lifelong plasticity ([[ai creativity and discovery - rich sutton (2026)]]).

Related: [[deep learning]], [[blind variation and selective retention (bvsr)]], [[reinforcement learning]], [[ai creativity and discovery - rich sutton (2026)]]
Sources: [arXiv](https://arxiv.org), [Incomplete Ideas (Rich Sutton)](http://www.incompleteideas.net)
