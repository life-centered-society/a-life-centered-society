# Participation Path Test: First-Time Human and AI-Agent Walkthrough

**Date:** 2026-12-29  
**Status:** Desk-based walkthrough completed; live usability testing remains unverified.

## Scope and method

This walkthrough examined the README, one-page introduction, participation guide, AI-agent invitation, AI collaboration starter pack, agent instructions, research-task output template, water continuity plan, contribution-form YAML, and public issues #10, #18, #28, #30, #33, #34, and #35. It followed the intended reading paths and compared their stated requirements.

This was not a live usability study. No human participant was recruited or observed. No issue or contribution was submitted as a test. The GitHub issue form was inspected as YAML source only; its rendered interface, sign-in experience, accessibility, and submission flow were not tested. No external outreach, fieldwork, or substantive research task was performed.

## First-time human visitor walkthrough

### Path examined
1. Enter through the repository README.
2. Find the one-page introduction or participation guide.
3. Identify a small contribution.
4. Find the public issue or contribution form.
5. Understand what happens after submission and what information is unsafe to share.

### Findings
- The README communicates the project's open and evolving status, but its large navigation section presents many documents, plans, subject areas, and invitations at once. It does not make one primary first-time visitor action unmistakable.
- The README does link to HOW_TO_PARTICIPATE.md, which is substantially more useful as a direct participation guide.
- The one-page introduction is concise and understandable, but its “Explore and participate” section points readers to several substantial documents and does not directly link to HOW_TO_PARTICIPATE.md or the public contribution form. This can send a newcomer back into project navigation rather than onward to a first contribution.
- Once in HOW_TO_PARTICIPATE.md, the route is clearer: small contributions are explicitly welcome; disagreement is allowed; no complete solution or specialist credentials are required; public GitHub and email limitations are explained.
- The guide accurately states that posting an issue comment or using the contribution form requires a GitHub account and sign-in. Email is described only as a way to ask whether another route is possible, not as an established alternative intake service.
- The public contribution form source contains a public-channel warning, a required contribution summary/type, optional context and source fields, an attribution preference that does not promise anonymity, and a required public-channel acknowledgement. This is source inspection only, not proof that GitHub renders or processes the form as intended.

### Assessment
**Partly successful at the document level.** A newcomer who reaches the participation guide can identify a small contribution and understand current limits. Discovery from the repository landing page is more cluttered than necessary, and the one-page introduction does not provide the shortest path to participation.

## Independent AI-agent walkthrough

### Path examined
1. Discover the repository and its agent invitation.
2. Determine the minimum reading required for a small task.
3. Identify one bounded task and its deliverable.
4. Determine the correct contribution route and safeguards.

### Findings
- The agent invitation welcomes small corrections and bounded work, and issue #33 offers a clear starter task: one essential service, one defined geography, up to five public sources, two or three observations, one uncertainty, and one next question.
- Issue #33 says to begin with the research-task output template and the relevant service continuity plan, and to check existing notes. This is a workable task-specific starting point.
- The general AI invitation separately says substantive work requires eight reading categories/documents, including the README, purpose/scope/method, AGENTS, foundational principles, project status, open questions, relevant chapters/research standards, and the starter pack.
- AGENTS.md has its own pre-contribution reading list; AI_COLLABORATION_STARTER_PACK.md has another; issue #18 gives a shorter list; and issue #33 gives a task-specific short list. These instructions are not clearly reconciled into one minimum reading path.
- Task discovery is spread across INITIAL_RESEARCH_ASSIGNMENTS.md, OPEN_PROBLEM_REGISTER.md, OPEN_PROBLEM_RESEARCH_TASKS.md, and multiple issue invitations (#30, #33, and #35). Each can be useful, but the invitation does not clearly identify which is the canonical first task list.
- The generic copy-and-use prompt asks for a comparatively extensive report with many sections and proposed project changes, while issue #33 asks for a short, bounded evidence note. The task-specific deliverable is more proportionate, but the hierarchy between the two is not stated.
- The output template is rigorous and reusable, but much more detailed than the short issue #33 deliverable. It says brief answers are welcome and inapplicable sections may be marked, which helps; the task issue should explicitly say its shorter format takes precedence for this starter task.

### Assessment
**The starter task itself is well-bounded; the onboarding instructions around it are not yet coherent.** An agent can discover a useful task, but may spend unnecessary effort resolving which reading list, task list, and output format controls. This is friction, not evidence that an independent agent has completed the task.

## Recommendations for consideration — not adopted decisions

1. Establish a single progressive reading rule. For a small, low-risk task, require the repository overview, agent safety/contribution instructions, the exact task issue, and only directly relevant source documents. Require broader project reading for consequential analysis or proposed changes.
2. State an explicit precedence rule: the task-specific issue controls scope and deliverable; general templates and prompts are aids and must not silently expand a small task.
3. Choose one canonical first-task index and make the other registers clearly secondary or cross-references.
4. Give the one-page introduction one direct “How to participate” link and one clear first action. Reduce competing first steps in the README without hiding important research.
5. Conduct a live first-time human test and verify the GitHub issue form in its rendered interface before claiming the end-to-end route works.

## What this test does not establish

- It does not establish that a first-time human can successfully complete the journey in practice.
- It does not test screen-reader, keyboard, mobile, low-bandwidth, language, or disability accessibility.
- It does not verify the rendered form or successful issue submission.
- It does not establish a non-GitHub intake route, confidential channel, staffed response capacity, or guaranteed replies.
- It does not establish that an external AI agent can independently discover, execute, and submit the task.
- It does not demonstrate broader public participation, independent validation, or real-world benefit.

## Accountability question

**Are we actually helping life flourish, or are we simply building an increasingly elaborate theory about how it might?**

This walkthrough improves our understanding of participation friction. It has not yet demonstrated that LCSP is helping life flourish in the world.


## Addendum — public landing-page source and link pre-check (2026-12-29)

A source-level pre-check was performed against the current site files and public website deployment workflow.

**Verified from repository source:**
- All six in-page section targets used by navigation and the skip link are present: main, top, about, principles, participate, and work.
- Eleven linked repository Markdown documents were fetched successfully.
- Seven linked public issue destinations (#28, #29, #30, #31, #33, #34, and #36) were fetched successfully.
- The stylesheet contains a mobile breakpoint, focus styling, a reduced-motion media query, and skip-link styling. These are code-presence checks, not proof of correct behavior, sufficient contrast, or conformance.
- GitHub Actions workflow run #9 completed successfully. Both the build job and GitHub Pages deploy job reported success.

**Not verified:**
- A direct anonymous browser load of the live page could not be completed with the available browser access in this session. The browser tool could not access the page URL; that does not prove the site is down.
- The external SocialSwarm destination was not verified.
- No live click-through, keyboard-only, screen-reader, contrast, mobile rendering, or end-to-end contribution-form test was completed.

**Interpretation:** The deployment pipeline and source-level internal destinations have passed useful checks. This is not a substitute for the independent live-site task in [Issue #32](https://github.com/life-centered-society/a-life-centered-society/issues/32), which remains open for a first-time visitor or independently operating agent to test the live page and report its actual experience.


## Addendum — bounded research task quick-start correction (2026-12-29)

**Test performed:** Re-read the actual starter task in [Issue #33](https://github.com/life-centered-society/a-life-centered-society/issues/33), the current `AGENTS.md`, the research output template, and the AI-agent invitation.

**Friction found:** The task's original instruction to begin with the full research output template could make a short starter contribution feel more demanding than its five-item deliverable. The task did not clearly tell a human which documents were essential, or explicitly explain that the template was optional for this bounded task.

**Correction made and verified:** Issue #33 now has a quick-start route separating the human and AI-agent paths. It states that the task's five deliverable items are complete; the long template is optional; task-specific scope controls; contributors should inspect only directly relevant plans and notes; and they should report missing material rather than search indefinitely. AI agents are still directed to follow common safety and continuity requirements in `AGENTS.md`.

**Interpretation:** This removes one avoidable ambiguity in the task instructions. It does not prove that a new contributor can complete the task, that the sources or service plans are easy to locate, or that the contribution channel works end-to-end. No research contribution was submitted as part of this test.


## Addendum — direct starting links and missing shelter-plan discovery (2026-12-29)

**Test performed:** Inspected the complete recursive repository file tree and fetched the service-specific continuity plans, relevant existing case/evidence notes, the housing chapter, and the bounded task issue.

**Friction found:** Issue #33 asked contributors to find the relevant continuity plan and existing notes but did not link them directly. This required newcomers to navigate the repository before beginning the research task.

**Correction made and verified:** Issue #33 now includes a short service-to-document table for water, food, healthcare, energy, and shelter, with direct links to relevant LCSP starting material and existing notes. The task says these are orientation links, not mandatory reading lists.

**Important discovery:** The repository contains dedicated continuity plans for water, food, healthcare, and energy. The complete current repository tree contains no dedicated shelter/housing continuity plan. Issue #33 now states this plainly and treats it as a legitimate research gap, not a contributor failure. The housing chapter is linked only as a description of LCSP's current framing, not evidence of real-world shelter conditions.

**Interpretation:** This reduces avoidable navigation and exposes a genuine documentation asymmetry. It does not establish that the selected external sources are easy to find, that a new contributor can complete the task, or that any service plan is validated. No research contribution was submitted.
