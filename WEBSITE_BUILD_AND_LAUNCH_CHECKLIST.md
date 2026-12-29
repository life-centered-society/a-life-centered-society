# Public Website Build and Launch Checklist

## Current implementation status

A first static website implementation has been added under `site/`:

- `site/index.html` — semantic, responsive public landing page.
- `site/styles.css` — lightweight responsive styles, visible keyboard focus, skip link, and reduced-motion support.

This is a prepared site source, **not a published or verified live website**. The repository is public, but a GitHub Pages deployment has not been configured or confirmed. No custom domain has been purchased or configured.

## Launch requirements

### Before public launch

- [ ] Confirm the GitHub Pages publishing source or approved static hosting provider.
- [ ] Enable and verify HTTPS.
- [ ] Check the deployed site on mobile, desktop, keyboard-only navigation, and a screen reader.
- [ ] Check every link and page title/description after deployment.
- [ ] Confirm that the public project contact route is usable and monitored.
- [ ] Add a non-GitHub contribution route before describing participation as fully accessible without GitHub.
- [ ] Publish a clear privacy notice explaining what is and is not collected. Do not solicit sensitive personal information through public forms or issue trackers.
- [ ] Establish who will review submissions, response expectations, moderation boundaries, and how corrections or harmful content are handled.
- [ ] Confirm the public progress/status page accurately distinguishes drafts, evidence, proposals, and verified outcomes.
- [ ] Invite independent accessibility and plain-language review.

### Accessibility and inclusion

- Use semantic headings and landmarks; preserve keyboard access and visible focus.
- Maintain readable contrast, responsive text, and a mobile-friendly layout.
- Respect reduced-motion preferences.
- Avoid requiring accounts or specialist vocabulary wherever possible.
- Provide a clear route for people who cannot use GitHub; do not claim this exists until it is operational.
- Offer contribution formats that do not require a complete proposal or extensive unpaid work.

### Ethical and governance checks

- Keep foundational commitments visible while making clear that methods and applications remain open to scrutiny and revision.
- Do not claim public consensus, community consent, partnership, validation, or endorsements without evidence.
- Do not publish confidential, sensitive, or identifying information about contributors or affected communities.
- Do not imply AI agents have human lived experience, consent, or authority.
- Explain how submissions are acknowledged, reviewed, credited, challenged, corrected, deferred, or declined.
- Avoid creating an unaccountable central gatekeeper or a single point of control.

## Deployment decision

The current repository connection can create and verify source files, but it has not confirmed a configured Pages site or provided a verified deployment action. A repository administrator must enable/configure Pages or select another host. Do not tell the public the website is live until the exact published URL is independently opened and checked.

## Next practical steps

1. Verify GitHub Pages configuration and available deployment permissions.
2. Configure a deployment workflow or source only after confirming the repository settings path.
3. Deploy to a temporary GitHub Pages URL before considering a custom domain.
4. Verify the live site and all links.
5. Establish a non-GitHub contact/contribution route and moderation/privacy arrangements.
6. Then submit the verified public website URL to appropriate directories and update outreach materials.

## Update — 2026-12-29

- Added `.github/workflows/deploy-pages.yml`, a free GitHub Actions workflow that packages the static `site/` directory and attempts to enable/configure GitHub Pages before deployment.
- GitHub recognizes the workflow as active (workflow ID 473599313).
- At the time of this check, the repository's Actions runs endpoint returned zero workflow runs. No deployment has therefore been confirmed, and no live URL is being claimed.
- The workflow requires a successful run with the repository's actual Actions permissions and Pages enablement. If it does not trigger automatically, a repository administrator must run it manually from the Actions tab or use the repository settings.
- Verified that the landing page's referenced `CONTRIBUTING.md` file exists. Further deployed-site link, mobile, keyboard, and screen-reader checks remain outstanding.

### Deployment diagnostic — Actions run 52627289567

- The workflow did trigger. Its build job succeeded and uploaded the static-site artifact.
- The deploy job failed at `actions/configure-pages@v5`: GitHub returned `Resource not accessible by integration` when the workflow attempted to create the Pages site. The linked GitHub integration does not have the required repository administration permission to enable Pages.
- This is a permissions/configuration boundary, not a site-build failure. No live site was deployed.
- Required repository-owner action: open **Settings → Pages** for this repository and select **GitHub Actions** as the Build and deployment source (or otherwise enable Pages for this repository). Save the setting.
- After Pages is enabled, trigger the existing **Deploy LCSP website** workflow again from the repository's **Actions** tab using **Run workflow**. Then verify a successful deploy job and open the exact URL shown by the deployment.
- Do not purchase a domain or enable any paid service; the intended initial hosting is GitHub Pages at no cost.


### Deployment verification — 2026-12-29

- GitHub Pages was enabled with **GitHub Actions** as the source.
- The existing deployment workflow was rerun. The build and deployment jobs both completed successfully.
- The deployed page was opened successfully in a mobile browser; a screenshot supplied by the project owner shows the landing page rendered at the public GitHub Pages host.
- Verified public URL: https://life-centered-society.github.io/a-life-centered-society/
- Deployment is therefore confirmed. The earlier permission failure is a resolved historical diagnostic, not the current deployment status.
- Still required: test every navigation and content link, inspect mobile layouts at additional sizes, perform keyboard and screen-reader checks, review contrast and reduced-motion behavior, and verify that participation instructions work as described.
- The current public contribution route remains GitHub-based. Do not imply that a non-GitHub route, privacy/moderation service, or staffed response process is already operational.
