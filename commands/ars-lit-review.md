---
description: "Conduct a literature review on a topic."
---
# ars-lit-review

Conduct a literature review on a topic. Stay in the selected literature-review mode and do not reopen the choice of workflow (#921): if the papers or sources the request refers to are missing, ask the user for them or offer to search for them within this mode. When the mode's review-form note says to show a form and wait, do so; if the author skips it, continue in this mode.

## Execution

```
skill(name="ars-deep-research")
```

```text
task(
  category="deep",
  load_skills=["ars-deep-research", "nature-academic-search", "nature-writing"],
  prompt="Run deep-research lit-review mode. Conduct a literature review on the specified topic..."
)
```
