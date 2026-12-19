---
name: ars-sr-screener
description: SR Screener — protocol-driven study screening for systematic, scoping and rapid reviews
version: 1.0.0 (upstream)
status: active
data_access_level: raw
task_type: open-ended
related_skills:
  - ars-deep-research
  - ars-academic-paper
  - ars-pipeline
modes:
  - name: protocol
    category: ultrabrain
    description: Proposal/PROSPERO protocol → confirmed eligibility rules (screening_protocol.md + screening_config.json)
  - name: quick
    category: deep
    description: Single-reviewer triage decision table for up to ~30 records
  - name: pilot
    category: ultrabrain
    description: Calibration run (seed studies, agreement, conflicts) before any full run
  - name: ta-screen
    category: ultrabrain
    description: Dual-review title/abstract screening at any scale (RIS groups, PRISMA counts, methods draft)
  - name: ft-screen
    category: ultrabrain
    description: Full-text eligibility decisions with one reason per exclusion (page and section)
  - name: adjudicate
    category: deep
    description: Advisory third-reviewer suggestions for a human screening set's conflicts (Rayyan/Covidence)
  - name: audit
    category: deep
    description: Double-check a set of exclusions (advisory)
  - name: report
    category: deep
    description: PRISMA 2020 counts, methods draft, RIS exports, literature_corpus[] handoff
triggers:
  - "screen these papers"
  - "title/abstract screening"
  - "full-text screening"
  - "screening conflicts"
  - "inclusion criteria"
  - "PRISMA flow"
---

# ars-sr-screener

OpenCode ported skill: SR Screener — protocol-driven study screening for systematic, scoping and rapid reviews. Turns a proposal or PROSPERO protocol into confirmed eligibility rules, then screens titles/abstracts and full texts with two blinded AI reviewers and a third-reviewer adjudicator: ordered exclusion codes, no silent defaults, resumable batch runs, QC (seed studies, near-miss rechecks, kappa and PABAK), PRISMA 2020 counts, EndNote/Zotero RIS groups, an Excel log, a methods draft and a `literature_corpus[]` handoff to academic-paper.

**Based on:** `sr-screener/SKILL.md` from upstream v3.24.6
**Version:** 1.0.0 (upstream)
**Status:** active
**Related skills:** ars-deep-research, ars-academic-paper

## Modes

| Mode | Category | Description |
|---|---|---|
| protocol | ultrabrain | Proposal → confirmed eligibility rules (Very High oversight) |
| quick | deep | Single-reviewer triage decision table, ~30 records max |
| pilot | ultrabrain | Calibration run before any full run |
| ta-screen | ultrabrain | Dual-review title/abstract screening |
| ft-screen | ultrabrain | Full-text eligibility decisions |
| adjudicate | deep | Advisory conflict adjudication for a human screening set |
| audit | deep | Advisory exclusion double-check |
| report | deep | PRISMA counts, methods draft, RIS exports, handoff |

Mode selection: no confirmed protocol yet → `protocol`. A few pasted abstracts → `quick`. Otherwise `pilot`, then `ta-screen`, then `ft-screen`.

## Does NOT Trigger

| Scenario | Use instead |
|---|---|
| Formulating the question, search strategy or PROSPERO protocol | `ars-deep-research` (`systematic-review` mode) |
| Running a whole systematic review (search, synthesis, report) | `ars-deep-research` (`systematic-review` mode) |
| Risk of bias, GRADE, meta-analysis | `ars-deep-research` |
| Writing the review manuscript | `ars-academic-paper` (feed it this skill's handoff files) |

## Dispatch

### Protocol Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener protocol mode. Turn the proposal into confirmed eligibility rules; produce screening_protocol.md + screening_config.json and get the user's confirmation..."
)
```

### Quick Mode
```text
task(
  category="deep",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener quick mode. Single-reviewer triage of the pasted records; label the output as single-reviewer triage..."
)
```

### Pilot Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener pilot mode. Calibrate with seed studies, report agreement and conflicts, agree protocol clarifications..."
)
```

### TA-Screen Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener ta-screen mode. Dual blinded reviewers screen titles/abstracts; ordered exclusion codes; produce screening log, RIS groups, PRISMA counts and methods draft..."
)
```

### FT-Screen Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener ft-screen mode. Full-text eligibility decisions with one reason per exclusion (page and section)..."
)
```

### Adjudicate / Audit / Report Modes
```text
task(
  category="deep",
  load_skills=["ars-sr-screener"],
  prompt="Run sr-screener <adjudicate|audit|report> mode. <advisory conflict suggestions | exclusion double-check | PRISMA counts + methods draft + RIS exports + literature_corpus handoff>..."
)
```

## Key References

- `sr-screener/agents/` — 4 agent prompts (protocol_architect, screening_reviewer, qc_auditor, reporter)
- `sr-screener/references/` — decision rules, QC, orchestration, failure paths, reporting/handoff
- `sr-screener/scripts/` — deterministic pipeline scripts (prepare_records, build_outputs, merge_decisions, …)
- `sr-screener/templates/` — screening_config template + reviewer prompts
- `MODE_REGISTRY.md` § sr-screener — mode reference

## Notes (OpenCode port)

- The upstream skill describes Claude Code subagent dispatch (`screening-reviewer-agent`). In OpenCode, dispatch the reviewer roles via `task()` with `load_skills=["ars-sr-screener"]`; keep reviewers blinded to each other's decisions.
- Reviewer models come from `screening_config.json` `models` (user-set per role, confirmed at the cost check before every fan-out); `ARS_MODEL_TIERING` does not override them.