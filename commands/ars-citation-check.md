---
description: "Produce a citation error report (missing references, mismatched in-text citations, format errors)."
---
# ars-citation-check

Produce a citation error report (missing references, mismatched in-text citations, format errors). Fidelity spectrum, low oversight.

Mode reference: `MODE_REGISTRY.md` § academic-paper.
Skill entry: `academic-paper/SKILL.md`.

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="deep",
  load_skills=["ars-academic-paper", "nature-citation"],
  prompt="Run academic-paper citation-check mode. Check the citations in the provided paper for missing references, mismatched in-text citations, and format errors..."
)
```
