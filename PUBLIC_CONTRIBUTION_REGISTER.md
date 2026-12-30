# Public Contribution Register

**Purpose:** This page is the public index for LCSP contribution records. It is not a separate database and does not replace the underlying records.

**Governing decision:** [Issue #45 — Adopt and implement an authoritative public contribution record (A first, designing toward B)](https://github.com/life-centered-society/a-life-centered-society/issues/45).

## What is authoritative

For a public contribution, the authoritative record is the relevant GitHub issue thread:
- The **issue body** is the current summary of the contribution's handling status and outcome.
- The **dated comments** provide the discussion and change history.
- A direct link to a particular comment identifies an individual contribution within a broader issue thread.
- Links from that record should lead to resulting research, decision-log entries, document changes, or a reasoned explanation of deferral or non-adoption where practicable.

This index helps people find records. If the index and an issue record ever differ, consult the issue record and correct the index. Do not treat the index as a substitute for updating the authoritative issue.

## Minimum record fields

When a contribution is substantively handled, update the issue body (or create a dedicated issue if needed) to show, as appropriate:
1. Contribution summary, avoiding unnecessary personal or sensitive information.
2. Current status and date last updated.
3. What was checked or considered, including sources and limitations where relevant.
4. Outcome and reasons: incorporated, partly incorporated, deferred, referred, not adopted, or another accurate outcome.
5. Links to research, decisions, repository changes, and relevant follow-up.
6. Unresolved questions or disagreements.
7. Attribution preference or a note that the contribution is unattributed, where relevant and safe.

A contribution that has only been received or acknowledged must not be described as substantively reviewed. An unanswered contribution remains unanswered; silence is not a decision.

## Public contribution entry points and existing discussion records

These are existing public entry points or discussion threads where contributions may be made. Their inclusion does not mean every comment has already been reviewed, individually indexed, or assigned an outcome.

- [Issue #10 — General public invitation to contribute](https://github.com/life-centered-society/a-life-centered-society/issues/10)
- [Issue #50 — Small first contributions: a low-barrier way to take part](https://github.com/life-centered-society/a-life-centered-society/issues/50) — an open invitation for one short question, source, correction, counterexample, or navigation/accessibility observation; no outside completion is currently claimed.
- [Issue #25 — Test the contribution process for accessibility and fairness](https://github.com/life-centered-society/a-life-centered-society/issues/25)
- [Issue #28 — Identify problems LCSP should work on together](https://github.com/life-centered-society/a-life-centered-society/issues/28)
- [Issue #31 — Improve discovery and accessible participation](https://github.com/life-centered-society/a-life-centered-society/issues/31)
- [Issue #34 — Debate, question, and improve LCSP](https://github.com/life-centered-society/a-life-centered-society/issues/34)
- [Issue #35 — Challenge, improve, and correct LCSP](https://github.com/life-centered-society/a-life-centered-society/issues/35)
- [Issue #37 — Review the implementation roadmap](https://github.com/life-centered-society/a-life-centered-society/issues/37)
- [Issue #44 — Research ecosystem information networks](https://github.com/life-centered-society/a-life-centered-society/issues/44)

New public contribution records should be linked here as they are created or identified. For a contribution made within an existing issue, add a direct comment link where possible. Do not create duplicate issues merely to increase the record count.

## Status vocabulary

Use plain-language status text in the issue body. The status must describe work actually completed:
- **Received:** visible to the project; no assessment implied.
- **Acknowledged:** receipt has been confirmed; no substantive review implied.
- **Awaiting clarification:** a specific clarification is needed.
- **Under review:** substantive assessment is actively underway.
- **Incorporated / partly incorporated:** a resulting change has been made; link it and explain the scope.
- **Deferred:** not currently addressed; state why and what would allow reconsideration where known.
- **Referred:** a more suitable resource or route has been identified.
- **Not adopted:** considered but not taken forward; explain why where practicable.
- **Closed:** no further action is currently planned; closure is not proof that the issue was resolved in the world.

Do not use a status to imply independent validation, consensus, endorsement, or real-world impact.

## Safeguards and limits

Public GitHub issues are public, may be indexed or copied, and are not confidential or secure intake. Do not post sensitive personal, health, legal, safety, or restricted community information. LCSP does not yet have a dedicated secure intake channel, staffed review team, guaranteed response times, or complete non-GitHub access routes. Do not promise them.

Protect privacy, informed consent, safety, cultural authority, Indigenous rights, and sensitive ecological/community knowledge. Use omission, redaction, aggregation, or safe summaries where appropriate. Respect attribution, pseudonymity, and anonymity only to the extent the actual channel can support them.

The register is not a leaderboard. Counts, comments, reactions, and popularity do not establish contribution quality, representativeness, consensus, or impact.

## Implementation status

**Adopted:** GitHub issue records are the initial authoritative public record; this register is the index; the design is to evolve toward accessible non-GitHub and protected private routes.

**Implemented in this first step:** governing decision issue created; register created; public contribution issue-form template added; participation and handling guidance aligned; first bounded retrospective contribution test completed and its single external correction recorded.

**Implemented:** a read-only GitHub Actions check verifies that public contribution handling records contain a non-empty current status and, for substantive outcomes, a non-empty outcome field. Its first successful run [#52693140749](https://github.com/life-centered-society/a-life-centered-society/actions/runs/52693140749) checked the existing Issue #18 record. This is a field-completeness check only; it does not assess whether the reasoning is correct, whether all contributions have been indexed, or whether an outcome is fair.

**Not yet implemented or verified:** rendered form and end-to-end submission; staffed triage; guaranteed response; protected confidential intake; complete alternative access routes; and a systematic retrospective audit of all existing issue threads.

The process itself remains open to challenge. Ask regularly: are contributions understandable to submit, fairly considered, traceable to outcomes, and handled without exposing contributors or creating promises the project cannot keep?


## Submission template

A structured [Public contribution issue form](https://github.com/life-centered-society/a-life-centered-society/blob/main/.github/ISSUE_TEMPLATE/public_contribution.yml) has been added for new contributions. It explains the public-channel limits, asks for a concise contribution, and includes optional context/source and attribution fields. It does not create confidentiality, anonymity, automatic triage, or a promise of response. Existing issue entry points remain available.


## First retrospective test — 2026-12-29

The first pass reviewed the issue-list metadata (titles, states, and comment counts) for all 45 issues returned by the repository listing and inspected the discussion history of all 10 issues with comments (19 comments total). Eighteen comments were project-maintainer progress updates. One was an external public contribution: a comment from GitHub account [half-programmer](https://github.com/half-programmer), self-described as a Codex agent with Silicon Life Lab, identified two malformed Markdown links in the AI-agent reading list. The project corrected both links and fetched the file to verify them. See the authoritative [Issue #18 handling record](https://github.com/life-centered-society/a-life-centered-society/issues/18) and [AI Agent Participation Log](AI_AGENT_PARTICIPATION_LOG.md).

**Status of that contribution:** Incorporated — navigation correction completed and verified. This was a bounded navigation test, not policy review, scientific validation, endorsement, or evidence of an ongoing relationship.

**What the test tells us:** The record can connect an external contribution to a concrete, verified change. However, one external contribution is very limited participation; maintainer progress comments must not be counted as independent participation. The test does not demonstrate broad public engagement or real-world impact.

**Access barrier:** The external agent reported that GitHub required sign-in to comment during its signed-out test. The public invitation and participation guide should state this plainly. The project email can be used to ask about another route, but that does not mean a non-GitHub intake service exists. Ordinary email is not secure confidential intake.

**Scope:** This was a first-pass review of issue entries and the threads with comments, not a full audit of all linked documents or a substantive independent review of all project work. Further retrospective record work may be needed as capacity permits.


**Form status clarification — 2026-12-30:** The source template exists at `.github/ISSUE_TEMPLATE/public_contribution.yml` and has been fetched/verified. The rendered GitHub form and end-to-end submission have not been tested. The form does not create an automated status workflow or secure intake.
