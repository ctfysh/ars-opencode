---
name: ars-reviewer
description: Academic Paper Reviewer — multi-perspective peer review with 0-100 rubrics
version: 1.10.0 (upstream)
status: active
data_access_level: verified_only
task_type: open-ended
related_skills:
  - ars-academic-paper
  - ars-pipeline
modes:
  - name: full
    category: ultrabrain
    description: EIC + R1/R2/R3 + Devil's Advocate multi-perspective review
  - name: quick
    category: deep
    description: Rapid assessment
  - name: guided
    category: deep
    description: Socratic improvement guidance
  - name: methodology-focus
    category: deep
    description: Methodology-focused review
  - name: re-review
    category: ultrabrain
    description: Verify revisions
  - name: calibration
    category: ultrabrain
    description: Calibrate against gold set
triggers:
  - "review this paper"
  - "peer review"
  - "re-review"
  - "calibrate"
  - "methodology review"
---

# ars-reviewer

OpenCode ported skill: Academic Paper Reviewer — multi-perspective peer review.

**Based on:** `academic-paper-reviewer/SKILL.md` from upstream v3.12.1
**Version:** 1.10.0 (upstream)
**Status:** active
**Data access level:** verified_only
**Task type:** open-ended
**Related skills:** ars-academic-paper, ars-pipeline

## Modes

| Mode | Category | Description |
|---|---|---|
| full | ultrabrain | EIC + R1/R2/R3 + Devil's Advocate |
| quick | deep | Rapid assessment |
| guided | deep | Socratic improvement guidance |
| methodology-focus | deep | Methodology-focused review |
| re-review | ultrabrain | Verify revisions |
| calibration | ultrabrain | Calibrate against gold set |

## Trigger Keywords

- Review: "review this paper", "peer review", "review manuscript"
- Re-review: "re-review", "verify revisions", "check revision"
- Calibration: "calibrate", "gold set"
- Guided: "how to improve", "guide me to improve"
- Methodology: "check methodology", "methodology review"

## Dispatch

### Full Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-reviewer"],
  prompt="Run academic-paper-reviewer full mode. Assemble the review panel..."
)
```

### Quick Mode
```text
task(
  category="deep",
  load_skills=["ars-reviewer"],
  prompt="Run academic-paper-reviewer quick mode. Provide a rapid assessment..."
)
```

### Calibration Mode
```text
task(
  category="ultrabrain",
  load_skills=["ars-reviewer"],
  prompt="Run academic-paper-reviewer calibration mode. Calibrate against the user's gold set..."
)
```

## Key References

- `academic-paper-reviewer/agents/` — 7 agent prompts
- `academic-paper-reviewer/references/` — Journal lists, review rubrics
- `shared/handoff_schemas.md` — Cross-skill data contracts

## Scoring

| Score | Decision |
|---|---|
| ≥80 | Accept |
| 65-79 | Minor Revision |
| 50-64 | Major Revision |
| <50 | Reject |
