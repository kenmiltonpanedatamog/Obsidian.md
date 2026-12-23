# Unix Pipes and Filters

**Unix pipes and filters** form an interprocess pattern where a **pipe** (`pipe()`, shell `|`) streams one process's stdout directly into another's stdin, running small **filter** programs concurrently.

- Conceived by Doug McIlroy and built by Ken Thompson (1973), pipes reuse standard `read`/`write` [[file descriptor|file descriptors]] across the [[fork-exec model]].
- Eliminates temporary files and prevents monolithic option bloat in tools like `ls`.
- In [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]], pipelines like `ls | pr -2 | opr` embody the [[unix philosophy]] (limited to processes sharing an ancestor).

Related: [[unix philosophy]], [[unix shell]], [[file descriptor]], [[fork-exec model]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Harvard](https://www.harvard.edu), [Wikipedia](https://en.wikipedia.org)
