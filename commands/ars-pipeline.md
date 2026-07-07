---
description: "Academic Pipeline — 10-stage orchestrated research-to-publication workflow."
---
# ars-pipeline

Academic Pipeline — 10-stage orchestrated research-to-publication workflow.

## Execution

```
skill(name="ars-pipeline")
```

```text
task(
  category="ultrabrain",
  load_skills=["ars-pipeline"],
  prompt="The user invoked /ars-pipeline. Ask which mode they want: full (10-stage pipeline), mid-entry-review (enter at Stage 2.5), or mid-entry-revision (enter at Stage 4). Then dispatch accordingly."
)
```
