---
description: "Convert a paper between LaTeX, DOCX, PDF, or Markdown, and convert citation styles between major formats."
---
# ars-format-convert

Convert a paper between LaTeX, DOCX (via Pandoc), PDF, or Markdown, and convert citation styles between major formats. Fidelity spectrum, low oversight.

Mode reference: `MODE_REGISTRY.md` § academic-paper.
Skill entry: `academic-paper/SKILL.md`.

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="quick",
  load_skills=["ars-academic-paper", "nature-citation"],
  prompt="Run academic-paper format-convert mode. Convert the paper or citations to the requested format..."
)
```
