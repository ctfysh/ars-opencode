---
description: "ARS Router — auto-routes your intent to the correct ARS sub-skill."
---
# ars-meta

ARS Router — auto-routes your intent to the correct ARS sub-skill.

## Execution

```
skill(name="ars-meta")
```

```text
task(
  category="ultrabrain",
  load_skills=["ars-meta"],
  prompt="The user invoked /ars-meta. Analyze their intent and route to the appropriate ARS sub-skill: ars-pipeline (full pipeline), ars-deep-research (literature/research), ars-academic-paper (writing/formatting), or ars-reviewer (peer review)."
)
```
