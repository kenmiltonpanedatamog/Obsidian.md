#!/usr/bin/env python3
"""Verify Obsidian notes strictly inside AI/ for link integrity, naming, and style rules."""

from __future__ import annotations

import os
import re
import sys

AI_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
CONCEPTS_DIR = os.path.join(AI_DIR, "concepts")
SKIP_AI_SUBDIRS = {"raw"}

MAX_CONCEPT_WORDS_WARN = 130
MAX_CONCEPT_WORDS_FAIL = 150
MIN_CONCEPT_WORDS = 50


def collect_valid_targets() -> tuple[set[str], set[str]]:
    basenames: set[str] = set()
    rel_paths: set[str] = set()
    for root, dirs, files in os.walk(AI_DIR):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in SKIP_AI_SUBDIRS]
        for fname in files:
            if fname.endswith(".md"):
                stem = fname[:-3]
                basenames.add(stem)
                rel = os.path.relpath(os.path.join(root, stem), AI_DIR)
                rel_paths.add(rel)
                rel_paths.add(f"AI/{rel}")
    return basenames, rel_paths


def check_notes() -> int:
    if not os.path.isdir(AI_DIR):
        print(f"ERROR: Missing directory {AI_DIR}")
        return 1

    valid_basenames, valid_rel_paths = collect_valid_targets()
    errors: list[str] = []
    warnings: list[str] = []

    md_files: list[str] = []
    for root, dirs, files in os.walk(AI_DIR):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in SKIP_AI_SUBDIRS]
        for fname in sorted(files):
            if fname.endswith(".md"):
                md_files.append(os.path.join(root, fname))

    for path in md_files:
        rel = os.path.relpath(path, AI_DIR)
        fname = os.path.basename(path)
        is_concept = os.path.dirname(path) == CONCEPTS_DIR

        if fname != fname.lower():
            errors.append(f"[{rel}] Filename must be lowercase.")

        with open(path, encoding="utf-8") as fh:
            text = fh.read()

        if text.lstrip().startswith("---\n"):
            errors.append(f"[{rel}] Unexpected YAML frontmatter found.")

        if "vertexaisearch.cloud.google.com" in text:
            errors.append(f"[{rel}] Temporary vertexaisearch redirect URL found.")

        for match in re.finditer(r"\[\[([^\]|#]+)", text):
            target = match.group(1).strip()
            if "/" in target:
                if target not in valid_rel_paths:
                    errors.append(f"[{rel}] Broken path wikilink: [[{target}]]")
            elif target not in valid_basenames:
                errors.append(f"[{rel}] Broken wikilink: [[{target}]]")

        if is_concept:
            words = len(text.split())
            if words < MIN_CONCEPT_WORDS:
                errors.append(f"[{rel}] Too short ({words} words < {MIN_CONCEPT_WORDS}).")
            elif words > MAX_CONCEPT_WORDS_FAIL:
                errors.append(f"[{rel}] Too long ({words} words > {MAX_CONCEPT_WORDS_FAIL}).")
            elif words > MAX_CONCEPT_WORDS_WARN:
                warnings.append(f"[{rel}] Slightly over target ({words} words > {MAX_CONCEPT_WORDS_WARN}).")

            if "Related:" not in text:
                errors.append(f"[{rel}] Missing 'Related:' line.")
            if "Sources:" not in text:
                errors.append(f"[{rel}] Missing 'Sources:' line.")
        else:
            if "## Concept Index" not in text:
                warnings.append(f"[{rel}] Summary note missing '## Concept Index' section.")

    print(f"Checked {len(md_files)} markdown file(s) in AI/.")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        print(f"FAILED with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1

    print(f"PASSED with 0 errors and {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(check_notes())
