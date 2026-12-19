---
description: "Revision-coach: peer-review roadmap, or source-accounted research-ethics-review response skeleton."
---
# ars-revision-coach

Trigger the `academic-paper` skill in `revision-coach` mode. Ordinary reviewer comments produce a Revision Roadmap plus Response Letter skeleton without writing the revision. If the user says, or the pasted text shows, that the comments may come from a research ethics or human-subjects protection review (for example, from a research ethics committee or an institutional review board (IRB)), load the protocol of the #668 committee-correspondence variant (`committee_correspondence_protocol.md`). The Activation gate in `committee_correspondence_protocol.md` decides which comments this variant covers and what to quote from the user before taking it; comments that the gate excludes take normal `revision-coach` (#907). On the variant, preserve the UTF-8 source, emit the separate concern tracker and placeholder response skeleton, and run its deterministic completeness checker. Never infer committee authority from tone, and never emit priority, severity, determination, or Schema 11 on that branch. Runs on the inherited session model — the v3.7.0 `opus` frontmatter floor was retired in the 2026-06 harness pass so a stronger session model is never silently downgraded.

## Execution

```
skill(name="ars-academic-paper")
```

```text
task(
  category="ultrabrain",
  load_skills=["ars-academic-paper", "ars-reviewer"],
  prompt="Run academic-paper revision-coach mode. Parse the reviewer comments into a structured revision roadmap. Identify required changes, optional improvements, and generate a response-to-reviewers skeleton..."
)
```
