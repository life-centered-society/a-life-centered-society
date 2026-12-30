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

## Current status — 2026-12-30 UTC

Nine same-platform GitHub Actions archives have now been downloaded and tested. The latest archive (run #52695123561) passed all 56 checksums; its Git bundle verified in a clean bare repository; a clean clone restored 987 commits and passed `git fsck --full`; restored HEAD matched the source. The export contained 49 unique public issues and 43 comments, with per-issue counts matching issue metadata, plus public repository metadata. The restored repository included the continuity checker, contribution-record checker, both workflows, current checkpoint/dashboard, contribution register, AGENTS.md, backup test log and outreach identity safeguards. The snapshot contained zero pull requests and zero releases, so non-empty PR/review/release-asset paths remain untested. This verifies package integrity and Git restoration from GitHub Actions storage only. No off-platform destination or off-platform restore is configured.


## Backup workflow validation note — 2026-12-29

One early push-associated run [#52689596761](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52689596761) ended in failure and the available job listing returned zero jobs. The cause is not established from the accessible run record. The workflow was subsequently revised to evaluate configured secrets through job-level environment variables rather than referencing the secrets context directly in step conditions. At the time this note was written, no successful export had been verified. Later same-platform exports and restores succeeded; see Tests 1–3 below. Off-platform storage and restoration remain outstanding.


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


## Expanded export scope — tested with empty PR/release collections

The workflow now includes repository metadata, pull-request records, PR comments, reviews, inline review comments, PR commit lists, release metadata and downloadable release assets where available. Successful runs #52691521817 and #52691833679 produced valid archives and clean Git restores. Both inspected snapshots contained zero pull requests and zero releases; therefore non-empty PR/review/release-asset paths remain untested. Repository settings, secrets, uploaded attachments and some permission-restricted configuration remain excluded.


## Test 2 — expanded export package and clean restore (2026-12-30 UTC)

- **Workflow:** [Backup run 52691521817](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52691521817) — completed successfully; external destination copy was skipped because destination secrets are not configured.
- **Source commit:** `d3400a18131335dfd4f399da963a9b5346a65f03`.
- **Artifact:** `lcsp-backup-52691521817`, artifact ID `18216705834`, 1,421,558 bytes, expires 2027-03-30.
- **Downloaded ZIP:** `lcsp-backup-52691521817.zip`; SHA-256 `777f169d46fd5906eeb672c31392702acc18abb9c51b10a712e088dd9e378b19`.
- **Inner archive:** `lcsp-backup-20261230T060351Z.tar.gz`; all 56 SHA-256 manifest entries passed.
- **Git bundle:** verified in a clean bare repository; clean clone restored 892 commits; `git fsck --full` passed; restored HEAD matched source commit above.
- **Issue export:** 49 unique issues; 49 per-issue comment files; 32 comments total. Each issue's exported comment count matched its issue metadata.
- **New categories:** repository metadata file present and parsed. Pull-request export returned zero PRs; release export returned zero releases. Therefore the empty PR/release paths completed, but non-empty PR review/comment and release-asset export has not been exercised against actual records.
- **Not present / not covered:** no PRs or releases existed in this snapshot; no PR review threads or release assets were available to test. Repository settings, secrets, uploaded issue/PR attachments and permission-restricted configuration remain excluded.
- **Overall result:** **Partial pass — expanded archive and Git/issue restore verified on the same GitHub platform; independent storage and off-platform restore remain untested.**


## Test 3 — backup workflow after Node 24 action upgrade (2026-12-30 UTC)

- **Workflow:** [Backup run 52691833679](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52691833679) — completed successfully after upgrading checkout and upload-artifact actions to Node 24-compatible releases.
- **Source commit:** `3714cfb05db67071d90522c07ce6cab9d517a098`.
- **Artifact:** `lcsp-backup-52691833679`, artifact ID `18216621684`, 1,426,161 bytes, expires 2027-03-30.
- **Downloaded ZIP:** `lcsp-backup-52691833679.zip`; SHA-256 `7a6c872d61566585c14ee0973b4ea2f637060412a9ffd17aa04c2d7626e531b4`.
- **Inner archive:** `lcsp-backup-20261230T060559Z.tar.gz`; all 56 SHA-256 manifest entries passed.
- **Git bundle:** verified in a clean bare repository; clean clone restored 903 commits; `git fsck --full` passed; restored HEAD matched source commit above.
- **Issue export:** 49 unique issues; 49 per-issue comment files; 33 comments total. Every issue's exported comment count matched its issue metadata.
- **Repository metadata:** included and parsed. Pull-request export returned zero PRs; release export returned zero releases. No non-empty PR/review or release-asset case existed to validate.
- **Independent destination:** skipped because separate destination secrets are not configured. Artifact remains on GitHub Actions storage.
- **Overall result:** **Partial pass — backup workflow works after Node 24 action upgrade and same-platform restore verified; independent backup and off-platform recovery remain untested.**


## Test 4 — refreshed archive after checkpoint/dashboard consolidation (2026-12-30 UTC)

- **Workflow:** [Backup run 52692855148](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52692855148) — completed successfully.
- **Source commit:** `a414ef9abb19da3e3d9afba61356a548541ae398`.
- **Artifact:** `lcsp-backup-52692855148`, artifact ID `18216747071`, 1,453,571 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `b29281c7c691cabe4e6f5982c782e5cb2726eed89d4a63872b0bbaff20bbbe35`.
- **Inner archive:** `lcsp-backup-20261230T061333Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 931 commits and passed `git fsck --full`; HEAD matched source.
- **Issue export:** 49 unique issues and 35 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and releases.
- **Overall result:** Partial pass — same-platform restore passed; no off-platform copy.


## Test 5 — archive including contribution-record automation (2026-12-30 UTC)

- **Workflow:** [Backup run 52693395591](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52693395591) — completed successfully.
- **Source commit:** `3e29cc995c07a42ce42c87d71e1e2383a5bb76cc`.
- **Artifact:** `lcsp-backup-52693395591`, artifact ID `18217211021`, 1,463,994 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `eb71130b8839e50a8b934f4e4cd73d5215c1124d1bc6a742c2f30268736b7e33`.
- **Inner archive:** `lcsp-backup-20261230T061745Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 945 commits and passed `git fsck --full`; HEAD matched source.
- **Issue export:** 49 unique issues and 37 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and releases.
- **Key-file restore:** `scripts/check_continuity.py`, `scripts/check_contribution_records.py`, `.github/workflows/continuity-checks.yml`, `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_DASHBOARD.md` and `PUBLIC_CONTRIBUTION_REGISTER.md` were present in the clean clone.
- **Overall result:** Partial pass — current repository state, contribution-record automation and same-platform Git restore verified. Independent storage and off-platform restore remain untested.


## Test 6 — latest checkpoint, agent instructions and contribution checker restored (2026-12-30 UTC / 2026-12-29 local)

- **Workflow:** [Backup run 52693890869](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52693890869) — completed successfully.
- **Source commit:** `9ef795071453519ebc179e4ee0d0a7414ef79068`.
- **Artifact:** `lcsp-backup-52693890869`, artifact ID `18216562801`, 1,466,256 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `f97f0fc81f3d31985fbff6982685357c140f3d720b3124354eda44cdb137aae4`.
- **Inner archive:** `lcsp-backup-20261230T062113Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 955 commits and passed `git fsck --full`; restored HEAD matched source commit above.
- **Issue export:** 49 unique public issues and 38 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and zero releases.
- **Key-file restore:** `scripts/check_continuity.py`, `scripts/check_contribution_records.py`, both workflow files, `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_DASHBOARD.md`, `PUBLIC_CONTRIBUTION_REGISTER.md` and `AGENTS.md` were present in the clean clone. The checkpoint's machine-readable date format was also verified.
- **Overall result:** Partial pass — latest repository state and same-platform archive restore verified. Off-platform storage and restore remain untested.


## Test 7 — final current-status snapshot restored (2026-12-30 UTC / 2026-12-29 local)

- **Workflow:** [Backup run 52694188212](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52694188212) — completed successfully.
- **Source commit:** `50525bf66d6c9042ed170937a9128ce8d66eba9d`.
- **Artifact:** `lcsp-backup-52694188212`, artifact ID `18216119281`, 1,473,407 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `a7d129f62b6a4e9c11d960570e32e70c358fad4b25fc6d76e8a5fa9617224fb8`.
- **Inner archive:** `lcsp-backup-20261230T062321Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 963 commits and passed `git fsck --full`; restored HEAD matched source commit above.
- **Issue export:** 49 unique public issues and 39 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and zero releases.
- **Key-file restore:** continuity and contribution checker scripts, both workflows, checkpoint, dashboard, contribution register, AGENTS.md and backup test log were present in the clean clone.
- **Overall result:** Partial pass — current repository snapshot and same-platform archive restore verified. Off-platform storage and restoration remain untested.


## Test 8 — final outreach safeguards and continuity package restored (2026-12-30 UTC / 2026-12-29 local)

- **Workflow:** [Backup run 52694516459](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52694516459) — completed successfully.
- **Source commit:** `669bb906a1dcb4a8e987d08bbc5a9861d02357b3`.
- **Artifact:** `lcsp-backup-52694516459`, artifact ID `18215864681`, 1,474,615 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `942efe5fbbf9a77ab1638f030c30f615d770148aaf14e25934b210158eecf402`.
- **Inner archive:** `lcsp-backup-20261230T062548Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 972 commits and passed `git fsck --full`; restored HEAD matched source commit above.
- **Issue export:** 49 unique public issues and 40 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and zero releases.
- **Key-file restore:** continuity/contribution scripts, both workflows, checkpoint, dashboard, contribution register, AGENTS.md, backup test log and outreach plan with external identity safeguards were present in the clean clone.
- **Overall result:** Partial pass — final current repository state and same-platform restore verified. Off-platform storage and restoration remain untested.


## Test 9 — final post-Test-8 current-state archive restored (2026-12-30 UTC / 2026-12-29 local)

- **Workflow:** [Backup run 52695123561](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52695123561) — completed successfully.
- **Source commit:** `0ea8cb712f125e90fec07dfd9a1772c0e1bb8b99`.
- **Artifact:** `lcsp-backup-52695123561`, artifact ID `18216563898`, 1,483,509 bytes, expires 2027-03-30.
- **Downloaded ZIP SHA-256:** `c1facee0a2d5471f782b419c718e4c9358a89cfe715cd2c2cc4c56e22a273267`.
- **Inner archive:** `lcsp-backup-20261230T063020Z.tar.gz`; all 56 manifest entries passed.
- **Git restore:** bundle verified in a clean bare repository; clean clone restored 987 commits and passed `git fsck --full`; restored HEAD matched source commit above.
- **Issue export:** 49 unique public issues and 43 comments across 49 per-issue exports; all per-issue counts matched issue metadata. Zero PRs and zero releases.
- **Key-file restore:** continuity/contribution scripts, both workflows, checkpoint, dashboard, contribution register, AGENTS.md, backup test log and outreach plan with posting/identity safeguards were present in the clean clone.
- **Overall result:** Partial pass — current repository state and same-platform archive restoration verified. Off-platform storage and restoration remain untested.
