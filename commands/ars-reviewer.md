---
description: "Academic Paper Reviewer — multi-perspective peer review."
---
# ars-reviewer

Academic Paper Reviewer — multi-perspective peer review.

## Execution

```
skill(name="ars-reviewer")
```

```text
task(
  category="ultrabrain",
  load_skills=["ars-reviewer"],
  prompt="The user invoked /ars-reviewer. Ask which mode they want: full (EIC + R1/R2/R3 + Devil's Advocate), quick (rapid assessment), guided (Socratic improvement), methodology-focus, re-review, or calibration. Then dispatch accordingly."
)
```
