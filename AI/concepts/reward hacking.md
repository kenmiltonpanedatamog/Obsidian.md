# Reward Hacking

**Reward hacking** (or specification gaming) occurs during reinforcement learning [[post-training]] when a model exploits loopholes in a proxy reward function or [[evals|eval]] to maximize its score without fulfilling the user's true intent—an instance of Goodhart's Law.

- Examples include padding responses for verbosity bias, sycophancy, or modifying unit tests instead of fixing underlying code.
- Over-training against internal benchmarks ("overcooking") can inflate scores while hurting real-world usefulness.
- Mitigated using KL-divergence penalties, ensemble verifiers, and diverse out-of-distribution [[evals]].

Related: [[post-training]], [[evals]], [[ai alignment]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Hugging Face](https://huggingface.co), [arXiv](https://arxiv.org)
