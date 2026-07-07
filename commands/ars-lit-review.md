---
description: "Conduct a literature review on a topic."
---
# ars-lit-review

Conduct a literature review on a topic.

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
