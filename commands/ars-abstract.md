---
description: "Write an abstract for a paper."
---
# ars-abstract

Write an abstract for a paper. Produces a bilingual abstract plus keywords. Abstract languages follow the run's declared `output_language_pair`, which is a per-run value defaulting to `zh-tw-en` (zh-TW + EN) — so an unconfigured run keeps the pre-#862 pairing.

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="deep",
  load_skills=["ars-academic-paper", "nature-writing"],
  prompt="Run academic-paper abstract-only mode. Write an abstract for the provided paper in the run's declared output_language_pair (default zh-TW + EN)..."
)
```
