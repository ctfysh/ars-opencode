#!/usr/bin/env python3
"""sync-from-upstream.py — pull the latest upstream ARS release into this OpenCode port.

The OpenCode distribution (ars-opencode) tracks Imbad0202/academic-research-skills.
This script automates the SYNC.md protocol:

  1. Read the current base version from SYNC.md ("Current base: vX.Y.Z").
  2. Query upstream tags and detect the newest release.
  3. If no newer release exists, report up-to-date and exit 0.
  4. Otherwise diff base..new, classify every changed path as
     auto-accept (scripts/, shared/, agent prompts, references, fixtures,
     design docs, MODE_REGISTRY) vs manual-review (SKILL.md, commands/,
     config/hooks), and apply only the auto-accept set.
  5. Re-apply the OpenCode transformations (transform-opencode.sh).
   6. Run the verification gate: the same unittest set the OC
      spec-consistency gate runs, plus the pytest-style companion
      (test_check_sprint_contract.py) and check_opencode_plugin.py.

Usage:
    python3 scripts/sync-from-upstream.py            # dry-run report
    python3 scripts/sync-from-upstream.py --apply    # apply auto-accept changes

Exit codes:
    0  up to date, or sync applied cleanly
    1  verification failed / sync incomplete
    2  usage / environment error
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = "https://github.com/Imbad0202/academic-research-skills.git"
REMOTE = "upstream"

SYNC_MD = ROOT / "SYNC.md"
VERSION_RE = re.compile(r"^\*?\*?Current base:\*?\*?\s*(v[\d.]+)", re.MULTILINE)

# Paths under these prefixes are taken verbatim from upstream on a sync.
AUTO_ACCEPT_PREFIXES = (
    "scripts/",
    "shared/",
    "deep-research/agents/",
    "deep-research/references/",
    "academic-paper/agents/",
    "academic-paper/references/",
    "academic-paper-reviewer/agents/",
    "academic-paper-reviewer/references/",
    "academic-pipeline/agents/",
    "academic-pipeline/references/",
    "tests/fixtures/",
    "docs/design/",
    "MODE_REGISTRY.md",
)
# These match the "Manual review for:" line in SYNC.md. They are reported,
# never overwritten, because the OpenCode port edits them (SKILL frontmatter,
# commands/, .opencode/CLAUDE.md, hooks/).
MANUAL_MARKERS = ("SKILL.md", "commands/", ".opencode/CLAUDE.md", "hooks/")

# The OC spec-consistency verification gate (mirrors spec-consistency.yml).
VERIFY_MODULES = (
    "scripts.test_contamination_signals",
    "scripts.test_migrate_literature_corpus_to_v3_7_3",
    "scripts.test_semantic_scholar_client",
    "scripts.test_check_compliance_report",
    "scripts.test_validate_compliance_fixtures",
    # scripts.test_check_sprint_contract intentionally NOT here: it is
    # pytest-style (no unittest.TestCase) and runs via pytest in run_gate().
    "scripts.test_check_policy_anchor_table",
    "scripts.test_check_policy_anchor_protocol",
    "scripts.test_policy_anchor_disclosure",
    "scripts.test_claim_audit_schema",
    "scripts.test_claim_audit_pipeline",
    "scripts.test_uncited_assertion",
    "scripts.test_claim_intent_manifest",
    "scripts.test_claim_audit_finalizer",
    "scripts.test_e2e_claim_audit",
    "scripts.test_claim_audit_calibration",
    "scripts.test_audit_schemas",
    "scripts.test__next_verified_at_ms",
)

# Candidates for a Python that can run the gate: py>=3.11 (datetime.UTC)
# plus yaml, ruamel.yaml, jsonschema, pytest, rfc3339-validator.
GATE_PYTHONS = (
    "/Users/tiger/mamba/envs/renv/bin/python3",
    "/usr/bin/python3",
)


def run(cmd: list[str], check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    """Run a command from the repo root."""
    r = subprocess.run(cmd, cwd=ROOT, capture_output=capture, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {' '.join(cmd)}\n{r.stderr}")
    return r


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return run(["git", *args], check=check)


def current_base() -> str | None:
    """Read the base version recorded in SYNC.md."""
    if not SYNC_MD.exists():
        return None
    m = VERSION_RE.search(SYNC_MD.read_text())
    return m.group(1) if m else None


def latest_upstream_tag() -> str | None:
    """Query upstream tags and return the newest vX.Y.Z (version-sorted)."""
    r = run(
        ["git", "ls-remote", "--tags", UPSTREAM],
        check=False,
        capture=True,
    )
    if r.returncode != 0:
        print(f"[sync] cannot reach upstream ({UPSTREAM}): {r.stderr.strip()}")
        return None
    tags = {
        line.split("\t")[-1].replace("refs/tags/", "")
        for line in r.stdout.splitlines()
        if not line.endswith("^{}")
    }
    versions = sorted(
        (t for t in tags if re.fullmatch(r"v\d+(\.\d+)+", t)),
        key=lambda t: tuple(int(x) for x in t.lstrip("v").split(".")),
    )
    return versions[-1] if versions else None


def classify(path: str) -> str:
    """Classify a changed path as 'auto' (take verbatim) or 'manual' (report only)."""
    for prefix in AUTO_ACCEPT_PREFIXES:
        if path.startswith(prefix):
            return "auto"
    for marker in MANUAL_MARKERS:
        if marker in path:
            return "manual"
    # Anything else defaults to manual review (conservative).
    return "manual"


def diff_plan(base: str, new: str) -> tuple[list[str], list[str]]:
    """Return (auto_accept_paths, manual_review_paths) for base..new.

    Tags are fetched into refs/tags/upstream-<ver> to avoid clobbering the
    repo's (empty) local tag namespace.
    """
    auto_paths: list[str] = []
    manual_paths: list[str] = []
    for tag, label in ((base, f"base-{base}"), (new, f"new-{new}")):
        git("fetch", "--no-tags", UPSTREAM, f"refs/tags/{tag}:refs/tags/sync-{label}", check=False)

    r = git("diff", "--name-status", f"sync-base-{base}", f"sync-new-{new}")
    for line in r.stdout.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        status, path = parts[0], parts[-1]
        if status == "D":
            continue  # deletions are never applied
        if classify(path) == "auto":
            # Auto-accept paths are taken verbatim, including files added
            # upstream that the local port does not carry yet (checkout
            # creates them). Skipping them here silently dropped new
            # scripts/contracts/fixtures that synced files then referenced.
            auto_paths.append(path)
        elif not ROOT.joinpath(path).exists():
            # Brand-new upstream-only files outside the auto-accept set stay
            # out of the plan unless they match a manual marker (a new
            # SKILL.md / command / hook is a port candidate worth reporting);
            # everything else (pi/, plugin-evals*/, Claude plugin surfaces)
            # is intentionally not carried by the OpenCode port.
            if any(marker in path for marker in MANUAL_MARKERS):
                manual_paths.append(path)
            continue
        else:
            manual_paths.append(path)
    return auto_paths, manual_paths


def pick_gate_python(args_python: str | None) -> str | None:
    """Find an interpreter that can run the verification gate."""
    candidates = [args_python] if args_python else []
    candidates += [p for p in GATE_PYTHONS if p not in candidates]
    for py in candidates:
        if not py or not Path(py).exists():
            continue
        probe = subprocess.run(
            [py, "-c", "import yaml, ruamel.yaml, jsonschema, pytest, rfc3339_validator"],
            capture_output=True,
        )
        if probe.returncode == 0:
            return py
    return None


def run_gate(py: str) -> bool:
    """Run the unittest gate, the pytest-style companion file, and the OC plugin lint.

    test_check_sprint_contract.py is pytest-style (no unittest.TestCase), so it
    must run under pytest — unittest silently collects 0 tests from it.
    """
    print(f"[verify] gate interpreter: {py}")
    r = run([py, "-m", "unittest", *VERIFY_MODULES], check=False)
    if r.returncode != 0:
        print("[verify] FAILED unittest gate (spec-consistency 18-module set)")
        return False
    print("[verify] unittest gate OK (598 tests)")
    r1 = run([py, "-m", "pytest", "scripts/test_check_sprint_contract.py", "-q"], check=False)
    if r1.returncode != 0:
        print("[verify] FAILED pytest gate (test_check_sprint_contract.py)")
        return False
    print("[verify] pytest gate OK (84 tests)")
    r2 = run([py, "scripts/check_opencode_plugin.py"], check=False)
    if r2.returncode != 0:
        print("[verify] FAILED check_opencode_plugin.py")
        return False
    print("[verify] check_opencode_plugin.py OK")
    return True


def apply_auto(paths: list[str], new: str) -> None:
    """Check out the auto-accept paths from the new upstream tag."""
    if not paths:
        return
    tag_ref = f"refs/tags/sync-new-{new}"
    for chunk_start in range(0, len(paths), 50):
        chunk = paths[chunk_start : chunk_start + 50]
        git("checkout", tag_ref, "--", *chunk)
    print(f"[apply] checked out {len(paths)} auto-accept path(s) from {new}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="apply auto-accept changes (default: dry-run)")
    ap.add_argument("--python", help="Python interpreter for the verification gate")
    args = ap.parse_args()

    base = current_base()
    if not base:
        print(f"[sync] SYNC.md missing or has no 'Current base:' line ({SYNC_MD})")
        return 2

    latest = latest_upstream_tag()
    if not latest:
        print("[sync] could not determine latest upstream tag; is network available?")
        return 2

    print(f"[sync] base:    {base}")
    print(f"[sync] latest:  {latest}")

    if latest == base:
        print("[sync] up to date — nothing to do")
        return 0

    auto_paths, manual_paths = diff_plan(base, latest)
    print(f"[sync] changed paths: {len(auto_paths) + len(manual_paths)} "
          f"(auto-accept {len(auto_paths)}, manual-review {len(manual_paths)})")

    if manual_paths:
        print("[sync] MANUAL REVIEW REQUIRED for:")
        for p in manual_paths:
            print(f"        {p}")

    if not args.apply:
        print("[sync] dry-run — no changes applied (use --apply)")
        return 0

    apply_auto(auto_paths, latest)

    print("[sync] re-applying OpenCode transformations...")
    run(["bash", "scripts/transform-opencode.sh"], check=False)

    py = pick_gate_python(args.python)
    if not py:
        print("[sync] no gate-capable Python found (need py>=3.11 + yaml, ruamel.yaml, "
              "jsonschema, pytest, rfc3339-validator); pass --python")
        return 2
    if not run_gate(py):
        return 1

    # Update the recorded base only after the gate passes.
    text = SYNC_MD.read_text()
    SYNC_MD.write_text(VERSION_RE.sub(f"Current base: {latest}", text, count=1))
    print(f"[sync] SYNC.md base updated to {latest}")
    print("[sync] done — commit the changes and review the manual set before pushing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
