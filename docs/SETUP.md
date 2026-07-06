# ARS Setup

Prerequisites and optional setup for Academic Research Skills. If you only need Markdown output and the default pipeline, you can skip most of this — see "Minimum viable setup" below.

---

## Minimum viable setup

1. Install OpenCode (see below).
2. Export `ANTHROPIC_API_KEY`.
3. `opencode` in this repo (or any project that has ARS skills under `skills/ars-*/`).

That is enough for Markdown output + DOCX conversion instructions. Everything else in this document is optional.

---

## Install OpenCode

OpenCode is a CLI for agentic coding. Install via npm:

```bash
npm install -g @opencode/cli
```

Or download a prebuilt binary from the [GitHub releases](https://github.com/ctfysh/ars-opencode/releases).

Verify installation:

```bash
opencode --version
```

## Set up API key

Get an Anthropic API key at <https://console.anthropic.com/>.

```bash
export ANTHROPIC_API_KEY=sk-ant-xxxxx
```

Or set it in your shell profile (`~/.zshrc`, `~/.bashrc`, etc.).

## DOCX output (optional)

Direct `.docx` generation uses [Pandoc](https://pandoc.org/). If Pandoc is unavailable, the formatter falls back to Markdown + DOCX conversion instructions.

```bash
# macOS
brew install pandoc

# Linux (Debian/Ubuntu)
sudo apt-get install pandoc

# Windows — download from https://pandoc.org/installing.html
```

## LaTeX / PDF output (optional)

PDF output requires [tectonic](https://tectonic-typesetting.github.io/) and specific fonts. **This is optional** — Markdown output and DOCX conversion instructions work without any of this.

```bash
# macOS
brew install tectonic

# Linux (Debian/Ubuntu)
curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh

# Windows — download from https://tectonic-typesetting.github.io/en-US/install.html
```

**Required fonts** (for APA 7.0 CJK output):

- **Times New Roman** — usually pre-installed on macOS/Windows; on Linux install `ttf-mscorefonts-installer`
- **Source Han Serif TC VF** (思源宋體) — download from [Google Fonts](https://fonts.google.com/specimen/Noto+Serif+TC) or [Adobe GitHub](https://github.com/adobe-fonts/source-han-serif)
- **Courier New** — usually pre-installed

> If you only need Markdown output or DOCX conversion instructions, skip this entirely. Direct `.docx` generation requires Pandoc, and PDF generation requires `tectonic`.

---

## Material Passport `literature_corpus[]` adapters (v3.6.4+, optional)

If you maintain a curated literature corpus (Zotero, Obsidian, a folder of PDFs, etc.), you can pre-load it into a Material Passport so Phase 1 ARS agents read your library *before* searching external databases. This is opt-in and presence-based — when no corpus is supplied, ARS runs the external-DB-only flow unchanged.

Three reference Python adapters ship with v3.6.4 at `scripts/adapters/`:

```bash
# 1. Install adapter dependencies (PyYAML + jsonschema, already in requirements-dev.txt)
pip install -r requirements-dev.txt

# 2. Run a reference adapter (pick one that matches your corpus source).
#    Both --passport and --rejection-log are required.
python scripts/adapters/folder_scan.py --input /path/to/pdfs               --passport passport.yaml --rejection-log rejection_log.yaml
python scripts/adapters/zotero.py      --input my-zotero-export.json       --passport passport.yaml --rejection-log rejection_log.yaml
python scripts/adapters/obsidian.py    --input ~/Obsidian/Lit\ Notes       --passport passport.yaml --rejection-log rejection_log.yaml

# 3. Pass the resulting passport.yaml into your ARS session
#    (concrete invocation depends on which skill you're running — see scripts/adapters/README.md)
```

Each adapter emits two files: `passport.yaml` (Schema 9 with `literature_corpus[]` populated) and `rejection_log.yaml` (always emitted, empty when no rejections — closed enum of categorical reasons). Users with non-reference corpus sources are expected to write their own adapters following [`skills/ars-pipeline/references/adapters/overview.md`](../skills/ars-pipeline/references/adapters/overview.md).

v3.6.5 wires `bibliography_agent` (deep-research, Phase 1) and `literature_strategist_agent` (academic-paper, Phase 1) as the consumers — both run the corpus-first / search-fills-gap flow when a non-empty corpus is present and parses cleanly. See [`skills/ars-pipeline/references/literature_corpus_consumers.md`](../skills/ars-pipeline/references/literature_corpus_consumers.md) for the consumer protocol.

## Optional environment flags (v3.5.1+)

ARS exposes a few opt-in flags. All default to OFF; setting them changes behaviour for the current session only.

| Flag | Since | What it does | Reference |
|---|---|---|---|
| `ARS_CROSS_MODEL` | v3.0 | Enable cross-model verification (see next section) | [§"Cross-model verification"](#cross-model-verification-optional) |
| `ARS_SOCRATIC_READING_PROBE=1` | v3.5.1 | Activate the Socratic reading-check probe layer in `socratic_mentor_agent`. Goal-oriented intent only; fires at most once per session when user has cited a specific paper; decline logged without penalty. | `skills/ars-deep-research/agents/socratic_mentor_agent.md` |
| `ARS_PASSPORT_RESET=1` | v3.6.3 | Promote every FULL checkpoint to a context-reset boundary. Required to *emit* boundary entries; **not** required to invoke `resume_from_passport=<hash>` in a fresh session. With the flag ON in `systematic-review` mode, reset is mandatory at every FULL checkpoint. | `skills/ars-pipeline/references/passport_as_reset_boundary.md` |
| `ARS_CROSS_MODEL_SAMPLE_INTERVAL` | v3.5.0 | Sampling interval for cross-model integrity checks (advisory) | `shared/cross_model_verification.md` |
| `ARS_VERIFICATION_CACHE_PATH` | v3.11 | Override the citation-verification cache location (see below). Not an on/off flag — the cache is on by default; this only relocates it. | `scripts/verification_cache.py` |

---

## Citation verification cache (v3.11, #182)

The deterministic citation-existence gate (#182) cross-checks each reference against Semantic Scholar, OpenAlex, Crossref, and arXiv. To avoid re-querying the same paper across drafts, results are cached in a local SQLite store.

- **No setup required.** The cache is created automatically at `~/.cache/ars/verification.db` on first use; entries expire after 90 days. The arXiv resolver needs no API key.
- **Relocate it** by exporting `ARS_VERIFICATION_CACHE_PATH=/your/path.db` (e.g. to share one cache across projects, or to keep it on a faster disk).
- **Invalidate one citation** with `/ars-cache-invalidate <citation_key>` — removes every cached row for that key (all four resolvers, all query forms); idempotent no-op if nothing is cached.

The cache is single-process (SQLite WAL); concurrent multi-user access to one cache file is out of scope.

---

## Cross-model verification (optional)

ARS works with a single model alone. For higher confidence, you can optionally enable a second AI model to independently verify integrity checks and challenge the devil's advocate.

### Quick setup

```bash
# Step 1: Set your API key (choose one or both)
export OPENAI_API_KEY="sk-your-key-here"        # For GPT-5.4 Pro / compatible
export GOOGLE_AI_API_KEY="AIza-your-key-here"    # For Gemini 3.1 Pro

# Step 2: Choose your cross-verification model
export ARS_CROSS_MODEL="gpt-5.4-pro"            # Best reasoning
# or: export ARS_CROSS_MODEL="gemini-3.1-pro-preview"  # Strong at factual verification
```

### What changes when enabled

| Feature | Without cross-model | With cross-model |
|---|---|---|
| Integrity verification | Single-model 100% check | + 30% sample independently verified by 2nd model |
| Devil's Advocate | Single-model DA | + Cross-model generates independent critique, novel findings added |
| Peer Review | 5 reviewers (same model) | Same 5 reviewers + cross-model DA critique/calibration support |

### Cost

Full pipeline adds ~$0.60-1.10 in cross-model API costs (GPT-5.4 Pro pricing). See [`shared/cross_model_verification.md`](../shared/cross_model_verification.md) for the detailed breakdown.

### No API key? No problem

Without `ARS_CROSS_MODEL` set, everything works exactly as before. The cross-model features are invisible and add zero overhead.

---

## Installation methods

OpenCode discovers skills at `<install-root>/<skill-name>/SKILL.md`. This repo contains four skills under `skills/ars-*/`:

- `skills/ars-deep-research`
- `skills/ars-academic-paper`
- `skills/ars-reviewer`
- `skills/ars-pipeline`

A meta-skill `skills/ars-meta` provides auto-routing between them.

### Method 0: Plugin (recommended)

Clone the repo so OpenCode discovers the skills, commands, hooks, and routing automatically:

```bash
# Clone into OpenCode's plugins directory
git clone https://github.com/ctfysh/ars-opencode.git ~/.opencode/plugins/ars-opencode
```

Or, clone anywhere and leave the repo as a standalone OpenCode project:

```bash
git clone https://github.com/ctfysh/ars-opencode.git
cd ars-opencode
opencode
```

The skills (`skills/ars-*`) and commands (`commands/ars-*`) are auto-discovered.

### Method 1: As project skills

Use this when you want ARS available inside an existing OpenCode project.

Clone the repo to a stable local path, then copy each skill folder into your project's `skills/` directory:

```bash
git clone https://github.com/ctfysh/ars-opencode.git ~/ars-opencode

cd /path/to/your/project
mkdir -p skills
cp -R ~/ars-opencode/skills/ars-* skills/
```

Expected path shape:

```text
/path/to/your/project/skills/ars-deep-research/SKILL.md
/path/to/your/project/skills/ars-academic-paper/SKILL.md
/path/to/your/project/skills/ars-reviewer/SKILL.md
/path/to/your/project/skills/ars-pipeline/SKILL.md
/path/to/your/project/skills/ars-meta/SKILL.md
```

Then copy the `.opencode/CLAUDE.md` routing rules into your project's equivalent file.

> **Global installation:** To make these skills available across all your OpenCode projects, install the five `ars-*` folders into OpenCode's global plugins directory:
>
> ```bash
> git clone https://github.com/ctfysh/ars-opencode.git ~/ars-opencode
> mkdir -p ~/.opencode/plugins
> cp -R ~/ars-opencode ~/.opencode/plugins/ars-opencode
> ```

### Method 2: As a standalone project

Use this when you want to work directly inside the ARS repository.

```bash
git clone https://github.com/ctfysh/ars-opencode.git
cd ars-opencode
opencode
```

<details>
<summary><strong>No Git?</strong> Download as ZIP instead</summary>

1. Go to <https://github.com/ctfysh/ars-opencode>
2. Click the green **Code** button → **Download ZIP**
3. Extract the ZIP to your desired location
4. For Method 1: copy the five extracted skill folders (`ars-deep-research`, `ars-academic-paper`, `ars-reviewer`, `ars-pipeline`, `ars-meta`) into `skills/` inside your project
5. For standalone use: open a terminal in the extracted folder and run `opencode`

</details>
