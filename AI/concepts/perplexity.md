# Perplexity

**Perplexity** is an intrinsic evaluation metric for language models that measures how uncertain or "surprised" a model is when predicting the next [[token]] in a held-out text sequence. Mathematically, it equals the exponentiated average negative log-likelihood ($\exp$ of cross-entropy loss).

- **Lower perplexity** indicates higher predictive accuracy; a perplexity of 10 means the model's uncertainty equals choosing uniformly among 10 options.
- Primarily tracks [[pre-training]] progress across checkpoints using identical tokenizers and datasets.
- Does not measure downstream instruction-following, coding reliability, or safety—making [[evals]] essential during [[post-training]].

Related: [[pre-training]], [[token]], [[scaling laws]], [[evals]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Hugging Face](https://huggingface.co), [GeeksforGeeks](https://www.geeksforgeeks.org)
