---
description: "SR Screener — protocol-driven study screening for systematic, scoping and rapid reviews (8 modes)."
---
# ars-sr-screener

SR Screener — protocol-driven study screening: confirmed eligibility rules, dual blinded reviewers, ordered exclusion codes, QC, PRISMA 2020 counts, RIS exports, and a `literature_corpus[]` handoff to academic-paper.

## Execution

```
skill(name="ars-sr-screener")
```

```text
task(
  category="deep",
  load_skills=["ars-sr-screener"],
  prompt="The user invoked /ars-sr-screener. Ask which mode they want: protocol (proposal/PROSPERO → confirmed eligibility rules), quick (single-reviewer triage, ~30 records max), pilot (calibration run before any full run), ta-screen (dual-review title/abstract screening), ft-screen (full-text eligibility), adjudicate (advisory conflict resolution for a human screening set), audit (advisory exclusion double-check), or report (PRISMA counts + methods draft + RIS exports + handoff). Route by situation: no confirmed protocol yet → protocol; a few pasted abstracts → quick; otherwise pilot → ta-screen → ft-screen. Then dispatch per the skill's Dispatch section."
)
```