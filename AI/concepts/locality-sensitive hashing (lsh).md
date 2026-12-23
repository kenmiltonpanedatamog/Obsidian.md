# Locality-Sensitive Hashing (LSH)

**Locality-Sensitive Hashing (LSH)** is an algorithmic technique for fast approximate nearest-neighbor search in high-dimensional spaces that uses hash functions designed to *maximize* collisions among similar points rather than avoid them.

- Reduces $O(N)$ linear scans to sub-linear bucket lookups, mitigating the curse of dimensionality across [[vector database]] retrieval, deduplication, and clustering.
- Its generalization extent is fixed purely by the hash function's similarity abstraction rather than data volume.
- François Chollet compares modern [[deep learning]] models to locality-sensitive hashtables: able to buy arbitrary skill via dense sampling, yet limited to local generalization ([[on the measure of intelligence - francois chollet (2019)]]).

Related: [[vector database]], [[deep learning]], [[spectrum of generalization]], [[occam's razor]], [[on the measure of intelligence - francois chollet (2019)]]
Sources: [Wikipedia](https://en.wikipedia.org), [arXiv](https://arxiv.org), [Purdue](https://www.cs.purdue.edu)