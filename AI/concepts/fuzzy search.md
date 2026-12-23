# Fuzzy Search

**Fuzzy search** (approximate string matching) retrieves text matches that are close—but not necessarily identical—to a query, tolerating typos, skipped characters, and partial patterns.

- Typically scores similarity using edit-distance algorithms such as Levenshtein or Damerau-Levenshtein distance.
- Powers `@` filename autocomplete in coding tools like Claude Code.
- Serves as a concrete example in the podcast where [[performance profiling]] showed eliminating Rust-to-TypeScript boundary overhead made a TypeScript fuzzy search faster than Rust.

Related: [[performance profiling]], [[vector database]], [[harness engineering]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [Wikipedia](https://en.wikipedia.org), [Typesense](https://typesense.org)
