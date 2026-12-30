#!/usr/bin/env python3
"""Mechanical checks for LCSP continuity records and relative Markdown links."""
from __future__ import annotations
import argparse
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

REQUIRED = [
    "CURRENT_PROJECT_CHECKPOINT.md", "PORTABLE_LCSP_AGENT_START_PROMPT.md",
    "PROJECT_HANDOVER_AND_AGENT_START_HERE.md", "AGENTS.md",
    "PROJECT_CONTINUITY_AND_RECOVERY_PROTOCOL.md", "AGENT_CONTINUITY_LOG.md",
    "PROJECT_DECISIONS_AND_CHANGE_LOG.md", "PROJECT_STATUS.md", "RECOVERY_REGISTER.md",
    "PROJECT_DASHBOARD.md", "BACKUP_AND_RESTORATION_RUNBOOK.md",
    "BACKUP_RESTORATION_TEST_LOG.md", "INDEPENDENT_PARTICIPATION_OUTREACH_PLAN.md",
    "PUBLIC_CONTRIBUTION_REGISTER.md", "scripts/check_contribution_records.py",
    ".github/workflows/continuity-checks.yml", ".github/workflows/repository-backup.yml",
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^)]+))\)")
DATE_RE = re.compile(r"^\*\*Checkpoint date:\*\*\s*(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--max-checkpoint-age-days", type=int, default=45)
    args = parser.parse_args()
    root = args.root.resolve()
    errors, warnings = [], []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"Missing required continuity file: {rel}")
    markdown_files = sorted(p for p in root.rglob("*.md")
                            if ".git" not in p.parts and "node_modules" not in p.parts)
    checked = 0
    for source in markdown_files:
        try:
            content = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Could not read {source.relative_to(root)}: {exc}")
            continue
        for match in LINK_RE.finditer(content):
            raw = (match.group(1) or match.group(2) or "").strip()
            if not raw:
                continue
            raw = re.split(r"""\s+['"]""", raw, maxsplit=1)[0].strip()
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc or raw.startswith("//"):
                continue
            target = unquote(parsed.path)
            if not target:
                continue
            resolved = (source.parent / target).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(f"{source.relative_to(root)}: relative link escapes repository: {raw}")
                continue
            if not resolved.exists():
                errors.append(f"{source.relative_to(root)}: missing relative target: {raw}")
            checked += 1
    checkpoint = root / "CURRENT_PROJECT_CHECKPOINT.md"
    if checkpoint.is_file():
        match = DATE_RE.search(checkpoint.read_text(encoding="utf-8", errors="replace"))
        if not match:
            warnings.append("Checkpoint date missing or malformed.")
        else:
            try:
                age = (datetime.now(timezone.utc).date() - date.fromisoformat(match.group(1))).days
                if age > args.max_checkpoint_age_days:
                    warnings.append(f"Checkpoint is {age} days old; review and refresh it.")
                elif age < 0:
                    warnings.append("Checkpoint date is in the future; verify it.")
            except ValueError:
                warnings.append("Checkpoint date is invalid.")
    print(f"Scanned {len(markdown_files)} Markdown files; checked {checked} relative links.")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED: {len(errors)} continuity/navigation error(s).")
        return 1
    print("PASSED: required continuity files and relative link targets are present.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
