# LCSP Backup and Restoration Runbook

**Status:** Same-platform archive integrity and Git restoration have been tested successfully. Off-platform backup and restoration are not yet configured or verified.

## 1. Backup layers

1. **Primary:** the public LCSP GitHub repository.
2. **Temporary export:** a monthly and manually triggerable GitHub Actions workflow packages Git history, public issue records and discussions, PR records/reviews where present, release metadata/assets where present, repository metadata and checksums. Its artifact expires after 90 days and remains on GitHub. It is a convenience export, not an independent backup.
3. **Separate repository copy:** the workflow can push a dated archive to another GitHub repository when configured. This adds an administrative boundary but is still on the GitHub platform; it is not provider-level independence.
4. **Off-platform copy:** not yet configured. Use a separately controlled provider/account (for example, Dropbox or Box) with separate recovery credentials.
5. **Offline copy:** periodically download a dated archive to storage controlled independently of the GitHub account.

Never store credentials, access tokens, private contributor information, or confidential material in the public repository or archive.

## 2. Current backup workflow

Workflow: [LCSP repository and discussion backup](.github/workflows/repository-backup.yml).

It runs monthly and can be triggered manually from GitHub Actions. A deliberate change to [BACKUP_REQUEST.md](BACKUP_REQUEST.md) on `main` also triggers an export.

The workflow currently exports:
- A Git bundle containing all refs available to the checkout and complete Git history.
- Public repository metadata.
- Public issues and public issue comments.
- Pull-request metadata, PR issue comments, formal reviews, inline review comments and PR commit lists.
- Release metadata and downloadable release assets where available.
- SHA-256 checksums for archive contents.

The latest inspected snapshots contained 49 issues and no pull requests or releases. Therefore the PR review/comment and release-asset paths have not yet been tested with non-empty records. Their presence in the workflow is not proof that non-empty exports work.

## 3. Optional separate GitHub repository destination

This provides a second repository copy but remains on GitHub. Do not describe it as an off-platform or provider-independent backup.

Create a separate, preferably private repository for dated backup archives. Prefer a different account or organization with separate recovery credentials and administrators.

In the primary repository's **Settings → Secrets and variables → Actions**, add:
- `LCSP_BACKUP_REPOSITORY`: destination in `owner/repository` form.
- `LCSP_BACKUP_TOKEN`: narrowly scoped token with write access only to that destination.

The destination must already exist and the token must be able to push. Never put the token in a workflow, issue, commit, or chat message.

After configuration, run the backup workflow and verify that the dated archive is pushed to the destination. The current workflow does not automatically enforce storage retention. If the destination is Git, deleting an archive from the latest tree does not erase its old Git objects. Define and test a retention policy separately.

## 4. Off-platform destination

No Dropbox, Box, object-storage or other non-GitHub destination is configured yet. A connected cloud-storage provider can be used for a manually uploaded copy, but a recurring automated off-platform backup requires a suitable API integration and securely stored, least-privilege credentials. Do not paste tokens into chat or commit them to the repository.

The GitHub Actions artifact alone does not protect against loss of the GitHub account or platform.

## 5. Restoration procedure

Perform restoration in a clean temporary directory or separate machine, never over the live repository:

1. Download a dated archive from the destination being tested.
2. Extract it and verify every file listed in `SHA256SUMS.txt`.
3. Verify the Git bundle in a clean bare repository, then clone it:
   ```sh
   git init --bare bundle-verify.git
   git -C bundle-verify.git bundle verify /path/to/repository.bundle
   git clone /path/to/repository.bundle restored-repository
   ```
4. Run `git -C restored-repository fsck --full`.
5. Compare restored HEAD with the source commit recorded in the test log.
6. Verify key files: `README.md`, `AGENTS.md`, `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_DECISIONS_AND_CHANGE_LOG.md`, and selected research registers.
7. Parse issue/PR/release exports and compare per-record counts with the metadata included in the same archive.
8. Record the date, source commit, destination, archive name, checksum results, restored commit, record counts, omissions, failures and corrective actions in `BACKUP_RESTORATION_TEST_LOG.md`.

A backup is not verified until an actual restore succeeds from the destination whose independence is being claimed.

## 6. Export limitations

The workflow does **not** currently claim to export:
- Repository settings, branch protection, rulesets, webhooks, environments, variables or Actions secrets.
- GitHub Pages state beyond source/configuration held in the repository.
- All workflow-run artifacts or logs.
- Binary attachments uploaded to issue/PR discussions (the JSON exports may preserve their URLs, not the files themselves).
- Private/hidden records or confidential contributor information.

Secrets must never be exported. Some platform settings require separate administrative permissions and a separate secure recovery process.

## 7. Frequency and retention

- Automated export: monthly and manually after major milestones.
- Off-platform copy: each successful scheduled run once configured.
- Offline copy: periodically and after consequential milestones.
- Restoration: at least twice a year and after material backup-process changes.
- Retention: still to be selected and tested. Prefer storage with explicit retention/deletion semantics.

## 8. Verified status — 2026-12-30 UTC / 2026-12-29 local

Six same-platform backup tests are recorded in [BACKUP_RESTORATION_TEST_LOG.md](BACKUP_RESTORATION_TEST_LOG.md). The latest, [run 52693890869](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52693890869), completed successfully:
- All 56 inner SHA-256 manifest entries passed.
- The Git bundle verified in a clean bare repository.
- A clean clone restored 955 commits and passed `git fsck --full`.
- Restored HEAD matched the source commit.
- 49 public issue records and 38 comments were exported; per-issue comment counts matched issue metadata.
- Public repository metadata was included.
- The restored repository contained the continuity checker, contribution-record checker, both workflows, current checkpoint/dashboard, contribution register and agent instructions.
- The snapshot contained zero PRs and zero releases, so non-empty PR/review and release-asset export has not been validated.
- The external destination step was skipped because destination secrets are not configured.

**Conclusion:** Same-platform archive integrity and Git restoration are verified. Off-platform backup, off-platform restoration, non-empty PR/release exports, and full GitHub platform-settings recovery remain unverified.
