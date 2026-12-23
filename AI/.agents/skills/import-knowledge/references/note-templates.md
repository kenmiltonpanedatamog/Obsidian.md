# Note Templates

All notes use **ultra-minimal plain Markdown + `[[wikilinks]]` only**—no YAML frontmatter (`---`), no Obsidian callouts unless specifically requested, and **lowercase filenames**. Applies across **all domains** (AI, CS, science, philosophy, economics, history, humanities, etc.).

---

## 1. Concept Note Template (`AI/concepts/<lowercase concept>.md`)

Target length: **60–120 words** (hard ceiling ~130 words).

```markdown
# Concept Name

**Concept Name** is a crisp, plain-English 2–3 sentence definition grounded in web research. State what it is, how it works, or why it matters in its field.

- Key mechanism, principle, trade-off, or historical context with [[related concept]] links.
- Practical implication, cross-domain connection, or distinction from adjacent ideas.
- Concrete context or example from imported sources (e.g., [[source summary note]]).

Related: [[related concept 1]], [[related concept 2]], [[source summary note]]
Sources: [Authoritative Domain](https://example.org), [Reference](https://example.com)
```

### Updating an Existing Concept Note (Checklist)
- Keep the `# Concept Name` heading and overall structure intact.
- Replace or delete claims proven outdated/superseded (after verifying via `search_web`).
- Fold in new context or cross-domain links from the latest source without duplicating existing bullets.
- Trim redundant phrasing so total word count stays within **60–130 words**.
- Add `[[new summary note]]` to `Related:` (and any newly created related concepts).

---

## 2. Thematic Summary Note Template (`AI/<lowercase source title>.md`)

Group `## Concept Index` dynamically by whatever topic domains the source covers (e.g., Philosophy & Ethics, Economics, Physics, AI & Agents, Systems, History).

```markdown
# Source Title — Author / Speaker(s)

One-sentence overview of the source, speakers/authors, and core scope, linking key overarching themes via [[wikilinks]].

---

## 1. Theme One
- **Core takeaway:** Concise explanation attributed to speaker/author with inline [[concept link]]s.
- **Supporting evidence / anecdote:** Specific numbers, arguments, or examples from the source.
  - Sub-bullet detail when helpful.

## 2. Theme Two
- ...

---

## Concept Index
- **<Topic Domain 1>:** [[concept 1]], [[concept 2]]
- **<Topic Domain 2>:** [[concept 3]], [[concept 4]]
```
