# Upstream Sync Protocol

**Source:** `Imbad0202/academic-research-skills`
Current base: v3.24.6

## Overview

The OpenCode distribution tracks upstream ARS releases. Sync is script-driven:
`scripts/sync-from-upstream.py` detects the newest upstream tag, diffs it
against the recorded base, applies only the auto-accept path set, re-applies
the OpenCode transformations, and runs the OC verification gate before
recording the new base.

The OpenCode port is **not** a byte-identical tag mirror: it carries local
edits (SKILL frontmatter, `commands/`, `.opencode/CLAUDE.md`, `hooks/`,
READMEs). Those surfaces are classified **manual-review** and are never
overwritten by the script.

## Prerequisites

- Network access to `github.com` (the script queries upstream tags directly;
  no `upstream` git remote is required).
- A gate-capable Python: **≥3.11** (the test suite uses `datetime.UTC`) with
  `yaml`, `ruamel.yaml`, `jsonschema`, `pytest`, `rfc3339-validator`.
  The script probes `/Users/tiger/mamba/envs/renv/bin/python3` and
  `/usr/bin/python3` in order; override with `--python`.

## Process

### 1. Detect and plan (no changes)

```bash
python3 scripts/sync-from-upstream.py
```

Prints the current base, the latest upstream tag, and the diff classification.
Exit 0 with "up to date" when no newer tag exists.

### 2. Apply auto-accept paths and verify

```bash
python3 scripts/sync-from-upstream.py --apply
```

This:

1. Fetches the base and new upstream tags into `refs/tags/sync-*` (never
   touches the repo's local tag namespace).
2. Diffs `base..new`, drops deletions. Auto-accept paths are taken verbatim
   even when the port does not carry them yet (new upstream scripts,
   contracts, fixtures); brand-new upstream-only files outside the
   auto-accept set stay out unless they match a manual marker.
3. Classifies every changed path:
   - **auto-accept** (taken verbatim): `scripts/`, `shared/`,
     `*/agents/`, `*/references/`, `tests/fixtures/`, `docs/design/`,
     `MODE_REGISTRY.md`
   - **manual-review** (reported, never overwritten): `*SKILL.md`,
     `commands/`, `.opencode/CLAUDE.md`, `hooks/`, READMEs, CHANGELOG,
     `evals/`, `agents/` (plugin shims), `docs/ARCHITECTURE.md`, `docs/SETUP*`
4. Checks out the auto-accept paths from the new tag.
5. Re-applies `scripts/transform-opencode.sh` (WebSearch→websearch,
   WebFetch→webfetch, strips `model:` frontmatter, Agent tool→task()).
6. Runs the verification gate — the same 18-module unittest set the OC
   spec-consistency gate runs (~598 tests), then
   `scripts/check_opencode_plugin.py`.
7. Only after the gate passes, rewrites `Current base:` in this file.

The script stops (exit 1) if the gate fails, leaving the working tree
modified but the base version unrecorded — inspect and fix before retrying.

### 3. Manual review

Review the manual set the apply run printed. Common follow-ups after an
upstream bump:

- **SKILL.md files** — re-apply any OpenCode frontmatter conventions
  (`metadata`, `data_access_level`, `task_type`).
- **`commands/`** — add `/ars-*` commands for new modes
  (see `MODE_REGISTRY.md`); run the command-frontmatter lint.
- **`.opencode/CLAUDE.md`** — update routing rules for new agents/modes.
- **`hooks/`** — mirror new hook scripts; `scripts/check_opencode_plugin.py`
  validates the announce list.
- **READMEs / CHANGELOG** — port the new release notes.

### 4. Commit and PR

```bash
git add -A
git commit -m "sync: upstream vX.Y.Z + port N commands + version bump"
git push origin <sync-branch>
```

## Verification gate (reference)

The 18 unittest modules mirrored from `.github/workflows/spec-consistency.yml`:

```
scripts.test_contamination_signals
scripts.test_migrate_literature_corpus_to_v3_7_3
scripts.test_semantic_scholar_client
scripts.test_check_compliance_report
scripts.test_validate_compliance_fixtures
scripts.test_check_sprint_contract
scripts.test_check_policy_anchor_table
scripts.test_check_policy_anchor_protocol
scripts.test_policy_anchor_disclosure
scripts.test_claim_audit_schema
scripts.test_claim_audit_pipeline
scripts.test_uncited_assertion
scripts.test_claim_intent_manifest
scripts.test_claim_audit_finalizer
scripts.test_e2e_claim_audit
scripts.test_claim_audit_calibration
scripts.test_audit_schemas
scripts.test__next_verified_at_ms
```

Manual equivalent:

```bash
<gate-python> -m unittest scripts.test_contamination_signals ... # full list above
<gate-python> scripts/check_opencode_plugin.py
```

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `no gate-capable Python found` | Install deps into a py≥3.11 env, then `--python /path/to/python3` |
| `cannot reach upstream` | Network blocked; check proxy / `git ls-remote` manually |
| Gate fails after apply | Working tree has the upstream content but something else regressed; fix, do not hand-edit the gate list |
| Manual files listed unexpectedly | File matched no auto-accept prefix — conservative default; review and either port it or accept the report |
