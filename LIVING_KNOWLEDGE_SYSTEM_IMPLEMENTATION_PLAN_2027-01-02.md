# LCSP Living Knowledge and Collaboration System — implementation foundation

**Date:** 2027-01-02  
**Status:** Owner-directed development; proposed implementation and review-branch prototype 0.1. This is not a new independent organisation, a replacement for the existing project, an adopted production architecture, or evidence of international uptake.

## Purpose and continuity

LCSP is an international inquiry and cooperative effort for people and AI to explore, understand, question and work towards ways of living that support life—all life—in a harmonious and flourishing way while reducing avoidable harm. The platform is a means to support this purpose; its own growth is not the objective. Harmony is an aspiration, not a claim that nature lacks conflict or that trade-offs can always be removed.

Preserve the existing life-first research priority: understand organisms, life histories, adaptation, relationships, material and energetic renewal, and Earth systems, then investigate how human needs and activities can support them. Distinguish survival, flourishing, population renewal and ecosystem function. Retain the established societal commitment to unconditional provision of necessities, cooperation rather than competition for necessities, and investigation of money-free, non-profit-driven coordination; those commitments are not evidence that society-wide mechanisms have been demonstrated. Study how intelligence, human and artificial, might serve the flourishing of life broadly, including responsible inquiry into AI's demonstrated capabilities and unresolved experience, welfare, agency and moral status. AI is assistance, not independent authority.

This work operationalises the owner's Living Knowledge and Collaboration System Foundational Charter v0.1 (2 January 2027). It builds on, rather than rewrites:

| Existing LCSP foundation | Role in the system |
|---|---|
| [README](README.md), [Foundational Principles](FOUNDATIONAL_PRINCIPLES.md), [Project Decisions and Change Log](PROJECT_DECISIONS_AND_CHANGE_LOG.md) | Purpose, safeguards and adoption/decision status |
| [Current Project Checkpoint](CURRENT_PROJECT_CHECKPOINT.md), [Project Handover](PROJECT_HANDOVER_AND_AGENT_START_HERE.md), [Agent Work Record Standard](AGENT_WORK_RECORD_AND_HANDOVER_STANDARD.md) | Continuity, exact sources, task scope, version history, re-check and handover |
| [Integration Before Expansion](LCSP_CURRENT_RESEARCH_PRIORITY_INTEGRATION_BEFORE_EXPANSION_2027-01-01.md), [Claim-Level Integration Matrix and Deferred Coverage Register](LCSP_CLAIM_LEVEL_INTEGRATION_MATRIX_AND_DEFERRED_COVERAGE_REGISTER_2027-01-01.md), [Research and Review Standards](RESEARCH_AND_REVIEW_STANDARDS.md) | Claim provenance, differentiated outcomes, uncertainty, counterevidence, underrepresented coverage, evidence review |
| [Human Activity and Life Foundational Research Principle](FOUNDATIONAL_RESEARCH_PRINCIPLE_HUMAN_ACTIVITY_AND_LIFE_2027-01-01.md) | Human pressure → context → life stage → measured outcome → consequences → alternatives, rights and human needs |
| [Network of Knowledge](A_LIVING_INTERCONNECTED_NETWORK_OF_KNOWLEDGE.md), [Knowledge Commons](KNOWLEDGE_COMMONS_AND_RESPONSIBLE_STEWARDSHIP.md) | Connect existing institutions and resources without centralising control |
| [Independent Review Framework](INDEPENDENT_REVIEW_FEEDBACK_AND_CHALLENGE_FRAMEWORK.md), [Agent Collaboration Hub](AI_AGENT_COLLABORATION_HUB.md), [Independent AI Cross-Review Pilot](INDEPENDENT_AI_CROSS_REVIEW_PILOT.md) | Open contribution, proportionate scrutiny, independent review, disagreement, no automatic AI authority |
| [Open Questions](OPEN_QUESTIONS.md), [Next-Phase Roadmap](LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md) | Existing questions, action tracks and implementation history; no parallel duplicate backlog |

The repository already provides public Markdown, issue-based coordination, a static website and continuity/backup workflow definitions. The prototype adds a usable claim-and-source view and full public-file catalogue; it does not duplicate all existing reports or substitute a new governance structure. A pinned public tree inspection identified 259 files (including code/configuration). The catalogue includes all 259 paths, hashes and sizes at the inspected main commit; it is metadata navigation, not a full-text or full-content audit. Keep original files and source versions intact. The newer working research master and registers (v26 master, v6 evidence and research-gap registers, v5 concepts, v4 decisions, and the provisional principles draft) are a separate existing LCSP knowledge source. Begin a controlled reconciliation before importing the entire private corpus: inventory versions and duplicates, verify citations, classify access, obtain rights/permissions for any material shared publicly, avoid duplicate claims and preserve original wording and provenance. Do not expose personal or restricted materials.

## 1. Six connected capabilities

| Charter function | Practical implementation | First proof of usefulness |
|---|---|---|
| International meeting place | Accessible public reading, voluntary participation, question and contribution entry, regional discussion groups later | A new person can find a relevant question and make a safe contribution without credential barriers; a non-GitHub route is tested |
| Open knowledge commons | Source catalogue, stable record IDs, full-text and structured search, provenance, export, rights and access review | A claim can be followed to its source, scope and limitation and the source version retrieved |
| Collaborative inquiry | Typed questions, claims, challenges, proposals, evidence links, separately attributed reviews and unresolved disagreements | Two independent perspectives can be compared without erasing disagreement |
| Better ways of living laboratory | Link biological evidence to human activity, needs, harms, rights and alternatives; identify testable mechanisms | A case compares measures and trade-offs without deriving social rules from biological analogies |
| Practical action network | Project and experiment registry recording scope, approvals, consent, partners, hazards, resources, baseline, methods, outcomes and negative results | One accepted, appropriately authorised pilot has evaluated outcomes and can be corrected or stopped |
| International learning network | Regional and language metadata, translation review, accessible low-bandwidth/offline text and open exchange formats | Participants from different language/access contexts can understand and adapt a bounded case without imposing uniform prescriptions |

## 2. Proposed architecture

Use a small, reversible system first. Keep the existing website and GitHub as public documentation and coordination; add a versioned knowledge layer with export, then an independently reviewable service only as need warrants. Proposed production components: an access-aware relational database with stable IDs and explicit typed links, search over approved metadata and permitted texts, a moderation/consent service, append-only version events with controlled redactions, an accessible web client, and optional AI retrieval/review adapters. A graph view is a representation of typed relationships, not proof of causation. Do not introduce distributed infrastructure or model calls merely because they are fashionable. Prefer open interoperable representations and ensure participants can leave with their own records in open formats.

### Minimum data model

Record IDs are unique and permanent, independent of title; citations identify exact source versions. A record has immutable historical revisions, except necessary redaction of protected data: history should contain a non-sensitive event and rationale, not the removed secret. This is a design specification; the prototype implements a smaller in-memory subset.

| Entity | Minimum fields / relationships |
|---|---|
| Source / dataset | source_id, version, title, authors/attribution, publication and retrieval dates, DOI/URL/repository revision and locator, source type, access level (metadata/abstract/full/data), verification status, rights/license/permission, access classification, checksum where permissible, methods and limitations |
| Study / observation | id, source_id and exact locator, study design, taxa/system/region, population and life stage, exposures/conditions, dates/season/scale, methods/comparator/sample details if known, measured outcome/unit, uncertainty and limitations, missing endpoints |
| Claim | id, revision, wording, statement kind, epistemic status, review status, author/AI attribution, evidence links, applicability boundary, inference type/directness, counterevidence, open questions and superseded version |
| Evidence relation | id, claim revision, study/source revision, supports/challenges/qualifies/contradicts, direct vs inferred/model/proxy, locator, rationale, limits, independent verification status |
| Concept/framework/model | id, revision, definition, established vs proposed, scope, variables and assumptions, falsifiable tests, linked claims/counterexamples |
| Question/gap | id, question, gap type (portfolio, evidence, access, measurement, integration, coverage), priority rationale, relevant records, review state, proposed discriminating evidence |
| Contribution | id, revisions, related record, contributor type and consented attribution/pseudonym, language, kind, source/limitations, permission, access, status, moderation events |
| Review | review_id, record_id/revision, role, provider/model where relevant, scope, methods, known dependencies/conflicts, independent analysis, objections, evidence, limitations, recommendation and resolution state |
| Project/experiment | id, question, participants and consent, local context, proposed action/status, design, baseline/comparator, safeguards, evaluation and stop criteria, approvals, outcomes (including null/negative/inconclusive), resources and rights |
| Decision/change | id, date, proposal, purpose, rationale, alternatives, scope, authority/approval state, risk/impact, review, tests, deployment state, version, rollback and verification |
| Translation | id, original revision/language, translated language, translator type, translation revision, review and culturally sensitive context; do not silently replace sources |
| Environmental observation | time interval, system boundary, workload, measured/estimated energy, water, storage, hardware lifecycle, methods/assumptions/uncertainty; unmeasured values remain unknown |

Relationships are directed, versioned and typed: cites, supports, challenges, qualifies, relates-to, observes, derives-from, proposes-test-of, addresses-gap, revises, contradicts, depends-on, implemented-by, has-result, translates. A "relates-to" link never upgrades a claim's evidence maturity. Each source and record has an access classification: public; restricted pending assessment; private or community-controlled; sensitive/prohibited from ingestion. The lowest-risk default for new user material is nonpublic review. Access restrictions apply both to retrieved records and AI prompts; deny access by default and never infer permission from access to a URL. Store bibliographic links/short necessary summaries rather than copying protected works without rights. Consent and community authority take precedence over openness.

### Three independent state dimensions

- Statement kind: empirical claim, observation, synthesis/interpretation, hypothesis, value/commitment, proposal, question, decision.
- Evidence maturity: established within explicit scope, supported but bounded, emerging, hypothesis, unresolved or disputed, not applicable. "Unresolved" is not equivalent to false. A project-specific definition or approval is not scientific validation.
- Lifecycle/review: draft, submitted, triaged, under review, supported with qualifications, disputed, rejected/deferred with reasons, superseded, withdrawn/redacted. Review never automatically confers truth. Decision status remains separate: recommendation, discussion agreement, owner/governance adoption, implementation, verified outcome. Reject a promotion to published evidence without traceable source version, applicability, limitation and review record.

### Ingestion and reconciliation

1. Inventory original source, version, access, attribution and rights; create a machine-readable manifest without publishing private filenames or data unnecessarily.
2. Extract candidate observations and claims; preserve raw locators; deduplicate by stable DOI, source version, existing claim IDs and semantic comparison, never by title alone.
3. Tag system, taxa, scale, life stage, evidence design, timescale, methods, outcome, context, inference and uncertainties. Maintain deferred coverage.
4. Independently examine conflicting/null results; do not merge divergent results into a fabricated consensus. Use narrow, linked gap queries rather than repeat general research.
5. Review and record interpretation and unresolved disputes; promote only when review/permission criteria met; preserve revisions.
6. Publish permitted evidence and its lineage; return corrections to the same record rather than copying it into a new "master".
7. Regularly export approved records and change events, test restore and check for broken references and false status claims.

First reconciliation target: the existing public claim matrix and latest working registers' forested wetland, connectivity, cross-ecosystem subsidy and ecological-renewal material. Document duplicate/equivalent claims, source-check needs, differences in scope and contradictions. Keep the existing master/registers unchanged; no claim fully migrates until reviewed.

## 3. Human–AI collaboration and continuous learning

A human or AI can contribute a bounded question, source, challenge, synthesis, method or proposal. Initially follow existing review tiers from the Independent Review Framework. Low-risk open contributions remain easy; focused review for consequential empirical claims; formal independent review for significant changes and recommendations. Record scope, exact sources, date, approach, source access, known dependencies and potential conflicts, limits, dissent, and what evidence could resolve disagreement. Prevent impersonation and claims of independent review without an actual independent contributor.

For ChatGPT, Claude and others, prepare a provider-neutral read-only review packet containing the record revision, permitted underlying sources, exact question, interpretation guardrails and required output schema. Ask each reviewer independently before sharing others' conclusions. Record provider/model and prior exposure when known. Human review assesses source validity and consequences; a reviewer can disagree without being penalised. Human participants and affected rights holders retain responsibility, decision authority, consent and the ability to challenge. Do not imply the hub automatically connects external models; model integration, credentials and permission reviews require separate decisions. The owner's earlier permission to use Claude when helpful does not install a service, create a cross-provider API connection or guarantee independence.

Continuous improvement cycle: gather permitted sources/contributions → document provenance → extract/connect claims → identify disagreements and gaps → seek review → propose tests → test under appropriate authorization → record all outcomes → improve knowledge and tools → preserve versions. This is external knowledge and software improvement, not evidence of model retraining, experiential learning, consciousness or general-intelligence changes.

### Controlled self-improvement protocol

Any participant or system may propose a change. Each significant proposal must provide purpose, current baseline/problem, diff or prototype, risks and impact on privacy/security/access/rights/environment, measurable acceptance and stop criteria, review results and rollback/reversion plan. The development branch is isolated; test on public or synthetic data; record failures. No automated deployment or changes to charter, governance, permissions, allocation, access decisions or people’s welfare. Human-governed approval and independent scrutiny are required proportionate to consequence. If evidence fails, revert; never silently remove dissent or history. The current prototype is the first controlled change, not an autonomous system.

## 4. International participation, design and protection

Start multilingual-ready rather than claiming multilingual access before it is tested. Preserve original language and cultural context, support plain-language summaries, translation attribution and native-speaker review, right-to-left layout, screen-reader/keyboard use, clear focus, responsive and low-bandwidth text. Use offline export and printable materials; do not require a modern computer or academic credentials. The prototype is English-only and has no live submission service. GitHub requires sign-in for posting and public issues are not confidential. Develop a genuinely accessible alternative with explicit safe intake, staffing and language support before outreach; avoid collecting personal contact or identity data unless necessary. Participants may choose attribution or a public pseudonym. Never request sensitive or culturally controlled knowledge through public forms. Indigenous and local knowledge belongs under the terms of the relevant people, including the right not to share. No platform should become sole gatekeeper or establish a universal definition of flourishing.

Governance design requirements: transparent responsibilities and delegation, no unilateral AI authority, safeguards against censorship or harassment, separate factual correction from viewpoint moderation, clear reasoned decisions/appeals and conflicts of interest, accessible participation, legitimate inquiry, privacy, informed consent, security, accountability and independence from commercial or political capture. Proposed roles: reader, contributor, reviewer, moderator/steward, governance approver, technical operator; no one role silently acquires all powers. Establish actual role holders, independent oversight, procedures, local adaptation and funding governance before public deployment. Essential knowledge must remain free.

Threats: fabricated evidence, prompt injection embedded in sources, impersonation, malicious links, scraping of personal data, spam, manipulation of review, data poisoning, unauthorised access, centralised control, bad updates, sensitive leakage, dependence on any vendor. Safeguards: safe text rendering; link scheme checks; validation and least privilege; source provenance; content-as-data not instructions; protected credentials; separate write permissions; explicit approvals; rate limits and moderation; dependency checks; encryption and backups of appropriate records; restoration tests; data minimisation and retention/redaction. Formal threat modelling, accessibility and security/privacy testing are required for a shared service. A static prototype does not establish production security.

## 5. Environmental responsibility and practical action

Minimise idle compute, duplicate processing and repeated downloads; cache permitted summaries/source IDs; use plain text and small page assets; run AI only when it adds meaningful value; keep export and data portability. Establish a baseline for actual energy, water and hardware/storage footprint when infrastructure exists. Track measured versus estimated values, provider boundaries and uncertainty; do not claim a precise carbon/water estimate from token counts alone. Track asset lifetime, reuse, repair and e-waste. Compare additional capabilities to their ecological cost; prefer simpler alternatives if usefulness is equivalent.

Practical project registry must start with real evidence-based questions, not a platform growth target. Each candidate records local needs and affected life, alternatives, rights/consent, method, safety, metrics, environmental impact, independent evaluation and outcomes. Use no fieldwork or intervention until authorisation and relevant expert/community participation. Retain harms, null outcomes and failed ideas, and stop projects if effects undermine their purpose.

## 6. Development sequence and gates

| Stage | Next deliverable | Gate before wider use |
|---|---|---|
| 1 Foundation | Charter and model, project crosswalk, provenance/maturity rules, risk and governance proposals | Owner review; resolve conflicts with canonical decisions; maintain version history |
| 2 Knowledge platform | Pinned catalogue of existing public archive + bounded claim sample; then structured import pipeline, full text where permitted, access-aware storage/search | Source and rights validation, no broken references, retrievable versions, deduplication review, restore test |
| 3 Collaboration | Local drafts and typed review records; then actual non-GitHub contribution route, independent human and AI review, discussion and resolution workflow | Usability tests with diverse participants, permission/security/privacy review, clear staffed moderation capacity |
| 4 Evolving capabilities | Change proposal history, test harness, approval and rollback gates | Independent review and human approval; no unapproved changes to rights or governance |
| 5 Practical application | First approved bounded case/project, outcome and harm evaluation | Applicable expert review, consent, safety, baseline and explicit evaluation plan |
| 6 International network | Regional, language and accessibility support; interoperable partnerships | Tested translations, low-bandwidth access, meaningful participation and local knowledge authority |

Stages may overlap but no large-scale deployment precedes foundational protections. The next bounded technical task is to run the browser test, conduct independent first-time walkthrough and evaluate a traceable claim against an original source. The next research task is reconciliation of the public claim matrix with the newer cross-ecosystem register, not a fresh general survey. Do not equate the 259-file catalogue with integrated knowledge or the 15-record seed with comprehensive coverage.

### Outcome measures (proposed initial evaluation)

- Referential integrity: every displayed claim has at least one source or explicit unresolved provenance; no dangling IDs; valid history relationships.
- Claim accuracy: independent sampled comparison of source methods/endpoints/limits with extracted records; count correct/incorrect/unverifiable separately, document correction.
- Findability: observer asks novice participants from different access/language backgrounds to find a claim, source, limitation, related question and contribution route; measure completion and barriers without making participation a popularity score.
- Intellectual integrity: test counterevidence, null findings, reviewer conflict disclosure, disagreement preservation and correction/versioning.
- Safety and governance: assess access-control tests, privacy, rights, moderating/appeal cases and safe rollback; no production release with critical unresolved harms.
- Useful collaboration: measure real cross-disciplinary contributions, decisions clarified, documented unresolved questions, duplicate work avoided; do not equate numbers with quality.
- Real-world outcomes: only independently evaluated, appropriately authorised projects count as demonstrated benefit; ecological and social outcomes tracked separately.
- Environmental footprint: establish and report measurements and assumptions; no unmeasured efficiency claim.

Ask repeatedly: **Are we actually helping life flourish, or are we simply building an increasingly elaborate theory about how it might?**

## 7. Prototype 0.1 and verification

Open `site/knowledge/index.html` from this review branch as a local HTML file, or serve it in a local development environment. It has no backend, external script or telemetry. The draft form stays in memory; export JSON explicitly before closing/reloading. It does not allow public posting, authentication, durable shared records, review approval or AI model calls. It links to external sources only when selected by the visitor. The file inventory is a pinned public snapshot; titles/categories are discovery metadata and are not evidence. The seeded 15 records and ten source entries are a bounded read-only sample from examined LCSP notes and the newer working evidence register; inherited original papers were not rechecked. The project’s existing public site and main branch remain unchanged.

Test with `node tests/knowledge-model-test.js` (no third-party package required). The mock DOM contract tests ID/reference integrity, archive navigation and search, search/filter and details, source-required contribution guard, literal-text insertion, append-only draft revision, export, clear, and static checks for insecure raw HTML insertion and network/storage calls. HTML parsing checked duplicate IDs and visible input labels. A Playwright browser test is included; Chromium launcher in the current execution environment did not have its underlying binary. Actual browser rendering, keyboard/screen-reader behavior, browser-native form validation/download, mobile width, and usability remain unverified. No independent review or security certification has occurred. The browser test must run in a working Chromium environment before deployment.

## 8. Decisions and limitations

- Owner direction (confirmed 2027-01-02): develop LCSP into an international collaborative living knowledge and inquiry system, building on existing work.
- Owner authorisation: create a separate public review branch containing non-sensitive project work and record handover; do not merge or deploy.
- Proposed implementation choice (not adopted): a small no-server resource catalogue/claim workspace first, with relational/typed links and auditable records; avoid rebuilding existing website and issue process.
- Proposed initial focus: cross-ecosystem continuity and renewal with linked human-pressure/needs case; not a new research strand.
- Scope limits: no outreach, new accounts, paid compute, credential requests, public production deployment, legal decisions, field activity, data harvesting, independent agent participation or scientific verification. Existing project directions and prior files are preserved. Next choose whether to revise the prototype and develop a secure collaboration backend after the tests and review.

