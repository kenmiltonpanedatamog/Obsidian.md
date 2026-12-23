<div align="center">

<img src="assets/obsidian-logo.svg" alt="Obsidian Logo" width="84" />

# Import Knowledge Skill

**An agent skill for Obsidian that turns any PDF, article, transcript, or raw note into a clean, web-verified knowledge graph in one prompt.**

![Type](https://img.shields.io/badge/Type-Agent%20Skill-8a5cf5?style=flat-square)
![Obsidian](https://img.shields.io/badge/Obsidian-Plain%20Markdown-26262c?style=flat-square)
![Format](https://img.shields.io/badge/Format-No%20Frontmatter-26262c?style=flat-square)
![Scope](https://img.shields.io/badge/Topics-Any%20Domain-a882ff?style=flat-square)

<br />

<img src="assets/preview.png" alt="Import Knowledge skill preview in Obsidian" width="760" />

</div>

---

## How It Works

<div align="center">
  <img src="assets/workflow.png" alt="Three-step Import Knowledge workflow" width="760" />
</div>

<br />

1. **Drop any source** — Paste text, share a URL, point to a local file, or attach a PDF/DOCX in chat. The original file is safely archived in `AI/raw/`.
2. **Verify and link** — The skill extracts non-trivial ideas across every topic in the source, checks facts on the web, updates existing notes (merging new context and pruning outdated claims), and creates concise new concept cards.
3. **Enjoy a clean knowledge graph** — You get a structured thematic summary in `AI/`, atomic 60–120 word concept notes in `AI/concepts/`, and automatic checks ensuring every `[[wikilink]]` resolves.

For example, dropping `Reflections on Trusting Trust - Ken Thompson (1984).pdf` archives the original PDF in `AI/raw/`, creates `AI/reflections on trusting trust - ken thompson (1984).md`, and links atomic notes like `[[trusting trust attack]]`, `[[compiler bootstrapping]]`, and `[[diverse double-compiling (ddc)]]` inside `AI/concepts/`.

---

## Highlights

- **Works with any source or topic** — Handles PDFs, web articles, transcripts, papers, book notes, and pasted text across AI, computer science, science, philosophy, economics, history, and more.
- **Keeps notes fresh automatically** — Instead of creating duplicates, existing concept notes are read, web-checked, merged with new nuances, and pruned of outdated claims.
- **Zero clutter, zero lock-in** — Ultra-minimal plain Markdown and `[[wikilinks]]` only—no bloated YAML frontmatter, no plugin lock-in, and lowercase filenames throughout.
- **Built-in safety & quality checks** — Stays strictly inside `AI/` so the rest of your vault is untouched, then runs a verification script to catch broken links, oversized notes, or formatting slips.

---

## Quick Start

### 1. Make sure you have the basics

Works with **Obsidian** and any agent that supports skills (such as Antigravity), plus **Python 3** for the optional link checker.

<details>
<summary><b>Optional tools for cleaner web article imports</b></summary>

<br />

- **Defuddle CLI** (extracts clean Markdown from web pages automatically):
  ```bash
  npm install -g defuddle
  ```
- Without it, the skill falls back to standard page fetching and web search automatically.

</details>

### 2. Clone or copy the skill into your setup

```bash
git clone https://github.com/kenmiltonpanedatamog/Obsidian.md.git
```

The skill lives at [`AI/.agents/skills/import-knowledge/`](AI/.agents/skills/import-knowledge/). Then open the vault and ask your agent:

> *"Import this paper into my vault"* (and attach a PDF, paste a URL, or paste your notes)

<details>
<summary><b>Use the skill globally across all workspaces</b></summary>

<br />

Copy the skill folder into your global skills directory so it works from any conversation:

```bash
mkdir -p ~/.gemini/config/skills
cp -r Obsidian.md/AI/.agents/skills/import-knowledge ~/.gemini/config/skills/
```

</details>

---

## Customize the Skill

Everything that controls how `import-knowledge` behaves lives in three plain-text files inside [`AI/.agents/skills/import-knowledge/`](AI/.agents/skills/import-knowledge/).

<div align="center">
  <img src="assets/customize.png" alt="Three files to customize the Import Knowledge skill" width="740" />
</div>

<br />

| What you want to change | File to edit | What to look for |
| --- | --- | --- |
| **Target vault folder** | `SKILL.md` | Replace the `AI/` vault path under **Scope & Strict `AI/` Boundary** and step 6 |
| **Skipped common words** | `SKILL.md` | Edit the **Skip** list in Step 2 (e.g., add or remove terms like `API`, `CLI`, `Python`) |
| **Archive behavior** | `SKILL.md` | Change `mv` (move) to `cp` (copy) in Step 1 if you want to keep local files in place |
| **Note structure & tone** | `references/note-templates.md` | Adjust the headings, bullet style, or `Related:` / `Sources:` lines |
| **Concept note word count** | `SKILL.md`, `references/note-templates.md`, `scripts/verify_notes.py` | Update the `60–120` target and `MIN_CONCEPT_WORDS` / `MAX_CONCEPT_WORDS_*` values |
| **Frontmatter or Title Case** | `SKILL.md`, `references/note-templates.md`, `scripts/verify_notes.py` | Update the format rules and relax the matching checks in `verify_notes.py` |

> **Tip:** Whenever you change a structural rule (like word limits, frontmatter, or filename casing), update `scripts/verify_notes.py` to match so the automatic quality check stays in sync.

### Step-by-Step Customization Recipes

<details>
<summary><b>1. Point the skill at your own Obsidian folder</b></summary>

<br />

1. Open [`SKILL.md`](AI/.agents/skills/import-knowledge/SKILL.md) and replace `/home/kmpt/Desktop/Obsidian.md/AI/` with the absolute path to your vault folder (for example, `/Users/you/Notes/Knowledge/`).
2. If you want different subfolder names than `concepts/` or `raw/`, rename them in `SKILL.md`, [`references/note-templates.md`](AI/.agents/skills/import-knowledge/references/note-templates.md), and at the top of [`scripts/verify_notes.py`](AI/.agents/skills/import-knowledge/scripts/verify_notes.py):
   ```python
   CONCEPTS_DIR = os.path.join(AI_DIR, "concepts")
   SKIP_AI_SUBDIRS = {"raw"}
   ```
3. Run the checker to confirm it finds your folder cleanly:
   ```bash
   python3 AI/.agents/skills/import-knowledge/scripts/verify_notes.py
   ```

</details>

<details>
<summary><b>2. Make concept notes longer (or shorter)</b></summary>

<br />

1. In [`SKILL.md`](AI/.agents/skills/import-knowledge/SKILL.md) (Step 4) and [`references/note-templates.md`](AI/.agents/skills/import-knowledge/references/note-templates.md), change the `60–120 words` target to your preferred range (for example, `120–250 words` for deeper study notes).
2. Update the matching thresholds at the top of [`scripts/verify_notes.py`](AI/.agents/skills/import-knowledge/scripts/verify_notes.py):
   ```python
   MAX_CONCEPT_WORDS_WARN = 250
   MAX_CONCEPT_WORDS_FAIL = 300
   MIN_CONCEPT_WORDS = 80
   ```

</details>

<details>
<summary><b>3. Allow YAML frontmatter, tags, or Title Case filenames</b></summary>

<br />

1. In [`SKILL.md`](AI/.agents/skills/import-knowledge/SKILL.md) and [`references/note-templates.md`](AI/.agents/skills/import-knowledge/references/note-templates.md), remove the *"No YAML frontmatter"* or *"Lowercase filenames only"* instruction and add your preferred frontmatter template (such as `tags:` or `created:`).
2. In [`scripts/verify_notes.py`](AI/.agents/skills/import-knowledge/scripts/verify_notes.py), remove or comment out the checks you no longer want:
   - Lowercase check: `if fname != fname.lower():`
   - Frontmatter check: `if text.lstrip().startswith("---\n"):`

</details>

<details>
<summary><b>4. Change which sources get moved vs. copied</b></summary>

<br />

By default, importing a local file path **moves** (`mv`) the original file into `AI/raw/` so your Downloads or Desktop stays clean. If you prefer leaving original files untouched:

1. Open [`SKILL.md`](AI/.agents/skills/import-knowledge/SKILL.md), Step 1 (**Local file path**).
2. Change **move (`mv`)** to **copy (`cp`)**.

</details>

---

## Vault Layout

```text
AI/
├── <lowercase source summary>.md          # Thematic bullet summaries + Concept Index
├── concepts/
│   └── <lowercase concept name>.md        # Concise, web-verified atomic notes
├── raw/
│   └── <Original Source File>.pdf         # Untouched archive of raw inputs & exports
└── .agents/skills/import-knowledge/
    ├── SKILL.md                           # Workflow instructions & vault rules
    ├── references/note-templates.md       # Summary & concept note templates
    └── scripts/verify_notes.py            # Automated link & formatting checker
```

You can run the quality check anytime on its own:

```bash
python3 AI/.agents/skills/import-knowledge/scripts/verify_notes.py
```

---

## Note on Vault Safety

Your existing notes outside `AI/` are never read, modified, or linked by this skill, and `.gitignore` only tracks `README.md`, `assets/`, and `AI/`.
