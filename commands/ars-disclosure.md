---
description: "Generate AI disclosure statements for specific venues (NeurIPS, Nature, ICLR, etc.)."
---
# ars-disclosure

Generate AI disclosure statements for specific venues (NeurIPS, Nature, ICLR, etc.).

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="deep",
  load_skills=["ars-academic-paper"],
  prompt="Run academic-paper disclosure mode. Generate an AI disclosure statement for the specified venue..."
)
```
