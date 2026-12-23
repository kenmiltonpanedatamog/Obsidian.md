# Vector Database

A **vector database** is a specialized database built to store, index, and query high-dimensional numerical vectors (**embeddings**) that represent the semantic meaning of text, code, images, or audio.

- Uses similarity metrics (such as cosine similarity) to retrieve conceptually related items rather than requiring exact keyword matches.
- Serves as the typical retrieval backend for [[retrieval-augmented generation (rag)|RAG]] applications.
- For codebase search in Claude Code, a vector database proved unnecessary compared to direct filesystem search (`grep` and [[fuzzy search]]), echoing [[AI/concepts/the bitter lesson]].

Related: [[retrieval-augmented generation (rag)]], [[fuzzy search]], [[AI/concepts/the bitter lesson]], [[agent memory and dreaming]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [NVIDIA](https://www.nvidia.com), [GeeksforGeeks](https://www.geeksforgeeks.org)
