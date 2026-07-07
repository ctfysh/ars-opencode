---
description: "Produce a detailed paper outline with evidence map, no full draft."
---
# ars-outline

Produce a detailed paper outline with evidence map, no full draft. Balanced spectrum, high oversight.

Mode reference: `MODE_REGISTRY.md` § academic-paper.
Skill entry: `academic-paper/SKILL.md`.

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="deep",
  load_skills=["ars-academic-paper", "nature-writing"],
  prompt="Run academic-paper outline-only mode. Produce a detailed paper outline with evidence map for the user's topic..."
)
```
