# ARS Session Init

Academic Research Skills (ARS) for OpenCode — ported from Imbad0202/academic-research-skills v3.14.0.

## Available Commands

### Full Pipeline
- `/ars-full` — Complete research-to-publication pipeline

### Deep Research
- `/ars-deep-research` — Browse research modes
- `/ars-lit-review` — Literature review
- `/ars-fact-check` — Claim verification
- `/ars-socratic` — Socratic guided research
- `/ars-systematic-review` — PRISMA systematic review
- `/ars-3w` — WHY/HOW/WHAT paper comparison

### Academic Paper
- `/ars-academic-paper` — Browse writing modes
- `/ars-plan` — Socratic guided paper planning
- `/ars-revision` — Paper revision with R&R
- `/ars-revision-coach` — Parse reviewer comments
- `/ars-rebuttal-audit` — Audit rebuttal draft
- `/ars-abstract` — Bilingual abstract writing
- `/ars-disclosure` — AI-usage disclosure
- `/ars-format` — Format conversion

### Peer Review
- `/ars-reviewer` — Browse review modes
- `/ars-review` — Full peer review
- `/ars-calibrate` — Reviewer calibration

### Meta
- `/ars-meta` — Auto-route intent to correct skill

### Utilities
- `/ars-cache-invalidate` — Clear verification cache
- `/ars-mark-read` — Mark source as read
- `/ars-unmark-read` — Mark source as unread

## Token Budget Guidance

- **Quick modes** (format, citation-check, disclosure): ~10K tokens
- **Deep modes** (plan, review, abstract, fact-check): ~50K tokens
- **Ultrabrain modes** (full pipeline, socratic, systematic-review): ~100K+ tokens

## Start

Use `skill(name="ars-meta")` for auto-routing, or invoke any `/ars-*` command directly.
