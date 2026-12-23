# Retrieval-Augmented Generation (RAG)

**Retrieval-Augmented Generation (RAG)** is an architecture that improves LLM accuracy and freshness by searching external data sources for relevant documents and injecting them into the [[context window]] before generating a response.

- Reduces hallucinations and avoids retraining when knowledge changes frequently.
- Traditionally relies on chunking text into embeddings stored in a [[vector database]] for semantic similarity search.
- In coding agents, Anthropic found simple plain-text files searched with `grep` often beat complex RAG pipelines—a corollary of [[AI/concepts/the bitter lesson]].

Related: [[vector database]], [[context window]], [[agent memory and dreaming]], [[AI/concepts/the bitter lesson]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [IBM](https://www.ibm.com), [Databricks](https://www.databricks.com)
