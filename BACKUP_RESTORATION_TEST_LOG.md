# LCSP Backup and Restoration Test Log

Record actual backup and restore tests. Do not mark a test successful until the archive is retrieved from its independent destination and restoration is completed.

## Test record template

- Date:
- Operator:
- Source repository and commit:
- Backup destination and administrative separation:
- Archive filename:
- SHA-256 result:
- Git bundle clone/restore result:
- Latest commit comparison:
- Key files checked:
- Issue/comment export checks:
- Failures or omissions:
- Corrective action:
- Overall result: Not run / Failed / Passed
- Evidence or logs:

## Current status — 2026-12-29

A same-platform GitHub Actions artifact has been downloaded, all archive checksums verified, the Git bundle verified in a clean bare repository, and the repository cloned into a clean directory. The restored repository passed `git fsck --full`, contained 862 commits, and its HEAD matched the source commit. The public issue export contains 49 unique issues and 49 per-issue comment files; all 28 exported comments match the comment counts in the issue records. This validates the package and local restore path, but it is not an independent backup test. No separately controlled destination has been configured.


## Backup workflow validation note — 2026-12-29

One early push-associated run [#52689596761](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52689596761) ended in failure and the available job listing returned zero jobs. The cause is not established from the accessible run record. The workflow was subsequently revised to evaluate configured secrets through job-level environment variables rather than referencing the secrets context directly in step conditions. No successful backup export is yet verified; run manually after configuring the destination and inspect the result.


## Test 1 — GitHub Actions artifact integrity and repository restore (2026-12-29 local date)

- **Source repository:** `life-centered-society/a-life-centered-society`
- **Source commit:** `fd07ba93be244e44550de454b6a8b7a00c2c1217`
- **Workflow:** [Backup run 52690827342](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52690827342) — completed successfully.
- **Artifact:** `lcsp-backup-52690827342`, artifact ID `18216376162`, 1,401,055 bytes, scheduled to expire 2027-03-30.
- **Downloaded ZIP:** `lcsp-backup-20261230T055823Z.zip`
- **Downloaded ZIP SHA-256:** `081e0e63bde72a4eb45dd3f5c89060e4d82e4e559e6e1c9afe885e5fb036db82`
- **Inner archive:** `lcsp-backup-20261230T055833Z.tar.gz`
- **Checksums:** all 52 archive manifest entries checked with `sha256sum -c SHA256SUMS.txt`; all passed.
- **Git bundle:** `git bundle verify` passed in a clean initialized repository; the bundle reported complete history and refs for `main`, `origin/main` and `HEAD`.
- **Restore:** `git clone repository.bundle restored-repository` succeeded. Restored HEAD matched the source commit above.
- **Key files:** `README.md`, `AGENTS.md`, `CURRENT_PROJECT_CHECKPOINT.md`, and `PROJECT_DECISIONS_AND_CHANGE_LOG.md` were present and non-empty.
- **Issue export:** 49 public issues exported; 49 per-issue comment JSON files created; all 49 JSON files parsed successfully and contained 28 comment records in total. Issues #46, #47, #48 and #49 were present.
- **Failures:** none in the checksum, bundle verification, clone, key-file or representative issue-presence checks.
- **Important limitation:** This archive was retrieved from GitHub Actions storage on the same primary GitHub platform. The external-destination step was skipped because the destination secrets are not configured. This does **not** prove off-platform disaster recovery.
- **Overall result:** **Partial pass — same-platform artifact integrity, issue/comment export consistency and Git repository restoration verified; independent backup and restoration remain untested.**
- **Next action:** configure a separately controlled destination, run the workflow again, retrieve the archive from that destination and repeat the restore test. Also decide how to export and restore non-issue pull-request review metadata and platform configuration.


## Expanded export scope — pending validation

On 2026-12-30 UTC, the workflow was extended to include repository metadata, pull-request records, PR comments, reviews, inline review comments, PR commit lists, release metadata and downloadable release assets where available. This change has not yet been exercised in a successful backup run. Do not mark these categories backed up until the next artifact is inspected and counts/records are validated.
