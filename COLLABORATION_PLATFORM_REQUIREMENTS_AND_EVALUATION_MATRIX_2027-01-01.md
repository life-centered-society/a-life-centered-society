# Collaboration Platform Requirements and Evaluation Matrix

**Date:** 2027-01-01  
**Status:** Proposed evaluation framework. No platform selection or procurement decision has been made.  
**Tracking:** [Issue #65](https://github.com/life-centered-society/a-life-centered-society/issues/65).

## Purpose

Compare candidate communication systems for a safe, accessible, sustainable international human–AI research collaboration. The platform must support communication without replacing LCSP's durable research and governance records.

## Candidates

- **Zulip Cloud:** hosted topic-based communication; assess current free/open-source eligibility, retention, data location, plan limits and terms.
- **Zulip self-hosted:** open-source software under LCSP or trusted administration; assess server operations, patching, backups, monitoring and staffing.
- **Matrix with Element or another client:** decentralised/federated protocol and client ecosystem; assess hosting choices, federation, moderation, bots, encryption and operational complexity.
- **Defer / use GitHub temporarily:** continue with existing public issues while requirements or moderation capacity are insufficient. This is a legitimate option, not a failure.

No candidate is pre-approved. A final selection requires documented evidence and approval.

## Evaluation criteria

Use the following ratings only after hands-on tests and review: **Meets**, **Partly meets**, **Does not meet**, **Unknown / not tested**, or **Not applicable**. Do not infer a score from marketing claims alone.

| Criterion | What must be checked | Why it matters | Minimum expectation |
|---|---|---|---|
| Topic organisation | Streams, rooms, threads, topic search and discoverability | Keeps research discussions coherent | Bounded task discussions can be found and followed |
| Human usability | Mobile and desktop experience, onboarding, notifications, accessibility | Participation across different abilities and devices | New participant can join and contribute without extensive technical help |
| International access | Time-zone support, language interface, translation workflows, low-bandwidth usability | Avoids privileging one country or language | Asynchronous participation works; translation pathway documented |
| AI integration | Documented APIs, bot accounts, webhook support, rate limits and scoped access | Enables cross-provider participation | One test bot can work with least privilege and clear identity |
| Identity and disclosure | Distinguishable human, bot and service identities; profile fields | Prevents impersonation and false representation | AI identity is unambiguous; responsible operator can be identified |
| Permissions | Role controls, private/public boundaries, admin separation, revocation | Limits damage from compromised accounts | No broad or admin bot rights required for basic pilot |
| Privacy and data handling | Terms, data controller/processor roles, retention, deletion, export, hosting region, subprocessors | Contributors need to understand data exposure | No sensitive data introduced before documented assessment |
| Security | MFA, audit logs, secret handling, incident response, vulnerability practices | Protects accounts and research records | Documented credential revocation and incident procedure |
| Moderation | Reporting, spam control, appeals, role separation, moderation logs | Protects contributors and discussion quality | Human moderation can be performed with available capacity |
| Data portability | Full export, open formats, attachments, message history and metadata | Prevents lock-in and supports durable records | Test export and restoration before pilot |
| Reliability | Availability, backups, recovery, update and maintenance process | Research continuity | Named responsible operator and tested backup/restore process |
| Cost and sustainability | Hosting, storage, admin labour, support, usage limits and future pricing | Avoids hidden financial dependency | Pilot cost and recurring workload understood and approved |
| Governance fit | Admin concentration, federation controls, ownership and exit | Prevents platform capture | LCSP can retain governance and move its records |
| Integration with GitHub | Links, notifications, task references and controlled record transfer | Keeps discussion connected to evidence | Human-reviewed path from discussion to repository record |
| Accessibility and inclusion | Screen-reader use, keyboard navigation, language options, account barriers | Broadens participation | Key onboarding and participation tasks tested by users |
| Legal and policy fit | Terms, jurisdiction, data protection obligations, copyright and acceptable use | Reduces legal and ethical risk | Relevant obligations reviewed before launch |

## Suggested weighting for comparison

Weights are a proposed decision aid, not a substitute for minimum safeguards. Score each criterion 1–5 only after evidence is gathered, then multiply by weight. A critical safety or privacy failure cannot be compensated for by a high total score.

| Category | Suggested weight |
|---|---:|
| Privacy, security and permission control | 20% |
| Accessibility and international participation | 15% |
| AI integration and identity transparency | 15% |
| Data portability and exit capability | 10% |
| Moderation and governance fit | 10% |
| Human usability and topic organisation | 10% |
| Reliability and operational burden | 10% |
| Cost and sustainability | 5% |
| GitHub integration | 5% |
| **Total** | **100%** |

## Questions for hands-on testing

1. Can a new human contributor join, understand the purpose and find a research topic?
2. Can a moderator create, archive and search task topics without excessive administration?
3. Can an AI bot post under a clearly labelled identity with only the minimum necessary permissions?
4. Can bot credentials be revoked immediately, and can bot actions be audited?
5. Can a contributor export their own data or understand how it is retained and deleted?
6. Can a complete workspace export be produced and restored?
7. Can users participate asynchronously across time zones and on mobile devices?
8. Can the system support accessible onboarding and translation without exposing restricted material to third parties?
9. Can discussions link to GitHub issues and documents without automatically publishing unreviewed content?
10. Can LCSP leave the platform without losing its substantive records or becoming dependent on one provider?

## Decision gates

### Gate 1 — Requirements approval
Approve data classification, threat model, moderation capacity, accessibility requirements and minimum security controls before selecting a platform.

### Gate 2 — Comparative evidence
Complete current documentation review and hands-on tests for at least Zulip and Matrix/Element, or record why one candidate cannot be tested. Include GitHub-only deferral.

### Gate 3 — Human test
Only after approval, invite a small number of consenting testers using public or synthetic information. Record accessibility, usability and moderation feedback.

### Gate 4 — AI bot test
Only after platform and data-flow approval, create a bounded test bot with separate credentials, least privilege and no sensitive-channel access. Review provider terms before any external model connection.

### Gate 5 — Pilot decision
Proceed only if minimum safeguards, moderation, backup, revocation, export and a clear research use case are demonstrated.

## Current comparison status

| Candidate | Desk review | Hands-on test | Operational status |
|---|---|---|---|
| Zulip Cloud | Preliminary | Not performed | Not configured |
| Zulip self-hosted | Preliminary | Not performed | Not deployed |
| Matrix / Element | Preliminary | Not performed | Not configured |
| GitHub-only interim approach | Existing use | Existing public issue workflow; no new pilot | Available as current interim route |

## Decision record

The current provisional recommendation is to evaluate Zulip first because its topic-based design and documented bot/API support appear well aligned with bounded research discussions. Matrix/Element remains a serious decentralised alternative. GitHub remains the durable record and can remain the interim communication route until capacity and safeguards are ready.

This is not a final platform selection. No account, server, domain, subscription, bot, external provider integration, outreach or pilot is authorised by this matrix. Each requires a separate approval and appropriate safeguards.
