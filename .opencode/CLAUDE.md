# ARS-OpenCode Routing Reference

This document maps ARS skills, commands, and modes for OpenCode.

## Skills (6)

| Skill | File | Purpose |
|-------|------|---------|
| `ars-meta` | `skills/ars-meta/SKILL.md` | Auto-route user intent to sub-skill |
| `ars-deep-research` | `skills/ars-deep-research/SKILL.md` | Literature search, systematic review, fact-checking, Socratic dialogue |
| `ars-academic-paper` | `skills/ars-academic-paper/SKILL.md` | Paper writing, formatting, revision |
| `ars-reviewer` | `skills/ars-reviewer/SKILL.md` | Peer review, methodology review, calibration |
| `ars-pipeline` | `skills/ars-pipeline/SKILL.md` | 10-stage orchestrated research-to-publication workflow |
| `ars-sr-screener` | `skills/ars-sr-screener/SKILL.md` | Protocol-driven study screening for systematic/scoping/rapid reviews |

## Commands (27)

| Command | Dispatch | Category |
|---------|----------|----------|
| `/ars-full` | → `skill(name="ars-pipeline")` | ultrabrain |
| `/ars-plan` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-review` | → `skill(name="ars-reviewer")` | deep |
| `/ars-lit-review` | → `skill(name="ars-deep-research")` | deep |
| `/ars-socratic` | → `skill(name="ars-deep-research")` | ultrabrain |
| `/ars-systematic-review` | → `skill(name="ars-deep-research")` | ultrabrain |
| `/ars-fact-check` | → `skill(name="ars-deep-research")` | deep |
| `/ars-reviewer` | → `skill(name="ars-reviewer")` | ultrabrain |
| `/ars-revision` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-abstract` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-disclosure` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-format` | → `skill(name="ars-academic-paper")` | quick |
| `/ars-format-convert` | → `skill(name="ars-academic-paper")` | quick |
| `/ars-citation-check` | → `skill(name="ars-academic-paper")` | quick |
| `/ars-outline` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-calibrate` | → `skill(name="ars-reviewer")` | ultrabrain |
| `/ars-3w` | → `skill(name="ars-deep-research")` | deep |
| `/ars-academic-paper` | → `skill(name="ars-academic-paper")` | ultrabrain |
| `/ars-deep-research` | → `skill(name="ars-deep-research")` | ultrabrain |
| `/ars-pipeline` | → `skill(name="ars-pipeline")` | ultrabrain |
| `/ars-meta` | → `skill(name="ars-meta")` | ultrabrain |
| `/ars-revision-coach` | → `skill(name="ars-academic-paper")` | ultrabrain |
| `/ars-rebuttal-audit` | → `skill(name="ars-academic-paper")` | deep |
| `/ars-cache-invalidate` | → `python3 scripts/ars_cache_invalidate.py` | (script) |
| `/ars-mark-read` | → `python3 scripts/ars_mark_read.py` | (script) |
| `/ars-unmark-read` | → `python3 scripts/ars_unmark_read.py` | (script) |
| `/ars-sr-screener` | → `skill(name="ars-sr-screener")` | deep |

## Category Mapping (CC Model → OpenCode)

| CC Model | OpenCode Category | Used For |
|----------|-------------------|----------|
| `opus` | `ultrabrain` | Hard logic, multi-agent orchestration, full pipeline, revision-coach, socratic, systematic-review, reviewer, calibrate |
| `sonnet` | `deep` | Goal-oriented autonomous work: plan, review, abstract, disclosure, lit-review, fact-check, revision |
| `sonnet` (trivial) | `quick` | Simple mechanical tasks: format-convert, citation-check |

## Core Content Directories

Agent prompts, references, and scripts are in the same directories as upstream:
- `deep-research/agents/*.md` — 13 agent prompts
- `deep-research/references/*.md` — Reference materials
- `academic-paper/agents/*.md` — 12 agent prompts
- `academic-paper/references/*.md` — Reference materials
- `academic-paper-reviewer/agents/*.md` — 7 agent prompts
- `academic-paper-reviewer/references/*.md` — Reference materials
- `academic-pipeline/agents/*.md` — 5 agent prompts
- `academic-pipeline/references/*.md` — Reference materials
- `sr-screener/agents/*.md` — 4 agent prompts
- `sr-screener/references/*.md` — Reference materials
- `sr-screener/scripts/*.py` — Deterministic screening pipeline scripts
- `sr-screener/templates/*.json` — Screening config + reviewer prompts
- `shared/` — Cross-skill contracts, schemas, protocols
- `scripts/` — Python infrastructure

## See Also

- `MODE_REGISTRY.md` — All 35 modes across 5 skills
- `docs/ARCHITECTURE.md` — Full pipeline reference
- `skills/ars-meta/SKILL.md` — Auto-routing entry point
