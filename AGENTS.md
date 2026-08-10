# ARS Knowledge Base

**Generated:** 2026-05-21
**Commit:** 2236bed
**Branch:** main

## Overview

Production-grade Claude Code plugin for academic research. 4 skills (deep-research, academic-paper, academic-paper-reviewer, academic-pipeline) + cross-skill contracts + CLAUDE.md routing. Markdown-as-code — agents are `.md` prompts, logic is Python scripts.

## Structure

```
root/
├── academic-paper/         # 12 agents, 10 modes (writing)
├── deep-research/          # 14 agents, 7 modes (research)
├── academic-paper-reviewer/# 7 agents, 6 modes (peer review)
├── academic-pipeline/      # 5 agents, 10-stage orchestrator
├── shared/                 # Cross-skill contracts, schemas, protocols
├── scripts/                # Python infra: linters, tests, API clients
├── commands/               # 13 /ars-* slash commands
├── agents/                 # 3 plugin agent symlinks
├── hooks/                  # SessionStart announce hook
├── docs/                   # ARCHITECTURE, SETUP, PERFORMANCE, design specs
├── tests/fixtures/         # Test fixture data only
├── .claude-plugin/         # Plugin manifest + marketplace
├── .github/workflows/      # 9 CI workflows
└── .claude/CLAUDE.md       # Master routing + conventions (read this first)
```

## WHERE TO LOOK

| Task | Location | Notes |
|------|----------|-------|
| **Skill routing/triggers** | `.claude/CLAUDE.md` | Routing Rules 1-5, 4-step classification |
| **Full pipeline flow** | `docs/ARCHITECTURE.md` | Stage matrix, agent roster, quality gates |
| **Skill definitions** | `*/SKILL.md` | Per-skill frontmatter, modes, triggers |
| **Agent prompts** | `*/agents/*.md` | Per-agent instructions with version blocks |
| **Cross-skill contracts** | `shared/handoff_schemas.md` | 13 schemas (S1-S13), data contracts |
| **JSON Schemas** | `shared/contracts/` | Sprint contracts, passport, audit |
| **CI linters** | `scripts/check_*.py` | Custom Python lint scripts (30+) |
| **Tests** | `scripts/test_*.py` | Co-located with source modules |
| **Design specs** | `docs/design/YYYY-MM-DD-*.md` | Date-prefixed, 8 type suffixes |
| **Mode registry** | `MODE_REGISTRY.md` | All 25 modes across 4 skills |

## CONVENTIONS

- **No `__init__.py` anywhere.** Scripts use dual-path import pattern (`try: import X / except: from scripts import X`).
- **Tests co-located** in `scripts/test_*.py`, not `tests/`. Fixtures only in `tests/fixtures/`.
- **Custom linters, no off-shelf.** No flake8/ruff/mypy — all `check_*.py` scripts.
- **Version-anchored lint.** Each release adds `check_v<version>_<feature>.py` + tests.
- **Design docs:** rigid date-prefixed naming, 8 type suffixes, explicit "Out of scope" required.
- **Agent prompts:** YAML frontmatter + versioned H2 sections (`## vX.Y.Z Feature Name`).
- **All claims require citations.** Evidence hierarchy enforced (meta-analysis > RCT > cohort > case).
- **Plugin install:** Both `/plugin marketplace` and git clone + symlink are first-class.

## ANTI-PATTERNS

- Do NOT simulate audit steps (Pattern C3 — most heavily enforced across 15+ files)
- Do NOT read entry frontmatter — three-layer citation discipline (v3.6.7 partial inversion)
- Do NOT skip Stage 2.5 / 4.5 integrity gates (IRON RULE)
- Do NOT use `human_read_source` / `human_read_at` on corpus entries (schema FORBIDDEN)
- Do NOT use bare `p{0.25\linewidth}` in LaTeX templates
- Do NOT do HTML-to-PDF (PROHIBITED; use tectonic only)

## COMMANDS

```bash
# Tests
python3 -m pytest scripts/adapters/tests/ -v     # adapter tests
python3 scripts/run_ci_pytest_manifest.py          # CI-manifest test suite
python3 -m unittest scripts.test_check_spec_consistency -v  # single test

# Lints
python3 scripts/check_spec_consistency.py          # spec drift
python3 scripts/check_version_consistency.py       # version alignment
python3 scripts/check_v3_6_7_pattern_protection.py # agent prompt lint

# Dev deps
pip install -r requirements-dev.txt                # pyyaml, ruamel.yaml, jsonschema
```

## KEY FILES

| File | Lines | Role |
|------|-------|------|
| `.claude/CLAUDE.md` | 236 | Master routing + conventions |
| `shared/handoff_schemas.md` | 841 | 13 data contracts (S1-S13) |
| `shared/sprint_contract.schema.json` | 459 | Schema 13.1, 12 allOf branches |
| `scripts/check_audit_artifact_consistency.py` | 2313 | Largest lint script |
| `scripts/run_codex_audit.sh` | 1191 | Bash audit orchestration |
| `scripts/claim_audit_pipeline.py` | ~2000 | L3 claim-faithfulness audit |
| `.github/workflows/spec-consistency.yml` | 339 | Main CI (~30 steps) |
| `docs/ARCHITECTURE.md` | 368 | Pipeline reference |
