# Token

A **token** is the fundamental unit of text processed by a language model—representing a word, subword, syllable, or punctuation mark created during tokenization. In English, one token averages roughly three-quarters of a word.

- Prompts, system instructions, tool outputs, and model replies all consume tokens within the [[context window]].
- Acts as the compute and economic currency of [[ai agent]] systems ("tokens should have jobs" rather than brute-force execution).
- Streamed tokens are inspected in real time by [[safety classifiers]] and throttled by [[distributed systems]] APIs.

Related: [[context window]], [[perplexity]], [[test-time compute]], [[safety classifiers]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Redis](https://redis.io)
