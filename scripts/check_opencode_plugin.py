#!/usr/bin/env python3
"""Validate OpenCode plugin structure for ars-opencode.

Checks:
1. skills/ directory exists with SKILL.md in each subdir
2. commands/ directory exists with .md files
3. hooks/hooks.json is valid JSON
"""

import json
import os
import sys
import glob

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []


def check(condition, msg):
    if not condition:
        errors.append(msg)
        print(f"  FAIL: {msg}")
    else:
        print(f"  OK: {msg}")


def main():
    print("=== OpenCode Plugin Structure Validation ===\n")

    # 1. skills/ directory
    skills_dir = os.path.join(REPO_ROOT, "skills")
    check(os.path.isdir(skills_dir), "skills/ directory exists")

    if os.path.isdir(skills_dir):
        skill_dirs = sorted([
            d for d in os.listdir(skills_dir)
            if os.path.isdir(os.path.join(skills_dir, d))
        ])
        check(len(skill_dirs) > 0, f"skills/ has subdirectories: {skill_dirs}")

        for sd in skill_dirs:
            skill_md = os.path.join(skills_dir, sd, "SKILL.md")
            has_skill = os.path.isfile(skill_md)
            check(has_skill, f"  skills/{sd}/SKILL.md exists")
            if has_skill:
                with open(skill_md) as f:
                    content = f.read()
                check(len(content.strip()) > 50,
                      f"  skills/{sd}/SKILL.md has meaningful content ({len(content.strip())} chars)")

    # 2. commands/ directory
    commands_dir = os.path.join(REPO_ROOT, "commands")
    check(os.path.isdir(commands_dir), "commands/ directory exists")

    if os.path.isdir(commands_dir):
        cmd_files = sorted(glob.glob(os.path.join(commands_dir, "*.md")))
        check(len(cmd_files) > 0, f"commands/ has markdown files ({len(cmd_files)} found)")

    # 3. hooks/hooks.json
    hooks_json = os.path.join(REPO_ROOT, "hooks", "hooks.json")
    check(os.path.isfile(hooks_json), "hooks/hooks.json exists")

    if os.path.isfile(hooks_json):
        try:
            with open(hooks_json) as f:
                data = json.load(f)
            check("hooks" in data, "hooks/hooks.json has 'hooks' key")
            check(len(data.get("hooks", {})) > 0,
                  f"hooks/hooks.json defines hooks: {list(data['hooks'].keys())}")
        except json.JSONDecodeError as e:
            check(False, f"hooks/hooks.json is valid JSON: {e}")

    # Summary
    print(f"\n{'=' * 40}")
    if errors:
        print(f"FAILED: {len(errors)} check(s) failed")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print("All checks passed!")
        sys.exit(0)


if __name__ == "__main__":
    main()
