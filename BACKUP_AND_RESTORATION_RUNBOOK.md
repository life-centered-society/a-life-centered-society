# LCSP Backup and Restoration Runbook

**Status:** Procedure prepared; independent destination and successful restore remain unverified.

## Backup layers

1. **Primary:** public LCSP GitHub repository.
2. **Temporary export:** scheduled Actions workflow creates a dated Git bundle and public issue/comment export. Its artifact expires after 90 days and remains on GitHub. This is a convenience export, not an independent backup.
3. **Independent copy:** separately controlled destination, ideally under a different account and provider or genuinely independent administrative boundary. The optional workflow destination is a separate repository; this improves separation but is not provider-level independence.
4. **Offline copy:** periodically download a dated archive to storage controlled independently of the GitHub account.

Never store credentials, access tokens, private contributor information, or confidential material in the public repository or archive.

## Configure the optional automated destination

Create a separate, preferably private repository for dated backup archives. Prefer an account or organization with separate recovery credentials and administrators.

In the primary repository's **Settings → Secrets and variables → Actions**, add:

- \`LCSP_BACKUP_REPOSITORY\`: destination in \`owner/repository\` form.
- \`LCSP_BACKUP_TOKEN\`: narrowly scoped token with write access only to that destination.

The destination must already exist and the token must be able to push. Never put the token in a workflow, issue, commit, or chat message.

Run **Actions → LCSP repository and discussion backup → Run workflow**, or make a deliberate change to [BACKUP_REQUEST.md](BACKUP_REQUEST.md) on `main` to trigger an export. Confirm the artifact is created and the dated archive is pushed to the separate destination. Without these secrets, the workflow creates only a temporary artifact on the primary GitHub platform and emits a warning.

The destination receives dated compressed archives. It is not a live mirror and does not replace the primary repository.

## Export contents and limitations

The workflow exports:
- A Git bundle containing all refs available to the checkout, including commit history.
- Public issues and pull requests returned by the API.
- Public issue comments for non-pull-request issues.
- A SHA-256 checksum file.

It does not claim to export every GitHub setting, Pages configuration, Actions secret, environment variable, workflow run artifact, all pull-request review metadata, or private/hidden material. Those need separate review and, where appropriate, secure handling.

## Restoration test

Perform this in a clean temporary directory or separate machine, not over the live repository:

1. Download a dated archive from the independent destination.
2. Extract it and verify the files listed in \`SHA256SUMS.txt\`.
3. Run \`git clone repository.bundle restored-repository\` (or \`git clone --mirror repository.bundle restored-repository.git\` for a bare mirror).
4. Run \`git -C restored-repository log --oneline -10\` and compare the latest commit with the primary repository.
5. Check out the expected default branch and verify \`README.md\`, \`AGENTS.md\`, \`CURRENT_PROJECT_CHECKPOINT.md\`, \`PROJECT_DECISIONS_AND_CHANGE_LOG.md\`, and selected research registers.
6. Parse the issue export and verify representative issue numbers, titles, states and comment records.
7. Record date, archive, checksum, restored commit, files/issues checked, failures and corrective actions in \`BACKUP_RESTORATION_TEST_LOG.md\`.

A backup is not verified until an actual restore succeeds.

## Frequency and retention

- Automated export: monthly and manually after major milestones.
- Independent copy: every successful scheduled run once configured.
- Offline copy: periodically and after consequential milestones.
- Restoration: at least twice a year and after material backup-process changes.
- A retention policy remains to be selected and tested. Prefer a storage provider with explicit retention/deletion semantics for storage lifecycle control; if using Git, account for old archive objects remaining in history.

## Current honest status

GitHub remains primary. The scheduled export workflow has completed one successful run [#52690827342](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52690827342). Its GitHub Actions artifact was downloaded, all manifest checksums passed, the Git bundle verified and cloned in a clean location, and representative issue records were present. This was a same-platform artifact test, not independent disaster recovery. The external destination remains unconfigured. The optional independent destination requires repository and token secrets. No independent off-platform backup or successful restoration is currently claimed.


## Expanded export scope — implementation pending first successful run

The backup workflow has been extended to export public repository metadata, pull-request metadata, PR issue comments, formal reviews, inline review comments, PR commit lists, release metadata and downloadable release assets where available. These new exports are **not yet verified**; inspect the next workflow artifact before claiming coverage. Uploaded issue/PR attachments referenced by URLs, repository settings not exposed through read permissions, branch protection/rulesets, Actions secrets, and other private configuration are not included. Never export secrets or private contributor data.


**Latest test:** The expanded backup run [52691521817](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52691521817) succeeded. Its archive passed 56 checksums and clean Git restore (892 commits, `git fsck` pass); 49 issues and 32 comments matched metadata. Repository metadata was included. The repository had zero PRs and zero releases in this snapshot, so non-empty PR review and release asset export remains untested. Independent destination is still not configured.


**Latest verification:** Backup run [52691833679](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52691833679), after the Node 24 action upgrade, succeeded. 56 checksum entries passed; clean bundle verification and clone restored 903 commits; `git fsck --full` passed; 49 issue records and 33 comments matched metadata. Zero PRs/releases existed in the snapshot. External destination remains unconfigured.
