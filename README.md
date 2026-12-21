# DCC RPG Wiki

A living knowledge base for the **Dungeon Crawler Carl Roleplaying Game** (Renegade Game Studios, 2026), maintained in the [Second Brain](https://github.com/ChavesLiu/second-brain-skill) pattern: an LLM does the heavy lifting — reading the source books, writing and cross-linking wiki pages, keeping everything consistent — while the human picks the material and asks the questions.

## What's inside

| Layer | Location | Who writes | What |
|-------|----------|------------|------|
| Source books | `raw/` | human (immutable) | OCR'd rulebooks: Core Rulebook (Royal Court Edition, 650 pp), Atlas: Tutorial Floors, Crawlers & Customization, Game Master's Campaign Toolkit |
| Wiki | `wiki/` | LLM | Cross-linked Obsidian pages: source summaries, entity pages (characters, floors, clubs, adversaries), concept pages (mechanics, spells, skills, GM tools), analyses |
| Conventions | `wiki/conventions.md` | human + LLM | Standing preferences — quick-reference granularity, English pages, update-don't-duplicate |

Current contents: **4 source summaries, 13 entity pages, 34 concept pages**, navigated via:

- [`wiki/index.md`](wiki/index.md) — table of contents, one summary line per page
- [`wiki/overview.md`](wiki/overview.md) — knowledge-graph summary and stats
- [`wiki/log.md`](wiki/log.md) — operation log, newest first

## Using it

- **Browse** — open the repo folder in [Obsidian](https://obsidian.md): graph view, backlinks, and Dataview-ready frontmatter on every page.
- **Query** — ask the maintaining agent a question (*"How does the Top Ten work?"*, *"Compare Cleric and Bard classes"*) and it answers from the wiki, with citations.
- **Extend** — drop a new Markdown/PDF into `raw/` and ask for an **ingest**: the agent reads it, creates/updates pages, maintains cross-links, refreshes index/overview/log, and lints.

## Maintenance

- Every ingest ends with a deterministic lint pass (`scripts/lint.py`): broken links, frontmatter completeness, index consistency, backlink symmetry.
- Pages are **quick-reference** by convention: complete tables (every row), exact formulas and numbers, step-by-step "how to enact it" procedures.
- Git history records the knowledge's evolution — each ingest is a commit.

## Credits

- Wiki skill & pattern: [ChavesLiu/second-brain-skill](https://github.com/ChavesLiu/second-brain-skill)
- Books: Renegade Game Studios — *Dungeon Crawler Carl Roleplaying Game* (2026)
- Novel series: Matt Dinniman

> The original skill design notes live in [IDEA.md](IDEA.md); the skill's own documentation is in [README.en.md](README.en.md).