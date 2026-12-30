#!/usr/bin/env python3
"""Check that public contribution records have a current status and reasoned outcome when substantive."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request


RECORD_MARKER = re.compile(
    r"(?i)(?:Public contribution handling record|LCSP handling record\s*\(maintainers update this section\))"
)
STATUS_RE = re.compile(r"(?im)^\s*-\s*\*\*Current status:\*\*\s*(.+?)\s*$")
OUTCOME_RE = re.compile(r"(?im)^\s*-\s*\*\*Outcome(?:\s+and\s+[^*]+)?\*\*:\s*(.+?)\s*$")
ACKNOWLEDGEMENT_ONLY = {"received", "acknowledged", "awaiting clarification", "under review"}
RECOGNIZED = ACKNOWLEDGEMENT_ONLY | {
    "incorporated", "partly incorporated", "deferred", "referred", "not adopted", "closed"
}


def main() -> int:
    repository = os.environ.get("GITHUB_REPOSITORY", "").strip()
    token = (os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or "").strip()
    if not repository or "/" not in repository:
        print("ERROR: GITHUB_REPOSITORY must be set as owner/repository.")
        return 1
    if not token:
        print("ERROR: GH_TOKEN or GITHUB_TOKEN is required for read-only issue access.")
        return 1

    api = os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")
    page = 1
    records = []
    while True:
        url = f"{api}/repos/{repository}/issues?state=all&per_page=100&page={page}"
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "User-Agent": "lcsp-contribution-record-check",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                issues = json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            print(f"ERROR: Could not retrieve issue page {page}: {exc}")
            return 1
        if not isinstance(issues, list):
            print(f"ERROR: Unexpected issue API response on page {page}.")
            return 1
        records.extend(issues)
        if len(issues) < 100:
            break
        page += 1

    errors = []
    warnings = []
    checked = 0
    for issue in records:
        if "pull_request" in issue:
            continue
        body = issue.get("body") or ""
        if not RECORD_MARKER.search(body):
            continue
        checked += 1
        number = issue.get("number", "?")
        status_match = STATUS_RE.search(body)
        if not status_match:
            errors.append(f"#{number}: contribution handling record has no non-empty Current status field.")
            continue
        status_text = status_match.group(1).strip().strip("*_ ").strip()
        status = re.split(r"\s+[—–-]\s+", status_text, maxsplit=1)[0].strip().lower()
        if status not in RECOGNIZED:
            warnings.append(f"#{number}: unrecognized status '{status_text}'; check the public status vocabulary.")
        if status not in ACKNOWLEDGEMENT_ONLY:
            outcome_match = OUTCOME_RE.search(body)
            if not outcome_match or not outcome_match.group(1).strip():
                errors.append(f"#{number}: status '{status_text}' requires a non-empty Outcome field.")
        print(f"Checked issue #{number}: {status_text}")

    print(f"Checked {checked} public contribution handling record(s) across {len(records)} issue/PR records.")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED: {len(errors)} incomplete contribution handling record(s).")
        return 1
    if checked == 0:
        print("WARNING: No contribution handling records were found; verify the marker conventions.")
    print("PASSED: contribution handling records have required status/outcome fields.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
