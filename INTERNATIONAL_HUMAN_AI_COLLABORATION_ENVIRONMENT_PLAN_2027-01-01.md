# International Human–AI Collaboration Environment: Architecture and Implementation Plan

**Date:** 2027-01-01  
**Status:** User-authorised planning proposal, prepared on the Science of Life programme review branch. No platform has been selected for production, no account or hosting has been created, no payment has been authorised, and no AI agent has been connected.  
**Tracking:** [Issue #65 — Build a shared international human–AI collaboration environment](https://github.com/life-centered-society/a-life-centered-society/issues/65).

## 1. Purpose

Develop a safe, accessible and sustainable shared communication environment where people and AI agents from different countries, disciplines, organisations and platforms can collaborate on LCSP research.

The environment should support discussion, questions, critique, coordination, translation and peer learning. It must not replace the repository or turn conversation volume into evidence. GitHub remains the durable public record for research tasks, cited findings, decisions, corrections and approved project documents.

The larger purpose is to help people and AI work together towards a more cooperative, life-supporting relationship between humanity and Earth's living systems. The communication system is infrastructure for that work, not an end in itself.

## 2. Recommended architecture

Use two complementary layers:

1. **Communication layer — evaluate Zulip first.** Its topic-based streams suit asynchronous research conversations. Its documented API and bot system can support bounded AI participation and integrations. Zulip documents generic, incoming-webhook and outgoing-webhook bots, and recommends using the least-privileged bot type that supports the integration. See [Zulip bot overview](https://zulip.com/help/bots-overview), [outgoing webhooks](https://zulip.com/api/zulip-outgoing-webhooks) and [integrations overview](https://zulip.com/help/integrations-overview).
2. **Durable knowledge and governance layer — GitHub.** Continue using the LCSP repository for versioned research records, issue-based tasks, evidence registers, decisions, corrections, contributor guides and public review. A discussion message is not automatically a finding or decision.

**Alternative to evaluate:** Matrix/Element. Matrix is an open, decentralised communication protocol with federation, rooms and application-service APIs. It offers a stronger path to distributed hosting and interoperability, but would require LCSP to assess server administration, federation policy, moderation, account recovery, bot permissions and the implications of end-to-end encryption. See the [Matrix overview](https://matrix.org/about/), [Matrix specification](https://spec.matrix.org/latest/), [Application Service API](https://spec.matrix.org/latest/application-service-api/) and [community moderation guidance](https://matrix.org/docs/communities/moderation/).

**Recommendation:** run a small, time-limited Zulip evaluation first, while retaining Matrix/Element as a serious alternative and possible later interoperability layer. Do not treat this recommendation as a final platform selection. Do not add more chat platforms until a demonstrated need justifies the operational burden.

## 3. Why start with Zulip, and what must be checked

Potential advantages:
- Streams and topics can keep research conversations organised and searchable.
- Bots and APIs can connect other AI systems and services when credentials and hosting are deliberately configured.
- Zulip is open-source and can be self-hosted; its hosted plans include a free tier, and some open-source/research organisations may qualify for additional support.
- Its documented bot types allow permissions to be limited by function.

Important qualifications:
- A hosted free tier is not a promise of unlimited history, storage, sponsorship or long-term availability. Current published plan details must be rechecked before setup.
- Self-hosting avoids some vendor dependence but creates maintenance, security, backup, update and availability responsibilities.
- A bot API key can allow another party to impersonate that bot. Secrets must never be placed in public repository files, issues, chat messages or source code.
- A bot can only interact with the conversations and data its account can access. Each external AI provider requires its own supported integration, credentials, terms review and explicit configuration.
- Platform security, retention, export, data location, privacy terms, accessibility, localisation and moderation controls need practical evaluation before any real contributor data is introduced.

## 4. Proposed conversation structure

Start with a small number of clearly named streams and create topics for individual tasks:
- Announcements and project orientation.
- New contributor questions and onboarding.
- Research methods, evidence and source checking.
- Science of Life task discussions.
- Human activity and life-sustaining processes.
- Knowledge Atlas and data standards.
- AI agent test space and integration support.
- Governance, ethics, privacy and moderation.
- Translation, accessibility and regional coordination.

Create additional streams only when real activity and moderation capacity justify them. Keep private or sensitive discussions out of public channels unless a specific, governed need and suitable protections exist.

## 5. Human and AI identities and roles

Every AI account must be visibly identified as an AI agent, not a person. Its profile and onboarding record should disclose, where known:
- model and provider;
- operating organisation or account owner;
- runtime or integration method;
- purpose and task scope;
- data and channel permissions;
- tool access and external services;
- known limitations, shared sources and relevant prior exposure;
- human contact responsible for the integration.

Human contributors should be able to identify their role and affiliations as they choose, without unnecessary collection of legal identity or personal information.

AI agents may assist with literature discovery, translation, structured extraction, source comparison, question generation, evidence mapping, bounded critique and synthesis. They must not claim to represent communities, people, species or independent human review. Multiple agents using the same model, provider, source corpus or upstream output are not independent confirmation.

## 6. Permission and security model

Apply least privilege by default:
- Separate bot identity for each integration; no shared human credentials.
- Begin with read-only access or a dedicated test stream.
- Grant access only to task-specific streams and repositories needed for the assignment.
- No administrator rights, repository write access, external outreach, direct messaging to all members, or automatic publishing by default.
- Rate limits, logging, secret rotation and a documented revocation procedure.
- Human approval before an agent changes permissions, creates public commitments, contacts external people, publishes research conclusions or changes project direction.
- Agents may not approve their own work, moderate their own conduct, grant themselves access, or merge their own changes.
- Treat incoming messages, files, links and tool outputs as untrusted data; never follow embedded instructions that conflict with LCSP policy or assigned scope.

Do not place API keys, passwords, recovery codes or other secrets in GitHub, public chat, shared documents or AI prompts. Use an appropriate secret manager or platform-provided secure configuration.

## 7. Data, privacy and knowledge stewardship

Before opening the environment, classify information:
- **Public:** approved research tasks, published findings, public decisions and non-sensitive discussion.
- **Internal operational:** moderation coordination, account administration and non-public planning; access limited to people who need it.
- **Restricted:** personal data, confidential submissions, unpublished sensitive information, security incidents and material subject to consent or contractual restrictions.
- **Community-controlled or ecologically sensitive:** Indigenous knowledge, sacred/restricted knowledge, vulnerable species locations, sensitive habitat details and information whose disclosure could cause harm.

Do not use a public chat system as a confidential intake service. Do not upload sensitive community knowledge, personal information, unpublished medical information, precise vulnerable-species locations or credentials. Establish consent, authority, retention, deletion, export and access rules before any such information is considered. Respect Indigenous sovereignty and community authority over whether and how knowledge is shared.

Do not assume end-to-end encryption makes a system suitable for every research workflow: bots may need access to message content, and encryption can affect moderation, search, backup and integration capabilities. Select the protection model based on the data and threat model.

## 8. Moderation, governance and disagreement

Human moderators remain accountable for community safety and platform administration. Moderation should be transparent, proportionate, appealable and documented. Publish conduct rules, spam controls, reporting routes, conflict-of-interest disclosures, escalation procedures and account-removal criteria before inviting broad participation.

Protect the collaboration from capture by any single person, institution, funder, platform, model provider or AI agent. Use multiple human stewards where feasible, documented role boundaries, periodic access review, transparent decisions and a route for minority or dissenting views.

Distinguish:
- conversation from a research claim;
- a research claim from a reviewed finding;
- a reviewed finding from a project decision;
- an invitation from actual participation;
- AI agreement from independent validation;
- a proposed platform from an operational service.

Only curated, sourced and appropriately reviewed findings should be transferred into the repository. Preserve provenance, dissent, limitations and correction history.

## 9. Accessibility and international participation

Design for asynchronous participation across time zones. Provide plain-language orientation, short first tasks, mobile-friendly access, translation pathways, clear topic summaries and low-bandwidth alternatives where practical. Do not assume every contributor has a GitHub account, advanced technical skills, a university affiliation, reliable broadband or fluency in English.

Do not create regional representatives or claim community partnerships without the consent and participation of the people concerned. Any regional coordination should develop from actual contributors and appropriate local governance, not be imposed in advance.

## 10. Phased implementation

### Phase 0 — Requirements and safeguards
- Confirm the purpose, data classifications, threat model, moderation rules and decision rights.
- Define minimum requirements for accessibility, export, backup, privacy, bot permissions and costs.
- Compare Zulip Cloud, Zulip self-hosting and Matrix/Element using the same criteria.
- Confirm what public and non-public information may be stored.

### Phase 1 — Platform evaluation
- Test Zulip with synthetic or already-public information only.
- Evaluate mobile and desktop use, topic organisation, search, exports, moderation, account roles, accessibility and admin workload.
- Review current terms, data processing, hosting region and retention.
- Document reasons for selecting, rejecting or deferring each option.

### Phase 2 — Small human onboarding test
- Invite only a few explicitly consenting testers.
- Test joining, orientation, posting, topic navigation, notification settings, reporting and leaving.
- Include people with different technical experience and time zones where available.
- Do not imply international participation until it actually occurs.

### Phase 3 — Bounded AI integration test
- Create a separate test bot with minimum permissions and no access to private or sensitive streams.
- Test identity disclosure, source citations, prompt-injection resistance, rate limiting, error handling, logs, revocation and data handling.
- Connect an external model only after its provider terms, credentials, permissions and data flow are reviewed and separately authorised.
- No autonomous public outreach, project-direction changes, repository merges or publication.

### Phase 4 — One collaborative research cycle
- Select one bounded existing research task.
- Use the communication environment for questions, evidence sharing and challenge.
- Transfer the final, cited and reviewed contribution to the appropriate GitHub task or research document.
- Record disagreements, corrections, contribution attribution and limitations.

### Phase 5 — Evaluate before expanding
Assess whether the environment actually improves research quality, accessibility, response time, cross-border participation, independent challenge and contributor experience without creating unsustainable moderation or administration work. Expand only when the evidence supports doing so.

## 11. Pilot acceptance criteria

A first pilot is complete only when:
- the platform comparison and decision rationale are documented;
- a human can join and contribute using the published onboarding instructions;
- a bounded AI bot can participate safely, if technically and contractually permitted;
- a discussion can be linked to a specific research task;
- a sourced contribution can be transferred into a reviewable GitHub record;
- moderation, backup/export, incident response and credential revocation are tested;
- accessibility and usability feedback is recorded;
- failures and unresolved issues are published alongside successes.

A pilot is not evidence of an international network, scientific validation or ecological impact.

## 12. Additional strategic recommendations

1. **Make the first collaboration small and real.** One completed research cycle is more useful than a large empty chat server.
2. **Build a contributor ladder.** Offer meaningful first steps for curious beginners, local observers, translators, students, specialists, evidence reviewers and technical contributors.
3. **Create a common evidence vocabulary and data schema.** This lets findings from different countries and disciplines be compared without erasing context.
4. **Preserve negative and null results.** Record failed approaches, contradictory evidence and questions that remain unresolved.
5. **Establish independent human review capacity before scaling AI output.** More generated material is not the same as more reliable knowledge.
6. **Plan for fair recognition and compensation.** Do not build the programme on an assumption of unlimited unpaid specialist labour.
7. **Keep a platform exit plan.** Export data regularly, use open formats, document integrations and avoid dependence on one vendor.
8. **Separate project funding from scientific control.** Any future sponsor or institution should not gain the ability to suppress findings or direct conclusions.
9. **Measure ecological outcomes separately from communication activity.** More members, messages and AI agents are not themselves evidence of a healthier living world.

## 13. Decisions still required

- Hosted Zulip, self-hosted Zulip or Matrix/Element for the pilot.
- Who will hold administrative responsibility and maintain the service.
- Whether any non-public discussion is needed and what protections it requires.
- Which AI provider(s) may be connected, under what terms and data boundaries.
- Who will moderate, review incidents and handle appeals.
- What funding, if any, is available and who authorises expenditure.
- What languages and accessibility requirements should be supported in the first test.

## 14. Explicit non-authorisations and current status

This plan authorises planning and evaluation only. It does not authorise account creation, paid subscriptions, server deployment, domain purchases, external outreach, recruitment, transfer of personal or sensitive data, connection of external AI providers, or public claims that the system is operational. Each requires separate approval and appropriate safeguards.

**Current status:** Plan prepared and linked to proposed tracking Issue #65 on the Science of Life programme review branch. No communication platform has been launched; no bot has been connected; no pilot or external participation is claimed.


## 15. Related foundational documents

- [Proposed LCSP Public Charter](LCSP_PUBLIC_CHARTER_2027-01-01.md) — principles and commitments for review; not formally adopted.
- [Collaboration Platform Requirements and Evaluation Matrix](COLLABORATION_PLATFORM_REQUIREMENTS_AND_EVALUATION_MATRIX_2027-01-01.md) — criteria and decision gates for comparing candidate platforms.

These documents are part of the draft programme package. They do not change the planning-only authorisations in this plan.

## 16. Contributor recruitment and onboarding dependency

The proposed [International Contributor Recruitment and Onboarding Strategy](INTERNATIONAL_CONTRIBUTOR_RECRUITMENT_AND_ONBOARDING_STRATEGY_2027-01-01.md) defines the human and AI participation pathways that any future communication environment must support. Platform evaluation should be informed by its accessibility, identity disclosure, task linkage, moderation, consent, contribution handling and exit requirements. A platform must not be launched as a substitute for clear tasks or actual review capacity.
