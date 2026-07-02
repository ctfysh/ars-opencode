# Contributing to ARS for OpenCode

This is a **port** of [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills).
Upstream fixes and features take priority; this repository adapts them for the OpenCode platform.

## How to submit

1. **Upstream bugs / features** — open a PR against the upstream repo
2. **OpenCode port-specific issues** — open an issue or PR in this repo
3. **Sync review** — if upstream has a new release, follow `SYNC.md` to update

## Scope

Changes that modify upstream content (agent prompts, scripts, schemas, docs) should
be contributed upstream first. This repo accepts changes that are port-specific:
- Command definitions (`commands/*.md`)
- Configuration (`opencode.json`)
- Platform adaptation notes (CLAUDE.md, README)
- Installation/tooling

## Release checklist

This port follows upstream tags. For each new upstream release:

1. Run `python3 scripts/check_changelog_covers_merges.py` to verify the changelog
   covers every merge since the previous tag
2. Bump version references in README (badge), CLAUDE.md, and .qmd files
3. Update commands count in documentation if new commands were added
4. Commit with message `[SYNC] vX.Y.Z upstream merge`

## Changelog discipline

Every sync PR must reference the upstream PR/issue number (`#N`) in the changelog
entry. Exemptions: `chore`, `test`, `ci`, `build`, `docs(design)`, `docs(i18n)`.
