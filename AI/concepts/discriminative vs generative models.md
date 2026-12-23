# Discriminative vs Generative Models

**Discriminative models** learn the conditional decision boundary $P(y \mid x)$ directly to classify or predict targets given inputs, whereas **generative models** learn the joint or data distribution $P(x, y)$ or $P(x)$ to explain and synthesize new samples.

- Discriminative models (e.g., logistic regression, SVMs, classification neural nets) avoid modeling irrelevant input details, often yielding higher predictive accuracy.
- Generative models (e.g., [[hidden markov model (hmm)|HMMs]], diffusion models, LLMs in [[generative ai]]) can synthesize data but face harder modeling problems.
- Rich Sutton's slogans emphasize that discriminative models usually outperform generative ones for decision tasks ([[rich's slogans - rich sutton]]).

Related: [[generative ai]], [[supervised learning]], [[hidden markov model (hmm)]], [[rich's slogans - rich sutton]]
Sources: [DataCamp](https://www.datacamp.com), [GeeksforGeeks](https://www.geeksforgeeks.org)
