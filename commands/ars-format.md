---
description: "Convert citations between formats (APA, Chicago, MLA, IEEE, Vancouver)."
---
# ars-format

Convert citations between formats (APA, Chicago, MLA, IEEE, Vancouver).

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="quick",
  load_skills=["ars-academic-paper", "nature-citation"],
  prompt="Run academic-paper format-convert mode. Convert the citations to the requested format..."
)
```
