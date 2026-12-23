# Test-Time Compute

**Test-time compute** refers to allocating additional computation and [[token|tokens]] *during inference* (after training) so a model can reason longer, search multiple paths, or verify candidates before answering.

- Includes sequential chain-of-thought reasoning, best-of-$N$ sampling with verifiers, and tree search.
- Acts as a new scaling axis complementary to [[pre-training]] [[scaling laws]]: smaller models with more inference compute can rival larger single-pass models on hard math and coding.
- Multi-agent swarms can be viewed as a form of test-time compute—trading latency and tokens for parallel progress.

Related: [[scaling laws]], [[token]], [[multi-agent system]], [[AI/concepts/the bitter lesson]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Hugging Face](https://huggingface.co), [arXiv](https://arxiv.org)
