---
name: ars-meta
description: Auto-routes user intent to the correct ARS sub-skill (full pipeline, research, writing, review, or screening)
status: active
triggers:
  - "write a research paper"
  - "full pipeline"
  - "start research"
  - "research topic"
  - "literature review"
  - "find papers"
  - "write paper"
  - "draft manuscript"
  - "review paper"
  - "peer review"
  - "quick brief"
  - "fact check"
  - "screen these papers"
  - "title/abstract screening"
  - "PRISMA flow"
---

# ars-meta: ARS Router Skill

Auto-routes user intent to the correct ARS sub-skill.

## Trigger Keywords

- Full pipeline: "write a research paper", "full pipeline", "start research", "complete paper"
- Deep research: "research topic", "literature review", "find papers", "search literature", "systematic review"
- Academic paper: "write paper", "draft manuscript", "outline paper", "format citations", "write abstract"
- Review: "review paper", "peer review", "review manuscript", "reviewer comments"
- Quick: "quick brief", "fact check", "citation check", "check references"
- Screening: "screen these papers", "title/abstract screening", "full-text screening", "screening conflicts", "inclusion criteria", "PRISMA flow"

## Dispatch Logic

| User Intent | Load Skill |
|---|---|
| Full pipeline | `skill(name="ars-pipeline")` |
| Literature / research | `skill(name="ars-deep-research")` |
| Writing / formatting | `skill(name="ars-academic-paper")` |
| Peer review | `skill(name="ars-reviewer")` |
| Study screening (systematic/scoping/rapid reviews) | `skill(name="ars-sr-screener")` |
| Quick / specific | Direct to sub-skill quick mode |

Boundary: formulating the question, search strategy, risk of bias, GRADE, or meta-analysis belongs to `ars-deep-research` (`systematic-review` mode), not screening; screening eligibility decisions belong to `ars-sr-screener`.

## Fallback

When intent is ambiguous, route to `ars-pipeline` — the orchestrator will guide the user through sub-skill selection.
