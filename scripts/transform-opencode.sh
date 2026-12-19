#!/usr/bin/env bash
# transform-opencode.sh
# Re-apply OpenCode transformations to core ARS content after upstream sync merge.
# Run from the repo root after merging upstream changes.
#
# Usage: bash scripts/transform-opencode.sh [--check]
#   --check: Dry-run mode — only report files that would change, don't modify.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHECK=false
if [[ "${1:-}" == "--check" ]]; then
  CHECK=true
fi

apply() {
  local pattern="$1"
  local replacement="$2"
  local paths="$3"
  local desc="$4"

  if $CHECK; then
    echo "[CHECK] ${desc}: searching for '${pattern}' in ${paths}..."
    # shellcheck disable=SC2086
    grep -rl "${pattern}" ${paths} --include='*.md' 2>/dev/null | \
      while IFS= read -r f; do
        rel="${f#$ROOT/}"
        count=$(grep -c "${pattern}" "$f" || true)
        echo "  WOULD FIX: ${rel} (${count} occurrences)"
      done
  else
    echo "[ APPLY ] ${desc}..."
    # Use Python for reliable word-boundary handling on macOS (BSD sed lacks \b)
    # shellcheck disable=SC2086
    python3 -c "
import re, glob, sys
files = []
for p in '${paths}'.split():
    files.extend(glob.glob(p + '/**/*.md', recursive=True))
for f in files:
    try:
        with open(f) as fh:
            content = fh.read()
        newc = re.sub(r'${pattern}', '${replacement}', content)
        if newc != content:
            count = len(re.findall(r'${pattern}', content))
            with open(f, 'w') as fh:
                fh.write(newc)
            print(f'  Fixed: {f} ({count})')
    except FileNotFoundError:
        pass
"
  fi
}

echo "=== OpenCode Transform Script ==="
echo "Root: ${ROOT}"
echo "Mode: $($CHECK && echo 'CHECK (dry-run)' || echo 'APPLY')"
echo ""

# 1. Tool name: WebSearch → websearch
apply '\bWebSearch\b' 'websearch' \
  'deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener' \
  'WebSearch → websearch'

# 2. Tool name: WebFetch → webfetch (same approach)
apply '\bWebFetch\b' 'webfetch' \
  'deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener' \
  'WebFetch → webfetch'

# 3. Remove "model:" frontmatter from agent files
if $CHECK; then
  echo "[CHECK] model: frontmatter removal..."
  grep -rn '^model: ' --include='*.md' deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener 2>/dev/null || echo "  CLEAN"
else
  echo "[ APPLY ] Removing model: frontmatter..."
  python3 -c "
import os
for root_dir in ['deep-research', 'academic-paper', 'academic-paper-reviewer', 'academic-pipeline', 'sr-screener']:
    for dirpath, _, filenames in os.walk(root_dir):
        for fn in filenames:
            if not fn.endswith('.md'):
                continue
            fpath = os.path.join(dirpath, fn)
            with open(fpath) as f:
                lines = f.readlines()
            new_lines = [l for l in lines if not l.strip().startswith('model: ')]
            if len(new_lines) != len(lines):
                count = len(lines) - len(new_lines)
                with open(fpath, 'w') as f:
                    f.writelines(new_lines)
                print(f'  Removed {count} model: line(s) from {fpath}')
"
fi

# 4. Remove "the Agent tool" references
# Two literal passes, longest first. Do NOT use capture-group backreferences
# here: the replacement is interpolated into a non-raw Python string, so
# \1/\2 would become octal control chars (chr(1)/chr(2)) instead of group refs.
apply 'the Agent tool with' 'the task() function with' \
  'deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener shared' \
  'Agent tool with -> task() function with'
apply 'the Agent tool' 'the task() function' \
  'deep-research academic-paper academic-paper-reviewer academic-pipeline sr-screener shared' \
  'Agent tool → task()'

echo ""
echo "=== Done ==="
