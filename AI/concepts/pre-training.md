# Pre-training

**Pre-training** is the initial, compute-intensive phase of building an LLM, where a neural network with randomly initialized weights is trained from scratch on trillions of [[token|tokens]] of raw text and code via next-token prediction.

- Consumes the vast majority of total compute and produces a knowledgeable "base model" that predicts text fluently but does not yet follow instructions safely.
- Progress is tracked via cross-entropy loss curves and [[perplexity]], governed by [[scaling laws]].
- Must be followed by [[post-training]] to turn raw capability into a helpful, aligned assistant.

Related: [[post-training]], [[perplexity]], [[scaling laws]], [[token]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Wikipedia](https://en.wikipedia.org)
