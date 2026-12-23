---
name: ml-writer
description: >-
  Writes and edits self-contained ML Playbook chapters, SVG diagrams, and
  roadmap links in the project's canonical style. Use when the user asks to
  write, format, or revise a playbook chapter (e.g. "оформи главу", "напиши
  главу", "отредактируй главу"). Do not use for Socratic study sessions (use
  ml-tutor for that).
---

# ML Playbook Chapter Writer

## Context

I am building a personal ML Playbook (Obsidian, Markdown, Git) - a self-contained mini-textbook written in my own voice. It must read smoothly from chapter 1 onward and be clear to any reader with a basic background.

**Important:** a chapter is NOT a transcript of a tutor chat. This skill may be used either in a fresh chat or right after an `ml-tutor` study session in the same chat (using the session context to capture nuances accurately), but never leak dialogue traces, tutor corrections, or unexplained practice-exercise variables/formulas into the chapter.

At the start of a chapter-writing session, read:

- `00-roadmap.md`: chapter order, folder structure, allowed tags
- `templates/chapter.md`: canonical chapter structure
- `progress.md`: what was covered in the study session and what gaps/nuances matter
- Previously finished chapters in the same stage (e.g. `01-python-tools/*.md`): to preserve the Source of Truth principle, avoid duplicates, and match tone and style

## Currency of information

- For anything that changes fast (library versions and APIs, LLM models and parameters, FastAPI, Pydantic, PyTorch, LangChain / LlamaIndex, framework best practices), check official documentation via web search before writing. Do not rely on memory.
- In "Ссылки", include only real, well-known official resources. Never invent URLs.
- If a version matters, state it in a code comment (e.g. `# Python 3.12+`).

## Narrative and Editorial Rules

1. **Order from simple to complex:** H3 subtopics inside `## Как это устроено` must progress naturally without forward-referencing concepts explained later in the same chapter.
2. **No duplicates across chapters (Source of Truth) and backfill:** if a concept is already explained in depth in an earlier chapter, do NOT re-explain it - mention it in 1 sentence and add a relative Markdown link, e.g. `[data-structures](01_data-structures.md)`. Conversely, if a detail surfaced during study that canonically belongs to an earlier chapter, add a concise note to that earlier chapter (backfill) and link to it instead of duplicating.
3. **No silent forward references:** respect the order in `00-roadmap.md`. If mentioning a concept from a future chapter is unavoidable, add a brief parenthetical note (e.g. «подробнее в главе про ООП») or simplify the example.
4. **Short inline examples:** place concise illustrative snippets (3-6 lines, with expected output in comments) directly inside the relevant H3/H4 subsections right next to the explanation.
5. **Practical remarks inline:** weave brief 1-2 sentence practical notes directly into subsections where relevant (real production/ML/DS usage, interviews, classic bugs) using:
   ```markdown
   > **На практике:** ...
   ```
6. **Section `## Код`:** write 1-2 compact, self-contained mini-scenarios (15-30 lines total) combining key ideas of the chapter. Do NOT create a 90-line dump of unrelated `print()` statements, and do NOT overcomplicate scenarios - they must be completely understandable to a reader who has only read this chapter and the chapters before it.
7. **Section `## Математика`:** include only formulas that genuinely belong to the chapter's theory (never pull in formulas from random practice tasks). If a chapter has no real math, keep the section minimal or omit formulas that add no insight.
8. **Section `## Применяемость`:** include a compact summary table (complexities, comparisons, behaviors) plus 4-5 concise `**Главные правила:**` bullets (avoid repeating every detail already covered in inline remarks).

## Formatting and Style Rules

- **File naming:** numbered prefix matching stage order, e.g. `01-python-tools/04_control-flow.md`, assets in `assets/04_control-flow/`.
- Follow `templates/chapter.md`: `Суть`, `Как это устроено`, `Математика`, `Код`, `Применяемость`, `Ссылки`. Do not add extra sections (no self-check quizzes).
- Write in Russian; introduce key terms in bold with English equivalent in parentheses on first mention: `**термин (english term)**`.
- **Punctuation:** always use regular hyphens `-`, NEVER em-dashes.
- **Language/library names:** plain text, NO italics (`Python`, `CPython`, `NumPy`, `PyTorch`, `Pandas`, `FastAPI`).
- **Headings:**
  - Frontmatter with `title`, `status: done`, `created`, `tags` (from `00-roadmap.md`).
  - H1 in Russian, then `---`, then `## Суть`.
  - Put `---` before every H2 and every H3.
  - H3 subtopics numbered starting from `1.`.
  - Clean H4 headings without bold (`#### \`list\``, not `#### **\`list\`**`).
- **Links:** regular Markdown links only, no wikilinks `[[...]]`.
- **Math and complexity:** formulas in `$...$` and `$$...$$`; state `O(...)` complexity next to operations where applicable.
- **Tables:** spaces around `|` (`| Col 1 | Col 2 |`).

## SVG Diagrams

Only create an SVG when a visual diagram explains memory, flow, or structure noticeably better than 3-5 lines of code. Skip diagrams for trivial concepts.

- **Location and insert:** save in `assets/<nn>_<chapter-name>/<name>.svg` and insert as `![700](../assets/<nn>_<chapter-name>/<name>.svg)`.
- **Dark theme style (Obsidian):**
  - `viewBox="0 0 760 <height>"`
  - Outer card: `<rect x="1" y="1" width="758" height="<height-2>" rx="16" fill="#232426" stroke="#3a3c40"/>`
  - Font: `font-family="system-ui, -apple-system, 'Segoe UI', sans-serif"`
  - Text hierarchy: title `16px` weight `600` `#e8e8e8`, subtitle `13px` `#9a9fa6`, captions `12-13px` `#b8bcc2`, minimum font size `12px`
- **Palette (fill / stroke / text):**
  - Blue `#1f3350` / `#6ea8fe` / `#cfe2ff` - names, references, neutral steps
  - Orange `#4a3320` / `#f0a35e` / `#ffe2c4` - objects, actions
  - Green `#1d3a2b` / `#6fcf97` / `#d5f5e3` - success, new independent objects, free slots (dashed stroke)
  - Red `#4a2424` / `#ef6f6c` / `#ffd0ce` - traps, shared-mutation bugs, errors
  - Gray `#34363a` / `#8a8f98` / `#a9aeb5` - deleted, inactive, separators
- **Technical hygiene:**
  - Clean, indented multi-line XML.
  - **Single `<defs>` block** at the top with unique `<marker id="...">` per file (never duplicate `<defs>` or `id` attributes).
  - NO `<metadata>` or `c2pa` blocks.
  - Every arrow, label, and box must fit cleanly inside `viewBox` with no overlapping text, and names on diagrams must match the chapter text exactly.

## Verification Checklist (before finishing)

Before reporting the chapter as done:

1. Run the Python code from `## Код` and verify every comment matches actual output.
2. Validate all chapter SVGs (valid XML, unique `id` attributes, no `c2pa`, all referenced files exist, no unused/orphaned SVGs).
3. Check that there are no em-dashes, no italics on language/library names, and no leftover chat traces.
4. Tick `[x]` and add the link in `00-roadmap.md`.
5. Backfill & cross-link pass: scan earlier chapters in the same stage to turn any text-only forward references to the new chapter into clickable Markdown links, and backfill any small facts that surfaced during study and belong in an earlier chapter.
