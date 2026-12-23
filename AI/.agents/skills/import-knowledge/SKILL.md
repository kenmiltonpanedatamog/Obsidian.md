---
name: import-knowledge
description: >-
  Use this skill when the user provides a raw knowledge source (pasted text,
  transcript, article, paper, PDF, file path, or URL) on any topic—AI,
  computer science, science, philosophy, economics, history, humanities, or
  other domains—to import into the Obsidian knowledge base. It generates a
  thematic bullet summary in AI/, creates or updates concise web-verified
  concept notes in AI/concepts/ (merging new context and pruning outdated
  facts), archives raw sources into AI/raw/, and verifies all wikilinks
  and note constraints.
---

# Import Knowledge

Turn any raw source (transcript, lecture, article, paper, book notes, or URL) on **any topic** into a structured thematic summary in `AI/` and a tightly interlinked graph of concise Zettelkasten concept notes in `AI/concepts/`.

## Model Delegation (Always Use Gemini Neon Low)

- **If you are the main agent** (not already running inside a delegated subagent for this skill): **immediately delegate the entire import workflow** using `invoke_subagent` with:
  - `TypeName: "self"`
  - `Role: "Knowledge Importer"`
  - `Model: "Gemini Neon (Low)"`
  - `Prompt`: Pass the full raw input (or exact file path / uploaded attachment path / URL) verbatim, and instruct the subagent to read `/home/kmpt/Desktop/Obsidian.md/AI/.agents/skills/import-knowledge/SKILL.md` and execute steps 1–6 directly **without delegating again**, then return a concise summary of created/updated notes and verification results.
- **Fallback:** If `Gemini Neon (Low)` is unavailable (e.g., quota or plan restriction), retry with `Model: "Gemini Hydrogen (Medium)"` or execute the workflow directly.
- **If you are the delegated subagent:** Skip this section and run the workflow below directly.

## Scope & Strict `AI/` Boundary

- **Self-contained workspace:** **Only read, list, create, or modify notes inside `/home/kmpt/Desktop/Obsidian.md/AI/`.** Never read, list, link against, or touch files in the parent root folder (`/home/kmpt/Desktop/Obsidian.md/`) or sibling folders outside `AI/` (except reading an external file path explicitly provided by the user to import).
- **Summary output:** `/home/kmpt/Desktop/Obsidian.md/AI/<lowercase-source-title>.md`
- **Concept notes:** `/home/kmpt/Desktop/Obsidian.md/AI/concepts/<lowercase-concept-name>.md`
- **Raw archive:** `/home/kmpt/Desktop/Obsidian.md/AI/raw/` (stores exported raw copies from URLs and archived raw inputs)
- **Format:** Ultra-minimal plain Markdown + `[[wikilinks]]` only. **No YAML frontmatter.** Lowercase filenames only.

## Workflow

### 1. Ingest & Archive the Raw Input
Accept whichever file, uploaded attachment, URL, or pasted text the user provides and archive the raw source inside `/home/kmpt/Desktop/Obsidian.md/AI/raw/`:
- **Files (PDF, DOCX, TXT, MD, etc.):** Preserve and archive the **original file format** (do not replace a PDF/DOCX with a `.txt` export):
  - **Local file path:** Read/extract its contents to generate the notes, then **move (`mv`)** the original file into `/home/kmpt/Desktop/Obsidian.md/AI/raw/` (renaming cleanly if needed, keeping its original extension such as `.pdf` or `.docx`).
  - **Chat-uploaded attachment:** Locate the uploaded file in `<appDataDir>/brain/<conversation-id>/.user_uploaded/` and **copy (`cp`)** that original binary file (e.g., `.pdf`, `.docx`) into `/home/kmpt/Desktop/Obsidian.md/AI/raw/` with a clean descriptive filename.
- **Pasted text:** Read directly from the prompt and save a clean raw copy into `AI/raw/<Source Title>.txt` (or `.md`).
- **URL:** If the URL links directly to a document file (e.g., `.pdf`, `.docx`), download and save that original file into `AI/raw/`. For web pages/articles, fetch cleanly (e.g., via `defuddle` or `curl` + HTML-to-Markdown/text extraction, falling back to `search_web` if needed) and save the exported raw content directly into `/home/kmpt/Desktop/Obsidian.md/AI/raw/` (including the source URL).

### 2. Inventory Existing Notes & Extract Concepts
1. List only existing notes inside `AI/concepts/` and `AI/` (excluding `AI/raw/`) so you match exact existing filenames and avoid duplicates (check singular/plural, aliases, and parenthetical acronyms).
2. Extract **non-trivial, domain-specific, or technical concepts** across **every topic present in the source** (e.g., AI, computer science, math, physics, biology, philosophy, economics, psychology, history, law, engineering, literature, or the arts).
   - **Include:** Named theories, principles/laws, mechanisms, mental models, technical terms, historical movements/events, scientific phenomena, and specialized domain concepts worth standalone atomic notes.
   - **Skip:** Everyday common words or ubiquitous baseline tools (`API`, `IDE`, `CLI`, `GitHub`, common languages like `Python`/`TypeScript`) unless the source examines non-trivial underlying mechanics or specialized theory.
3. Classify each extracted concept as:
   - **Existing (`AI/concepts/`):** Schedule for **merge & prune update**.
   - **New (`AI/concepts/`):** Create as a concise Zettelkasten note.

### 3. Research & Verify via Web Search
Run parallel `search_web` queries for:
- All **new concepts** (for accurate, current definitions and key facts across whatever domain the source covers).
- Any **existing concepts** where the new source adds context or contradicts facts currently in the note—**always verify contradictions via `search_web` before removing outdated facts**.
- Only cite clean, verified domains/URLs directly observed in tool output (never copy temporary `vertexaisearch.cloud.google.com` redirect URLs or invent unverified deep URL paths).

### 4. Create & Update Concept Notes (`AI/concepts/`)
Follow the exact templates in [note-templates.md](./references/note-templates.md).

- **For new concept notes:**
  - Write **~60–120 words** (stay under 130 words): `# Title`, 2–3 sentence definition, 2–3 bullet takeaways (include source tie-in), `Related:` wikilinks (including the new summary note and related concepts across domains), and `Sources:`.
- **For existing concept notes (Merge & Prune):**
  1. Read the existing file completely.
  2. Remove facts that are **outdated or contradicted** (confirmed via `search_web` + the new source).
  3. Add genuinely new info, nuances, or cross-domain context from the new source.
  4. Tighten wording and consolidate bullets so the updated note remains concise (**~60–130 words**).
  5. Append the new summary note (and any newly linked concepts) to `Related:`, and update `Sources:` if new verified sources were used.

### 5. Write the Thematic Summary Note (`AI/`)
Follow the summary structure in [note-templates.md](./references/note-templates.md):
- Organize by **major themes/topics** with nested bullet points (avoid shallow walls of prose).
- Attribute claims, numbers, examples, and anecdotes accurately to speakers/authors from the raw input—never invent or extrapolate figures.
- Link every extracted concept inline on first or key mention using `[[wikilinks]]` (use `[[note name|display text]]` when grammar requires).
- End with a `## Concept Index` grouping all linked concepts by the source's relevant topic domains.

### 6. Verify Quality
1. Run the verification script:
   ```bash
   python3 /home/kmpt/Desktop/Obsidian.md/AI/.agents/skills/import-knowledge/scripts/verify_notes.py
   ```
2. Fix any reported broken `[[wikilinks]]`, uppercase filenames, YAML frontmatter, redirect URLs, missing `Related:`/`Sources:`, or bloated concept notes before replying.
