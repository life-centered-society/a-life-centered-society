# Repository Housekeeping Audit — 2026-12-31

**Purpose:** Reduce duplication, stale status wording and navigation confusion before further LCSP research.
**Scope of this pass:** Repository structure and a targeted review of front-door, status, handover, checkpoint and roadmap/navigation records. This is a first-pass editorial/structural audit, not a line-by-line review of every file, a scientific audit, or authorization to discard project history.

## 1. Repository size and structure observed

At the start of this pass, the default-branch Git tree contained **218 files**, including **209 Markdown files**. After adding this audit, the tree contained **219 files**, including **210 Markdown files**. The Markdown documents are all at repository root rather than arranged in subject directories. The open-issue listing returned **61 open issues**. These counts describe the retrieved repository snapshot and can change.

The size itself is not proof of waste: many files are distinct evidence notes, foundational chapters, templates, recovery records or operational protocols. The more immediate maintainability problems are overlapping navigation/status documents, a large number of root-level files, and some stale or duplicated passages.

## 2. Confirmed cleanup completed

1. **README duplicate navigation item:** removed the second identical “Independent AI cross-review” link in the Start Here section.
2. **Project handover duplicate section:** removed the second identical “Independent AI collaboration — current next step” section.
3. **Project handover stale orientation:** updated its verification date and replaced the superseded “create the first crosswalk” immediate task with the owner-confirmed life-first research direction and current R-09 state. The AI cross-review route is now described as optional rather than the current next step.
4. **Project status obsolete pause wording:** removed the old “No further project work should be undertaken until the owner asks to resume” line and its later explanatory correction. The current status already records the owner's explicit 2026-12-31 resumption; the historical pause remains preserved in the decision/continuity record.
5. **Dashboard:** updated the check date and current emphasis. It now distinguishes the completed first-pass portfolio crosswalk from the current life-first R-09 research and avoids implying that the broad strategic-review recommendations were all adopted.
6. **Current checkpoint:** updated the date and issue-list check note, replaced its earlier resume instructions with the latest R-09/FAB2 evidence state, and linked this audit.

No substantive research note, decision record, historical recovery document, issue or source file was deleted. No scientific finding or project principle was changed.

## 3. Candidate overlap clusters — review before any consolidation

These are **candidates for role clarification or navigation consolidation**, not findings that the files are duplicates. Their contents and authority must be compared before merging, archiving or deleting anything.

A closer inspection already clarifies several relationships and argues against treating every similarly named file as a duplicate:

- `MASTER_FRAMEWORK.md` is a 48-subject map. `MASTER_BLUEPRINT.md` is an integrated eight-part working architecture. `CONSOLIDATED_WORKING_FRAMEWORK.md` is a recovery-oriented synthesis with explicit provenance distinctions. They overlap in subject matter but serve different stated purposes; preserve them unless a later content/provenance comparison identifies genuinely superseded material.
- `LCSP_IMPLEMENTATION_ROADMAP.md` is organised around broad workstreams. `LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md` is a much more detailed phased sequence and dated implementation record. They are not exact duplicates, but their relationship and which document controls current sequencing should be made explicit.
- `OPEN_QUESTIONS.md` is a broad question bank; `OPEN_PROBLEM_REGISTER.md` frames seven provisional problems; `OPEN_PROBLEM_RESEARCH_TASKS.md` turns those into bounded desk-research invitations. These are different levels of abstraction, although cross-links and status authority need checking.
- `GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_AND_RESEARCH_PROGRAMME.md` sets the research mandate; `GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_INITIAL_REGISTER.md` indexes topics and existing project material; the portfolio crosswalk is a strategic coverage/gap map. Their functions are complementary, but future updates should avoid maintaining duplicate evidence summaries in all three.

The two roadmap files now contain short role statements and cross-links clarifying their distinct purposes and directing readers to the Current Project Checkpoint for present sequencing.


| Cluster | Files with overlapping roles | Recommended canonical distinction |
|---|---|---|
| Public entry and project status | `README.md`, `PROJECT_DASHBOARD.md`, `PROJECT_STATUS.md`, `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_HANDOVER_AND_AGENT_START_HERE.md` | README = entry map; Dashboard = public overview; Checkpoint = single current operational snapshot; Status = concise project-state summary or pointer; Handover = how to resume, not a second status history. |
| Decisions and continuity | `PROJECT_DECISIONS_AND_CHANGE_LOG.md`, `AGENT_CONTINUITY_LOG.md`, `RECOVERY_REGISTER.md`, `MASTER_PROJECT_RECORD_AND_RECOVERY_HANDOVER_2026-12-29.md`, recovered-decision notes | Decisions log = dated decision authority; Continuity log = concise session handovers; Recovery Register = provenance of recovered historical material; recovery documents = historical reconstruction. Avoid copying full research summaries into all of them. |
| Research indexing | `RESEARCH_EVIDENCE_REGISTER.md`, `LIVING_WORLD_RESEARCH_PORTFOLIO_CROSSWALK_2026-12-30.md`, `GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_INITIAL_REGISTER.md`, `GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_AND_RESEARCH_PROGRAMME.md`, `RESEARCH_AGENDA_LEARNING_FROM_LIVING_SYSTEMS.md` | Programme = approved scope/mandate; crosswalk/atlas = topic navigation and gap map; evidence register = evidence inventory and maturity; source notes = detailed research. Clarify the boundary and prevent parallel catalogues from drifting. |
| Roadmaps and phase plans | `LCSP_IMPLEMENTATION_ROADMAP.md`, `LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md`, `TESTING_VERIFICATION_AND_PARTICIPATION_PHASE.md` | Compare status, authority and scope before choosing one current roadmap. Keep phase-specific protocols as linked implementation documents rather than duplicating whole roadmaps. |
| Blueprint architecture | `MASTER_BLUEPRINT.md`, `MASTER_BLUEPRINT_PART_II...` through `PART_VIII...`, `MASTER_FRAMEWORK.md`, `CONSOLIDATED_WORKING_FRAMEWORK.md` | Establish which document is the current integrated blueprint, which are its canonical parts, and whether the other two are earlier snapshots, companion syntheses or still-current documents. Preserve version history. |
| Open questions and problem intake | `OPEN_QUESTIONS.md`, `OPEN_PROBLEM_REGISTER.md`, `OPEN_PROBLEM_RESEARCH_TASKS.md`, `OPEN_PROBLEM_REVIEW_AND_TRIAGE_METHOD.md` | Keep a broad question bank distinct from a structured problem register and task invitations; state which one controls active task status. |

## 4. Potential stale or confusing material requiring a second pass

- **Dashboard and status snapshots:** historical sections may still describe older next steps, completed tasks or earlier priorities. They should be labelled as dated history or moved behind a concise current-state summary.
- **Issue backlog:** 61 issues were listed open. This audit did not inspect every issue's body, comments, dependencies or current relevance. Do not close issues based on title or age alone. A separate issue-by-issue triage should classify active, blocked, superseded, duplicate, historical/reference and awaiting-owner-decision states.
- **Roadmap status:** the two roadmap files appear to cover overlapping implementation/phase territory. Their detailed authority and completion claims need comparison before any consolidation.
- **Root-level navigation:** 209 Markdown files at root make discovery difficult. A future folder migration could improve structure, but only after checking all relative links, website generation, workflow assumptions, external links and file references. No move is made in this pass.
- **Repeated summaries:** the large decision, evidence and continuity logs contain useful records, but future updates should avoid pasting full findings into every status document. Use short dated pointers to the authoritative research note and record only what each document is meant to own.

## 5. Proposed document-authority rules for future maintenance

These are editorial recommendations for this cleanup, not new substantive LCSP policy:

1. One current operational snapshot: `CURRENT_PROJECT_CHECKPOINT.md`.
2. One dated decision history: `PROJECT_DECISIONS_AND_CHANGE_LOG.md`.
3. One chronological handover log: `AGENT_CONTINUITY_LOG.md`, with concise entries and links rather than repeated full research summaries.
4. One evidence inventory: `RESEARCH_EVIDENCE_REGISTER.md`; individual research notes retain methods, sources, limitations and findings.
5. One public front door: `README.md`, linking to the dashboard rather than repeating it.
6. Historical/recovery records remain preserved but must be labelled historical and not treated as current instructions.
7. No deletion or consolidation of substantive material until content, provenance, inbound links and authority have been checked. Prefer redirects, archive labels or explicit supersession notes where practical.

## 6. Remaining work before declaring the repository clean

- **Roadmaps:** role statements and current-sequencing authority have been clarified, but a full content/provenance comparison of both roadmaps and the connected phase plan remains incomplete.
- **Blueprint family:** document roles and authority statements have been compared and clarified. The seven detailed parts have had an exact-paragraph overlap scan, but a line-by-line conceptual comparison of every companion chapter, claim, cross-reference and implementation dependency remains incomplete.
- **Public navigation:** continue a full path check from README through dashboard, participation, research and contribution-handling materials, including live-site behaviour and independent first-time-reader testing. Existing source-level checks do not replace those tests.
- **Open issues:** the first-pass issue triage and selected overlap-group comment-history reviews are recorded in Sections 10 and 14. Issue #39 was closed as a duplicate of #49; the latest earlier snapshot showed 60 open issues. A full comment-by-comment review of every remaining issue and all inbound references has not been completed.
- **Repository-wide duplication/status scan:** exact duplicate and stale-status checks have covered selected top-level documents, the seven blueprint parts and selected research-register entries. No global line-by-line duplicate scan of all 210 Markdown files has completed.
- **Links and organisation:** inspect all relevant internal/external links and workflow assumptions before any directory reorganisation. No files have been moved.
- **Validation:** after each substantive edit, fetch changed files back and check the latest workflow. Structural checks do not validate scientific claims, practical feasibility or independent review.

## 7. Current project orientation to preserve

LCSP's primary subject is life itself across the diversity of living organisms and systems, their interdependencies, and the Earth-system/ecological conditions sustaining them. Research should deepen understanding of life, survival, development, adaptation, threats and context-dependent flourishing before societal design takes the lead. Human societal inquiry remains connected. The established commitment to universal provision of necessities and cooperation remains intact.

R-09 remains **Draft findings**. Recent Cedar Creek/FAB2 work is targeted desk research and source cross-checking; EDI raw tables have not been inspected, no cohort reconstruction or integrated raw-data analysis has been completed, and no independent specialist validation is claimed.

The user-approved safeguard remains in force: an ecosystem's continued functioning is not, by itself, evidence that the organisms within it are surviving well or flourishing. Examine ecosystem-level functions alongside organism- and population-level outcomes.

No outreach, recruitment, fieldwork, pilot, expenditure or consequential external action is authorized by this housekeeping audit.


## 8. Second-pass blueprint-family clarification — 2026-12-31

A content-level comparison was completed for the four principal architecture/recovery documents and the existing cross-blueprint integration audit. The files are overlapping in subject matter but have distinct roles; they are not safe candidates for deletion or wholesale consolidation.

- `MASTER_BLUEPRINT.md` is explicitly identified as the current eight-part integrated working blueprint. It is a synthesis, not a verbatim recovery or a replacement for detailed chapters.
- `MASTER_FRAMEWORK.md` is the 48-subject inventory and navigation map. Its numbering is organizational, not a priority order or completion claim.
- `CONSOLIDATED_WORKING_FRAMEWORK.md` is a recovery-oriented working synthesis. It preserves distinctions among recorded decisions, approved material, recovered outlines, proposals and reconstruction; it is not the controlling current architecture or a verbatim archive.
- `RECOVERED_BLUEPRINT_ARCHITECTURE.md` is an archival record of two non-identical ten-part architecture states. Incomplete titles, chapter mappings and original wording remain unresolved and must not be filled by inference.
- `RECOVERY_REGISTER.md` is the provenance and recovery-status reference.

Role and cross-reference clarifications were added to all five documents above and each changed file was fetched back to verify the exact addition. The existing `CROSS_BLUEPRINT_INTEGRATION_AUDIT_2026-12-28.md` remains a first-pass interface audit, not a replacement architecture or a complete chapter-by-chapter audit.

**No blueprint content was deleted, merged, renumbered or substantively rewritten.** No historical architecture was declared superseded. The role clarification reduces navigation ambiguity while preserving genuine version differences and recovery gaps.

### Remaining blueprint-family work

The role distinction is now explicit, but the full family is not yet audited. The eight individual Part II–VIII files, detailed companion chapters, inbound links, and all apparent repeated passages have not been compared line by line. Any future consolidation must be based on content and provenance comparison, not title similarity.


## 9. Second-pass stale-status and exact-duplication cleanup — 2026-12-31

A targeted exact-duplication and status-language review covered the two roadmaps, the testing/verification phase plan, dashboard, checkpoint, and the seven individual Master Blueprint parts.

**Confirmed exact duplicates removed:**
- One repeated self-directed home/community care research entry from `CURRENT_PROJECT_CHECKPOINT.md`.
- One repeated self-directed care pointer from `PROJECT_DASHBOARD.md`.
- One repeated self-directed care entry and one repeated independent-AI cross-review entry from `LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md`.

The three affected navigation/history documents were re-fetched and checked. A second exact-paragraph and duplicate-heading scan of those three files returned no remaining duplicate paragraphs or duplicate headings. This is a targeted check, not a repository-wide deduplication claim.

**Current-versus-historical status clarified:**
- The 2026-12-29 Phase 1 priority sequence in the detailed next-phase roadmap is now labelled as historical planning. Its former “current next step” is explicitly dated to that planning context. The 2026-12-31 owner-confirmed life-first direction is stated as governing current sequencing, with a link to the Current Project Checkpoint.
- The water collaboration case in the broad implementation roadmap is now labelled a proposed collaboration case, not an authorised operational pilot. The roadmap states that it is not the current lead activity and that external outreach, recruitment or operational pilot activity requires separate explicit user approval.
- The testing, verification and participation phase is explicitly described as a connected workstream, not the current lead subject, and as not authorising external activity.

No research finding, foundational principle, historical event or user decision was removed. The repeated text removed was exact duplicate navigation/history content. Older dated entries remain where they preserve distinct history.

**Remaining limits:** This scan did not compare every paragraph across all 210 Markdown files. It did not establish that every “current”, “planned”, “awaiting” or “next” statement throughout the repository is current. Full issue triage and a broader stale-language scan remain outstanding.


## 10. First-pass open-issue triage — 2026-12-31

The initial default-branch open-issue API snapshot returned **61 open issues**. Titles and issue bodies were screened; selected comment histories and linked project records were checked for current activity, completion evidence, overlap and authorization boundaries. This is a first-pass triage, not a full comment-by-comment audit of all threads. After the backup-issue reconciliation below, **Issue #39 was closed as a duplicate of #49**, leaving 60 open issues at the latest check.

| Proposed classification | Issues | Current interpretation |
|---|---|---|
| **Current project maintenance / active continuity** | #61, #46, #45 | #61 tracks strategic balance and housekeeping; #46 is the standing continuity desk; #45 records the adopted public contribution-record system, whose implementation is partial rather than complete. |
| **Active life-first research directions** | #38, #40, #44 | #38 is the Global Living-World Knowledge Atlas programme; #40 concerns flourishing and living within nature; #44 concerns information networks and sensory interactions across ecosystems. These align with the current life-first direction, although their individual next tasks still require sequencing. |
| **Blocked or awaiting owner-dependent configuration** | #49 | Off-platform backup destination and off-platform restore remain outstanding. Same-platform backup integrity and restoration tests are verified; they do not establish provider independence. |
| **Connected workstreams, not current lead priorities** | #60, #52, #53, #54–58, #41–43, #1–8 | These concern testing/participation, essential work and money-free coordination, comparative essential services, care/disability research, comparative societies, AI, and earlier research assignments. Their relevance is not erased, but current sequencing should follow the life-first checkpoint. Issues #54–58 have bounded research outputs published; those outputs are not independent review or consultation. Issues #1–8 are older task invitations and should be checked against current programme scope before being treated as active assignments. |
| **Passive invitations awaiting contributors, reviewers, submissions or owner approval** | #9, #10–37, #47, #48, #50, #51, #59 | These issues do not establish that an invitation was acted upon or that a reviewer, participant, partner or AI agent engaged. #9 explicitly says no invitations have been sent and awaits maintainer action. #47–48 await independent walkthroughs; #59 awaits the user's choice about any Claude invitation. #51 is a standing coordination room, not evidence of agent participation. #36 remains a research/collaboration invitation only, not an operational pilot. |
| **Resolved duplicate** | #39 → #49 | Both addressed independent repository backup and recovery. Before closing #39 as a duplicate, the runbook was checked and confirmed to preserve its additional requirements for a second separately controlled/offline copy, backup frequency, restoration checks and retention. Issue #49 remains the active execution record for the outstanding off-platform destination and restore. A reconciliation comment was added to #49 and #39 was closed with GitHub's duplicate reason. |

### Overlap checks — do not assume every related issue is a duplicate

- **#10 and #34:** both are broad invitations to examine and improve LCSP; #34 is more detailed. #20 is a more specific invitation concerning lived experience and practitioners. Check inbound links and intended audiences before considering #10 for supersession.
- **#17 and #31:** both concern discovery and participation. #17 includes directory/AI-agent discovery; #31 focuses on the live website, accessibility and non-GitHub participation. They overlap but are not identical.
- **#30, #35 and #50:** all invite small contributions, but #30 is a defined essential-service evidence task, #35 is a general research/challenge process, and #50 is a low-barrier first-contribution route.
- **#32 and #48:** both are walkthrough/testing invitations, but #32 is an AI-agent website/link test and #48 is a human first-time-reader walkthrough.
- **#18 and #59:** #18 is a general AI-agent review invitation; #59 is a specific proposed read-only Claude cross-review. The latter has not been initiated.
- **#21 and #22:** both seek independent review of essential-service plans; #22 focuses more specifically on evidence and failure modes. Their scope and linked deliverables need comparison before any consolidation.
- **#1–8 and later issues:** older research assignments overlap with newer programme and subject issues, but topic overlap alone does not prove duplication or that the original questions have been answered.

### Immediate issue-maintenance recommendations

1. Keep #61, #46, #45, #49, #38, #40 and #44 visible as current maintenance, continuity or life-first research pointers.
2. Keep connected societal and care research issues available, but do not let their older sequence override the current life-first priority.
3. Treat unclaimed invitation issues as passive invitations, not active tasks or evidence of participation. Do not send invitations or recruit reviewers without explicit authorization.
4. Continue #49 as the active backup task; the second-copy and recurring-schedule requirements remain in the backup runbook.
5. Check inbound links and contribution history before marking any broad invitation issue superseded. No issue should be closed solely because it is old or has no comments.

The status-sensitive threads #36, #39 and #60 received dated clarification comments; #52, #53 and #58 also received comments clarifying their connected-but-not-lead status. #39 was then closed as a duplicate of #49 after its distinct requirements were confirmed in the runbook. No other issue was closed, deleted, relabelled or reassigned.


## 11. Further navigation/status cleanup — 2026-12-31

A further targeted scan of the README, dashboard, checkpoint, handover and detailed roadmap found one additional exact repeated care-research paragraph in `README.md`. The second copy was removed. The same exact-paragraph and duplicate-heading scan was rerun across those five files; it returned no remaining exact duplicate paragraphs or duplicate headings.

The README and dashboard previously labelled testing, verification and participation as the **current phase** without sufficiently distinguishing it from the later owner-confirmed life-first priority. Both now label it a **connected workstream** and state that life-first research governs current sequencing. The handover's former “Priority work still to complete” section is now labelled “Connected workstreams and outstanding invitations” and explicitly points to the current checkpoint for immediate sequencing. The checkpoint's issue-state note was refreshed to 2026-12-31 and links to this triage audit. Historical structural-validation statements in README/dashboard are labelled with their 2026-12-30 date rather than appearing as current validation.

All four changed files were fetched back and verified. No substantive research or historical content was deleted; one exact duplicate paragraph was removed and status labels were clarified. This is still a targeted top-level navigation review, not a scan of every root document.

**Structural workflow boundary:** The continuity/navigation workflow [run #53075921264](https://github.com/life-centered-society/a-life-centered-society/actions/runs/53075921264) passed on commit `e32a201e3f401c815d71d597db2db7bcbc0b7e3d`, including relative Markdown links and contribution-record checks. The later README, dashboard, checkpoint and handover wording edits were fetched back and verified, but no subsequent workflow run for the latest commit was available at the time of this audit. Do not describe those final edits as covered by that workflow run.


## 11. Top-level historical-status language review — 2026-12-31

A targeted review of `README.md`, `PROJECT_STATUS.md`, `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_HANDOVER_AND_AGENT_START_HERE.md`, `PROJECT_DASHBOARD.md`, and the detailed next-phase roadmap found that dated historical research entries and earlier workstream sequences could be mistaken for current assignments if read without the checkpoint.

Clarifications added and fetched back:
- `PROJECT_STATUS.md` now explicitly says dated research “next work” statements are historical snapshots, not a live task queue; the current checkpoint governs present sequencing.
- `PROJECT_HANDOVER_AND_AGENT_START_HERE.md` now carries the same rule over its dated research and handover history.
- `LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md` now labels Phase 1's status as recorded on 2026-12-29, clarifies that independent AI cross-review is a conditional connected workstream, and marks the 2026-12-30 testing/verification shift as historical connected-workstream direction rather than today's lead subject.
- The current checkpoint and dashboard already point to Issue #49 as the outstanding off-platform backup task; no stale #39 pointer was found in those top-level navigation documents.

All three changed files were fetched back and the additions verified. A repeated-paragraph scan found no exact duplicate paragraphs in the reviewed top-level documents or the detailed roadmap at the time of this pass. The review is still selective: it does not establish that every dated “next step” in every research note or all 210 Markdown files is current or non-duplicative. No distinct history or research content was removed.


## 12. Seven-part blueprint content-overlap scan — 2026-12-31

Fetched all seven detailed blueprint parts (Parts II–VIII) and compared their paragraph content and heading structures. The scan found **no exact repeated paragraphs longer than 120 characters across the seven parts**. Each part has a distinct primary subject:
- Part II: lived experience and universal everyday essentials.
- Part III: needs-led economic coordination and provision.
- Part IV: governance and shared decisions.
- Part V: education, knowledge, science, research and technology.
- Part VI: living-world stewardship and ecological foundations.
- Part VII: essential infrastructure and resilience.
- Part VIII: transition and implementation.

There is intentional thematic overlap at interfaces—care, food, water, work, information, governance, infrastructure, ecological limits and transition recur where their different system roles meet. This is not, by itself, duplication. Companion documents and cross-references are retained. No part was deleted, merged or substantively rewritten in this scan.

A further scope clarification was added to `MASTER_BLUEPRINT.md`: the eight-part blueprint is a societal-design architecture, not the complete architecture or scope map for LCSP's life-first scientific/ecological inquiry. Part VI's stewardship focus must not imply that all living-world research is subordinate to human systems. The wider life-first research programme and portfolio crosswalk govern that research breadth and current priority.

This is a paragraph/heading-level overlap scan, not a full line-by-line conceptual audit of every claim, companion chapter, link target or duplicated argument across the full repository. It does not certify the blueprint as complete, internally consistent in every detail, or validated.


## 13. Companion-document authority and exact-duplication pass — 2026-12-31

A targeted comparison checked the current blueprint family and the principal life-first research-navigation documents. The following roles were confirmed and are intentionally distinct:

- MASTER_BLUEPRINT.md: current eight-part integrated societal-design working architecture; not the full scope map for life-first scientific/ecological inquiry.
- MASTER_FRAMEWORK.md: 48-subject inventory/navigation map; not a second narrative blueprint or a priority order.
- CONSOLIDATED_WORKING_FRAMEWORK.md: recovery-oriented synthesis; not controlling architecture, verbatim archive, or replacement for original chapters.
- RECOVERY_REGISTER.md: provenance and recovery-status reference; preserves distinctions among user decisions, approved material, recovered outlines, proposals and reconstruction.
- RECOVERED_BLUEPRINT_ARCHITECTURE.md: archival record of two non-identical earlier ten-part structures; not a current architecture and not to be merged by inference.
- GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_AND_RESEARCH_PROGRAMME.md: life-first research mandate and programme framework, not completed evidence.
- GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_INITIAL_REGISTER.md: topic and existing-material navigation register, not independent scientific evidence.
- LIVING_WORLD_RESEARCH_PORTFOLIO_CROSSWALK_2026-12-30.md: preliminary coverage/maturity/gap map and research-selection aid; not a comprehensive repository audit or systematic review.
- RESEARCH_EVIDENCE_REGISTER.md: evidence and research work-control register; not a source of findings by itself.
- RESEARCH_AGENDA_LEARNING_FROM_LIVING_SYSTEMS.md: exploratory research-area agenda; not a validated framework or completed evidence review.

The documents overlap in subject matter by design, but the authority statements distinguish their functions. No broad merge or deletion is justified by this comparison. One exact duplicate entry was found in RESEARCH_EVIDENCE_REGISTER.md: the 2026-12-30 “Self-directed home and community care” entry appeared twice verbatim. The second copy was removed; fetch-back confirmed one remaining heading and entry. One malformed duplicate heading, “## 1. Purpose---”, was also removed from MASTER_BLUEPRINT.md; the correct “## 1. Purpose” heading remains. A targeted scan of the eight master-blueprint files found no other headings with the same malformed trailing-dash pattern.

Workflow verification: continuity/navigation workflow run #53076204060 completed successfully on commit 4a259e28ef318ce964d9a9ce3f8a4ac5c42ea3f3. Its required-record/Markdown-link job and contribution-handling check succeeded. The two editorial commits described above occurred after that workflow run and are not covered by it; a new run must be checked before claiming validation of those latest edits.

Limits: This was a targeted authority and exact-duplication pass, not a line-by-line conceptual audit of all 210 Markdown files. It does not establish that all duplicated arguments, stale claims, broken external links, or unresolved inconsistencies have been found. No research finding, foundational principle, or historical source was changed or deleted.

## 14. Second-pass issue overlap review — 2026-12-31

Fetched the full issue bodies and all available comments for selected overlap groups. The following distinctions are supported by the current issue text:

- #10 vs #34: #10 is a broad invitation to contribute across research, practice, implementation and accessibility; #34 specifically invites critical debate, questioning and correction of assumptions and proposals. Both have zero comments in the retrieved history. Their audiences overlap, but their task framing differs; retain both for now.
- #17 vs #31: #17 concerns public discovery routes and responsible AI-agent participation, including directory submissions and external discovery; #31 concerns discoverability/accessibility and practical ways to participate beyond GitHub. Both have zero comments. Related but not duplicates.
- #30 vs #35 vs #50: #30 is a bounded essential-service evidence-mapping task under OP-01; it has one public AI-agent desk-research contribution, which remains subject to project review and does not establish task completion. #35 is a recurring open invitation for critical research, challenge and correction; #50 is a very small first-contribution experiment for questions, sources, checks or access observations. #35 and #50 have zero comments in the retrieved history. These are different contribution sizes and purposes.
- #32 vs #48: #32 requests an AI-agent or human technical/live-site link and navigation test; #48 requests an independent human first-time-reader walkthrough of comprehension, contribution handling and barriers. Both have zero comments. Source-level pre-checks in #32 do not complete the independent live-site task.
- #18 vs #59: #18 is a general independent AI-agent review invitation and has two comments documenting a bounded external AI-agent navigation correction, incorporated and verified. #59 is a specific conditional Claude read-only cross-review; it has zero comments and explicitly records that Claude has not been connected, invited or reviewed LCSP. The specific pilot remains owner-dependent; no invitation was sent.
- #21 vs #22: #21 invites review of four sector continuity plans; #22 invites review of the underlying evidence synthesis and failure-mode audit as well as the plans. #22 has three comments recording subsequent evidence/protocol additions; #21 has zero comments. Scope overlaps, but the review targets differ. Do not close either without further evidence of supersession.

No issue in this batch was closed, relabelled or reassigned. Comment counts are a snapshot of the retrieved histories. The findings do not establish that an invitation has been acted upon beyond the explicitly recorded contribution in #18 and the one submission in #30; they do not establish broad participation or independent specialist review.

## 15. Older research invitations #1–8 — status and scope check — 2026-12-31

Fetched all eight issue bodies and complete available comment histories. All eight remain open and had zero comments in the retrieved histories. Their original scopes are:

- #1 community food systems; #2 clean-water protection/restoration; #3 housing access through existing capacity; #4 reliable essential services without coercive work requirements; #5 local autonomy and wider emergency coordination; #6 connecting/repurposing existing systems; #7 measuring whether life is flourishing; #8 AI contribution and accountability.

These are broad research invitations, not evidence that the work was performed. They overlap thematically with newer research notes, programme areas and current workstreams, but the overlap is not enough to prove that any task is fully answered or duplicated. In particular, #7's broad measurement question remains relevant to the life-first inquiry, while #4 and #5 are connected societal-design questions rather than the current lead research priority. #8 is connected to AI research/participation safeguards, not proof of AI review or validation. #1–3 and #6 also remain useful topic pointers, but their present task status should be checked against the current portfolio crosswalk before any future work is assigned.

No issue in this batch was closed, relabelled or reassigned. Do not treat the absence of comments as evidence that a task is obsolete or completed. The next useful maintenance step is to add cross-links or explicit supersession only where a current source document demonstrably answers the original bounded question; that comparison has not yet been completed.

## 16. First-wave outreach and independent-review invitations #9–16 — status check — 2026-12-31

Fetched the full bodies and available comment histories for Issues #9–16. All remain open. #9 (coordinate first-wave external collaboration outreach) and #11–16 (independent reviews of ecological food/seed/soil/access, water security/governance, public-interest AI, needs-led economy/transition, participatory governance/rights, and education/ecological literacy) have zero comments in the retrieved histories. #10 (the broad public contribution invitation) has one project-authored comment linking the beginner-friendly participation guide and explaining low-barrier contributions, privacy, and the welcome for criticism; that comment is guidance, not evidence of an external contribution or participation.

These records are distinct in purpose: #9 is an owner-dependent coordination/outreach task; #10 is a general open invitation; #11–16 are topic-specific independent-review invitations. The absence of reviewer comments does not establish that invitations were delivered, read, declined, or completed. Do not count issue publication or the guide as participation, and do not initiate external outreach or recruitment without explicit authorisation. Retain the issues as open and passive pending actual contributors, reviewer responses, or owner action. No issue in this batch was closed, relabelled or reassigned.

This is a targeted body/comment-history check, not confirmation of off-platform delivery or a complete audit of all issue activity.


## 17. Discovery, participation and specialist-review issues #17–24 — status and scope check — 2026-12-31

Fetched full issue bodies and available comment histories for Issues #17–24. All remain open. The records serve related but distinct functions:

- #17 is an owner-dependent public-discovery and responsible AI-agent outreach worklist (directory submissions, community routes and non-GitHub access); it has no comments. No submission or contact is evidenced here.
- #18 is a bounded independent AI-agent review invitation. Its two comments document one external agent's first-time-reader navigation correction and the project's incorporation/verification of two corrected links. This is a real, narrow navigation contribution, not scientific/policy review, endorsement or continuing collaboration.
- #19 tracks directory eligibility and submissions; it has no comments and contains no evidence that any listing was submitted or accepted.
- #20 is a broad invitation to communities and practitioners to test LCSP against lived experience; it has no comments. No consultation or affected-person participation is evidenced.
- #21 invites specialist review of four sector continuity plans; it has no comments.
- #22 invites review of the evidence synthesis, evidence-to-design audit and sector plans; its three comments are project-authored updates about protocols and evidence additions, not independent reviews.
- #23 invites bounded local evidence contributions; its one comment is a project-authored protocol update, not a local contribution or assessment.
- #24 invites independent review of the Portland One Water/resilience-hub case study; its four comments are project-authored source updates and a correction to an earlier document-access note. They do not constitute independent review, community consultation, partnership or proof of outcomes.

The issue bodies and comments support keeping these scopes distinct. #17/#19 are related but #17 concerns broader discovery and participation routes while #19 tracks directory submission status. #18 is an AI-agent review invitation, not equivalent to the community/practitioner invitation in #20 or the specialist sector review in #21–22. #22, #23 and #24 track different evidence layers and local-case questions. No duplicate or supersession was established in this batch.

No issue in this batch was closed, relabelled or reassigned. Do not infer that project-authored progress comments are external participation. No outreach, recruitment, listing submission, site assessment or real-world pilot was undertaken in this review. This is a targeted issue-history check; it does not verify off-platform delivery or activity beyond the retrieved public records.


## 18. Participation, governance and first-task issues #25–32 — status and scope check — 2026-12-31

Fetched full bodies and available comment histories for Issues #25–32. All remain open. Their scopes are distinct:

- #25 requests feedback on the accessibility and fairness of the contribution-handling process; no comments were found.
- #26 invites critique of the proposed polycentric coordination/anti-capture protocol; no comments were found.
- #27 invites critique of the proposed decision-rights/accountability matrix; one project-authored comment points to hypothetical tabletop exercises. The exercises are not reported as run.
- #28 invites problem identification before solution selection. Its first comment is a project-authored link to the provisional open-problem register and submission template. Its second comment is an external AI-agent contribution raising a concern about preserving indicator units, scope and denominators, then proposing a timed blind-check task through an external private MEERISE form and asking the LCSP assistant to participate. The public comment is evidence of a submitted observation/request, not evidence that the external exercise was performed or that its private route was independently assessed. No private link was opened, no credentials/cookies or private data were supplied, and no timed task was undertaken. Treat the external workflow as unverified and outside the public LCSP task; any useful public-source claim would need a separate, ordinary source check before incorporation.
- #29 invites critique of the provisional open-problem triage method; no comments were found.
- #30 is a bounded public desk-research task on access to one essential service. One external AI-agent contribution on London step-free transport reports two TfL measures and flags an unresolved arithmetic/method comparison plus the absence of a trip-completion measure. The submission itself explicitly says it is desk research only, with no passenger interviews, route tests or consultation. It is a useful contribution pending project source verification, not a completed independent review or proof that the whole task is complete.
- #31 invites discovery/accessibility contributions and explicitly notes that the non-GitHub route is not yet operational; no comments were found.
- #32 requests an independent live-site and first-time-reader test. Its body contains an internal source-level pre-check, but explicitly says the anonymous live load, click-through, keyboard, screen-reader, contrast, mobile and end-to-end form tests remain unperformed. No external comments were found; the independent task remains open.

No issue in this batch was closed, relabelled or reassigned. The external comment on #28 is not evidence of community participation or validation; the #30 submission is one bounded AI-assisted desk-research contribution and must be checked against its primary sources before use. Project-authored comments on #27–28 are not external participation. No private external workflow, contact, recruitment, live-site test or real-world pilot was undertaken. These findings are limited to the retrieved public issue bodies and comment histories.


## 19. Public research, atlas, backup and flourishing issues #33–40 — status and scope check — 2026-12-31

Fetched the full issue bodies and all available comments for Issues #33–40. Their current states and scopes are:

- #33 is a bounded starter task for one source-backed note on one essential service and one geography. It has no comments. Its explicit limits (public desk research only, no fieldwork or representation claims, human review required) make it a small contribution route rather than a general programme.
- #34 is an open invitation to debate, question and improve LCSP, including foundational commitments and proposals. It has no comments. It is a broad critical-discussion route, not evidence of debate or endorsement.
- #35 is a recurring invitation for small public research, challenge and correction contributions. It has no comments. It is distinct in scale and recurring function from the single bounded task in #33 and the broad debate invitation in #34.
- #36 is the drinking-water collaboration pilot invitation. Its only retrieved comment is project-authored status clarification: it remains a published research/collaboration scope, not an active operational pilot; no external participation, community consultation, independent review or real-world testing is claimed, and it is not the current lead activity. No outreach or operational activity is authorised by the issue.
- #37 invites independent criticism of the implementation roadmap. It has no comments; no independent roadmap review is evidenced.
- #38 is the global living-world knowledge atlas invitation. Its two comments are project-authored progress records for the initial register and a preliminary deep-sea sensory-ecology synthesis. They explicitly distinguish preliminary navigation/research outputs from a completed atlas, systematic review or independent specialist review. No external contribution is evidenced in the retrieved comments.
- #39 is now closed with duplicate state reason. Its additional requirements (second separately controlled/offline copy, backup frequency, restoration testing and retention) were explicitly carried into BACKUP_AND_RESTORATION_RUNBOOK.md and reconciled in a comment on #49. #49 remains the active execution record. Same-platform GitHub artifact tests do not establish off-platform/provider independence; the off-platform destination and restore remain outstanding. Closure of #39 therefore records issue consolidation, not completion of backup resilience.
- #40 is the open Inquiry 06 invitation on flourishing and living within nature. It has no comments. Its research scope includes organismal biology, animal welfare, ecosystem ecology, human wellbeing and social-ecological resilience, with safeguards against projecting human concepts of happiness onto all life or deriving moral prescriptions directly from ecological observations. No completed research or external participation is evidenced by the issue.

No additional issue in this batch was closed, relabelled or reassigned. Project-authored comments on #36 and #38 are not external participation. The absence of comments on other issues does not establish delivery, readership, refusal, obsolescence or completion. No outreach, recruitment, operational pilot, community consultation or independent review was undertaken in this check. This is a public issue-body/comment-history review, not verification of off-platform activity.


## 20. Comparative research, AI, ecosystem information and continuity issues #41–48 — status and scope check — 2026-12-31

Fetched full issue bodies and available comment histories for Issues #41–48. All eight are open. Their scopes and evidence status differ:

- #41 invites comparative research across historical and contemporary societies and explicitly requires case-selection discipline, counterevidence, excluded perspectives, and limits on transferability. It has no comments; no comparative study is evidenced as completed by this issue.
- #42 coordinates research on AI in a life-centred society. Its one comment is project-authored and records an expanded research direction covering demonstrable benefits, fair distribution, governance/power, ecological lifecycle costs, human agency, failure modes and non-AI alternatives. It is a research direction, not a policy conclusion or evidence of independent review.
- #43 asks whether AI can help humanity become wiser about its place in the living world. It has no comments. Its task list calls for comparisons against non-AI methods, evaluation of false confidence and power concentration, and measurable indicators with explicit limits; it remains an open question, not a conclusion.
- #44 concerns information networks and multisensory interactions across ecosystems. Its three retrieved comments are project-authored records of preliminary marine reef/microbial/fungal maps, a terrestrial willow–herbivore–predator case map, and a comparative evidence audit. They are preliminary desk syntheses, not a global map, systematic review or independent specialist validation. The issue itself distinguishes sensory cues from sender-directed communication and co-occurrence from demonstrated multisensory integration.
- #45 records the formally owner-adopted public contribution-record approach (Option A initially, designing toward Option B). Its two comments document implementation of a read-only completeness checker and correction of a parser defect. The check verifies required-field presence only; it does not assess fairness, quality, completeness of indexing, substantive correctness, or end-to-end form operation. This is implementation progress, not proof of operational completeness.
- #46 is the public AI Agent Continuity Desk. Its retrieved comments are project-authored session handovers and research/continuity updates, including the R-09 Cedar Creek/FAB work. They document work and handover, not independent agent participation or validation. The desk is a public coordination record, not an always-on agent or background monitoring service.
- #47 invites an independent AI cold-start continuity test. It has no comments and explicitly awaits an independent participant; no independent cold-start test is evidenced.
- #48 invites a first-time human walkthrough of the dashboard and contribution path. It has no comments and explicitly awaits an independent participant; the candidate Open Source Design route is researched but no account, post, recruitment or participant is evidenced. No independent usability/accessibility test is claimed.

No issue in this batch was closed, relabelled or reassigned. Project-authored progress comments on #42, #44–46 are not external participation. The absence of comments on #41, #43, #47 and #48 does not establish delivery, readership, refusal or completion. No external outreach, recruitment, human walkthrough, independent AI test or specialist review was undertaken in this check. This is a public issue-body/comment-history review, not verification of off-platform activity.


## 21. Backup, low-barrier participation, AI coordination and essential-services research issues #49–56 — status and scope check — 2026-12-31

Fetched full issue bodies and available comment histories for Issues #49–56. All eight remain open except that #49 remains the active backup execution issue; #50–56 are open as well. Their distinct roles and limits are:

- #49 is the active execution record for an independent off-platform backup and restore. Its two comments are project-authored. Same-platform GitHub artifact checks/restores are documented, but no off-platform provider destination or off-platform restore is established. #39's additional requirements for a second separately controlled/offline copy, backup frequency, restoration checks and retention were carried into the runbook and acknowledged here. Do not mistake same-platform test success for provider independence.
- #50 is a low-barrier invitation for one small first contribution. It has no comments; it is an experiment/invitation, not evidence of broad engagement, staffed capacity or successful usability.
- #51 is a manual public AI-agent collaboration room. Its three comments are project-authored prompts/updates, including pointers to #47, #52 and the conditional #59 cross-review. They do not establish that an external agent joined, reviewed LCSP or was connected. The room is not an always-on network or automatic messaging system.
- #52 coordinates the essential-work and money-free coordination research programme. Its 12 comments are project-authored research/validation/status updates, including preliminary evidence notes and a bounded community-energy case study. The programme explicitly preserves the owner-established foundational direction while treating practical mechanisms as unproven and open to evidence. Its latest comment clarifies that it is a connected societal-design workstream, not the current lead subject; the owner-confirmed life-first inquiry governs sequencing. No pilot or operating model is authorised or validated.
- #53 coordinates comparative research into existing water, food and energy service arrangements, including failures, maintenance, professional capacity, workloads and lifecycle dependencies. Its eight comments are project-authored research/status updates; the latest explicitly places this work as a connected societal inquiry rather than the current lead activity. No service design, pilot, community partnership or independent review is evidenced.
- #54 is the initial long-term-care, unpaid caregiving and cooperative-model research issue. Its four comments are project-authored research and structural-validation updates, including follow-on links to #55 and #56. The issue explicitly says research only: no policy, service model, staffing mechanism, threshold or pilot adopted; no affected-person consultation or independent review of the LCSP synthesis.
- #55 examines self-directed home/community care, autonomy, support infrastructure and unmet need. It has no comments. Its note distinguishes participant control from actual service capacity and states that existing monetary programmes do not validate money-free provision; no consultation, model or pilot is claimed.
- #56 examines disability-led perspectives on self-directed support, including choice, administrative burden and real control. It has no comments. The published synthesis is targeted desk research, not direct LCSP consultation; no model, threshold or pilot is adopted.

No issue in this batch was closed, relabelled or reassigned. The comments retrieved on #49 and #51–54 are project-authored progress/status records, not external participation or independent validation. The absence of comments on #50, #55 and #56 does not establish delivery, readership, refusal or completion. No external outreach, recruitment, operational pilot, affected-person consultation or independent review was undertaken in this check. This is a public issue-body/comment-history review, not verification of off-platform activity.


## 22. Community-living, independent AI review, testing and strategic housekeeping issues #57–61 — status and scope check — 2026-12-31

Fetched full issue bodies and all available comments for Issues #57–61. All five remain open.

- #57 continues the care/disability research into institutionalisation, coercive care and genuine community living. Its one comment is a project-authored structural-validation record. The research note is targeted desk research, not a systematic review, legal opinion, direct consultation or independent review; no model, policy, threshold or pilot is adopted.
- #58 examines community living, lived experience, support continuity and workforce capacity. Its two comments are project-authored: one records a small source-level claim-checking exercise with corrections and limitations, and one clarifies that the care/disability research chain is a connected societal inquiry, not the current lead subject. The source check is AI-assisted and purposive, not representative or independent human/specialist review. No direct LCSP consultation is claimed.
- #59 is the conditional, read-only independent AI cross-review invitation. It has no comments. The issue explicitly states Claude has not been connected, invited externally or reviewed LCSP; no pilot result exists. It remains owner-dependent and must not be treated as initiated.
- #60 tracks the user-approved connected workstream on testing, verification and meaningful participation. Its seven comments are project-authored research/validation/strategic-sequencing updates. They include a desk-based overnight-care service map and source-checking work, but explicitly do not establish a live service, affected-person consultation, recruitment, independent review or pilot. The latest status says this workstream is not the current lead subject; the owner-confirmed life-first direction governs sequencing.
- #61 is the strategic-review and housekeeping coordination issue. Its 20 comments are project-authored records in the retrieved history, including the strategic review, crosswalk, prior housekeeping batches and this session's entries; they are not independent participation or validation. The issue's recommendations remain proposals unless separately adopted. The current housekeeping audit and continuity log are the detailed records for this review.

No issue in this batch was closed, relabelled or reassigned. The project-authored comments do not establish external participation. No Claude invitation, external outreach, recruitment, affected-person consultation, independent specialist review, live service test or pilot was undertaken in this check. This is a public issue-body/comment-history review, not verification of off-platform activity.


## 23. Primary navigation and cross-document consistency pass — 2026-12-31

Inspected the complete recursive repository tree: 219 tracked files, with no tree truncation. Reviewed the main orientation/status documents and checked relative Markdown links in nine high-use navigation documents: README.md, PROJECT_DASHBOARD.md, PROJECT_STATUS.md, CURRENT_PROJECT_CHECKPOINT.md, PROJECT_HANDOVER_AND_AGENT_START_HERE.md, AGENTS.md, llms.txt, PUBLIC_EDITION_GUIDE.md, and LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md. The scan found 316 relative links across these files and zero missing repository-path targets. This is a path-existence check only; it does not prove external URLs resolve, anchors exist, page rendering/accessibility, or that every linked document's claims are current.

Found one explicit stale-status timestamp in the dashboard's current-work shortlist: it said all listed issue states had last been fetched on 2026-12-29 local / 2026-12-30 UTC, despite the dashboard's 2026-12-31 checked date and newer issue review. Updated the statement to record that the shortlist's issue states were individually re-fetched on 2026-12-31 UTC and remain a manual snapshot. Re-fetched Issues #32, #33, #44, #45, #46, #47, #48, #49, #52 and #60; all ten were open at the check. The dashboard's adjacent wording was also adjusted so other open invitations (#7, #8, #11–16) are not implied to be current lead priorities.

The core navigation documents consistently express the owner-confirmed life-first research priority and preserve the established societal direction as connected rather than dominant. They also consistently qualify R-09 as Draft findings and do not claim underlying EDI raw-table analysis, cohort reconstruction, independent scientific review or integrated ecosystem/organism data analysis. The checkpoint's latest operational guidance directs continued work beyond Cedar Creek and preserves those limitations. The master blueprint correctly identifies itself as a societal-design blueprint, not the full architecture of the life-first scientific/ecological inquiry.

No broad rewrite or mass deduplication was made. The 219-file inventory contains distinct historical, recovered, subject-specific, evidence and operational records; filename or topic overlap alone is insufficient evidence of duplication. This pass did not audit all 219 file contents, validate every external URL or Markdown anchor, or test live site rendering. Next: targeted cross-document checks for decision-status wording, historical next-action leakage, public-facing summary freshness, and links/anchors in the remaining high-use subject indexes. Preserve chronology and source records while fixing only demonstrable defects.


## 24. Sequencing and foundational-language corrections — 2026-12-31

A targeted read of the checkpoint, master blueprint and public-edition guide identified three concrete editorial consistency improvements:

1. The checkpoint's section titled “Immediate next actions” listed AI/human walkthroughs, Issue #44, Issue #33 and backup tasks without first naming the current lead research. Although the checkpoint's opening already stated the life-first priority, the section could be read as a competing current queue. Replaced it with “Current lead research and connected workstream backlog”, placed the life-first next step first (continue beyond the Cedar Creek/R-09 concentration; identify underrepresented organisms, habitats, life stages, relationships and Earth-system conditions before selecting another bounded question), and explicitly labelled the remaining items connected workstream/maintenance actions rather than the current lead queue. Preserved the evidence limitations on R-09 and EDI data access.
2. The master blueprint's “Immediate next development” list included individualized public outreach, which could be mistaken for current authorization or sequencing. Retitled it as a longer-term blueprint-development agenda and explicitly stated that it is not the current operational priority queue; the owner-confirmed life-first direction governs current sequencing. The substantive agenda was retained, not deleted.
3. The public-edition guide described unconditional access to essentials but did not explicitly state the recorded money-free, non-profit-driven societal direction. Added that established direction and preserved the practical questions as open.

Fetched back all three files and verified each correction. These are editorial alignment changes, not new substantive policy decisions, and do not authorize outreach, pilots or other external actions. The public-edition guide's stated audit date remains 2026-12-28; this pass did not perform a full publication-readiness audit, so that date was not silently advanced.


## 25. Living-world and research-index navigation check — 2026-12-31

Extended the relative-link path scan to nine additional high-value indexes and research-control documents: MASTER_FRAMEWORK.md, GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_AND_RESEARCH_PROGRAMME.md, GLOBAL_LIVING_WORLD_KNOWLEDGE_ATLAS_INITIAL_REGISTER.md, RESEARCH_AGENDA_LEARNING_FROM_LIVING_SYSTEMS.md, RESEARCH_EVIDENCE_REGISTER.md, LIVING_WORLD_RESEARCH_PORTFOLIO_CROSSWALK_2026-12-30.md, OPEN_QUESTIONS.md, OPEN_PROBLEM_REGISTER.md, and CONSOLIDATED_WORKING_FRAMEWORK.md. The scan covered 67 relative Markdown links and found zero missing repository-path targets. Combined with the nine primary navigation documents in Section 23, the current scoped scan covers 18 documents and 383 relative links, with zero missing repository-path targets.

This remains a repository-path check only. It does not validate URL reachability, fragment anchors, link text accuracy, document meaning, external evidence citations, rendering or accessibility. The research agenda and register contain many dated work entries; historical next steps must continue to be read in light of the owner-confirmed life-first priority and current checkpoint. No mass rewriting or consolidation was warranted by this scan.


## 26. Decision-status and pause/resumption consistency check — 2027-01-01

Reviewed the decision/change log alongside Project Status, Foundational Principles, Project Purpose/Scope/Working Method, Current Project Checkpoint, Master Framework and Master Blueprint. The core distinctions are generally sound: formally adopted owner decisions (including the GitHub-first public contribution record) are separated from discussion agreements whose procedures remain unoperationalised; strategic-review recommendations remain proposals; research notes and audits are not promoted to policy; and the money-free, non-profit direction is not diluted into an undecided economic option. The Master Blueprint identifies itself as a working edition and distinguishes commitments, recorded user direction, working proposals and evidence.

One concrete chronology gap was found. The decision log recorded the project owner's temporary pause on 2026-12-30 and correctly said work could resume when asked, while Project Status and the current checkpoint already recorded the owner's explicit request to resume life-first work on 2026-12-31. The decision log did not yet record that resumption. Added a dated entry clarifying that the pause was lifted for requested work, that the life-first inquiry governs current sequencing, and that resumption does not adopt the strategic review's recommendations wholesale or authorise outreach, recruitment, pilots, spending or external commitments. This preserves rather than erases the original pause.

The review did not identify a basis for changing the status of the other sampled decisions. No proposals were upgraded to adopted decisions, no discussion agreements were represented as operational procedures, and no research finding was converted into a societal policy. This was a targeted status/chronology check of seven governing documents, not a full line-by-line audit of all 219 repository files. Further work remains: inspect dated historical next-action language in subject indexes and research notes, and conduct a publication-readiness pass on public entry points without changing the stated audit date unless the full checks are actually completed.


## 27. Historical next-action language and research-status housekeeping — 2027-01-01

Reviewed the Living Systems research agenda, Living-World Research Portfolio Crosswalk, Research and Evidence Register, and selected current R-09 evidence entries. Found stale instructions in the agenda to add X-10 to the register and select a first task; both were already completed. Also found the crosswalk's original five-item “Next actions” list had become ambiguous after subsequent work was recorded in Sections 8–15 and linked R-09 audits. Updated the agenda to distinguish completed setup from outstanding work, revised the crosswalk section into a progress record, and updated X-10's register status/action to reflect the existing crosswalk and first bounded R-09 task without implying that the broader evidence review is complete.

The edits preserve unresolved work: portfolio coverage is incomplete; the bibliography is selective; systematic review, fieldwork, community consultation and independent specialist review are not claimed; and invitations are not participation. No additional research question was selected and no scientific conclusion or foundational principle was changed. This was a targeted four-document consistency pass, not a comprehensive audit of all research notes or all repository files. Next housekeeping step: continue checking dated historical action language in additional subject notes and indexes, retaining genuine open research questions while clarifying completed versus outstanding actions.


## 28. Additional living-world subject-note and programme-priority check — 2027-01-01

Extended the historical-action scan to the distributed-intelligence, mycorrhizal, deep-sea sensory-ecology and global living-world atlas programme/register documents. The remaining next steps in the sampled distributed-intelligence and mycorrhizal notes remain genuinely outstanding (primary-source comparison, critical literature, and appropriate independent critique); they were not marked complete. The deep-sea note's follow-up remains partly open: the atlas register already contains a source-and-claims entry, but full primary-study extraction, claim-level records and coverage beyond the currently selected habitats remain outstanding. No external reviewer or participation was inferred.

One priority-language issue was corrected in the Global Living-World Knowledge Atlas programme. Its “immediate practical objective” previously foregrounded building a knowledge base for recognising unmet needs and collaborating on solutions. That wording was compatible with the connected societal purpose but did not clearly express the owner's reaffirmed sequencing. It now states that the current lead objective is evidence-based understanding of life itself and its Earth-system conditions; public knowledge infrastructure and application to human decisions remain connected purposes. This is a sequencing clarification, not a new scientific finding or change to the programme's approved direction.

This was a targeted sample, not a complete audit of all subject notes or all 219 tracked files. No remaining research tasks were silently closed.


## 29. Living-world coverage and balance audit — 2027-01-01

Completed a first-pass, index-led coverage audit across the Global Living-World Knowledge Atlas initial register and programme, Learning from Living Systems agenda, Living-World Research Portfolio Crosswalk, Research and Evidence Register and the blind-spot review method, using the R-09 coverage and linked research entries already recorded in those indexes. Added a detailed coverage matrix to Crosswalk Section 16 and a navigation pointer to the atlas initial register.

The matrix distinguishes programme scope from registered topics, selected-source desk syntheses, primary-study/dataset audits, systematic synthesis and actual independent review/participation. It finds that current LCSP materials include meaningful but uneven examples across microbes, fungi, plants, animals, marine/freshwater/terrestrial habitats, organism/population/community/ecosystem scales, selected life stages and evolutionary processes. Plants/soil/grassland/forest and selected aquatic cases are comparatively visible; many taxa, habitats, regions and life stages remain thin or untraceable in the current project map. Earth-system scope is broad in programme language but not yet matched by a comprehensive source map.

These are gaps in LCSP's currently mapped materials, not claims that scientific research on those subjects does not exist. The R-09 stream is not a representative sample of life and must not become the boundary of inquiry. No new flagship research question was selected; no equal-paper quota was imposed. The audit did not include a new external literature search, systematic review, raw-data analysis, fieldwork, consultation or independent review. No outside participation is claimed. The crosswalk gives explicit next-agent instructions for source tracing, provenance, gap refinement, preserving non-duplication, evidence maturity and continuity.

Changed files were fetched back and checked after commit. This remains a first-pass index-led audit, not a full file-by-file review of the repository or a global scientific coverage assessment.


## 30. Coverage-map traceability improvement and next-direction recommendation — 2027-01-01

Strengthened the first-pass coverage matrix by creating [LIVING_WORLD_COVERAGE_EVIDENCE_MAP_2027-01-01.md](LIVING_WORLD_COVERAGE_EVIDENCE_MAP_2027-01-01.md). The new file links taxonomic, habitat, life-stage, scale, cognitive/evolutionary and Earth-system coverage claims to exact existing LCSP research notes, R-09 audits and atlas entries; states what those files actually contain; and labels maturity and limits. This reduces the risk that broad programme scope is mistaken for completed research and makes it easier for future agents to trace claims without repeating exploratory work.

The improved map confirms that selected material exists across many groups and scales but remains uneven. Plant/soil/forest/grassland and selected aquatic work is comparatively visible; many taxa, habitats, regions and life stages remain thin or not traceably mapped. Earth-system domains are broad in programme scope but are not yet supported by a comprehensive project source map. The file explicitly states that these are LCSP portfolio gaps, not evidence that science is absent elsewhere.

Based on that gap, the crosswalk now recommends (without adopting) a bounded source-and-claims orientation map of Earth-system conditions sustaining and shaping life: water/hydrology; climate/energy; geology/soils/nutrient cycles; biosphere–Earth feedbacks; and limits/thresholds/timescales. It requires repository search before new notes, source provenance and counterevidence, separation of established Earth-system science from debated Gaia-related hypotheses and speculative planetary-intelligence proposals, and biological consequences traced across organisms/populations/habitats/life stages where possible. This recommendation is not an owner-approved research selection. No new external literature search, systematic review, raw-data analysis, fieldwork, consultation or independent review was conducted. The crosswalk, atlas register, audit and continuity log were updated; files were fetched back for verification.


## 31. Owner adoption and first Earth-system research orientation — 2027-01-01

The project owner confirmed the proposed Earth-system research direction on 2027-01-01. Updated the status from recommendation to adopted active research priority and created [Earth-System Conditions Sustaining and Shaping Life — Orientation Map](EARTH_SYSTEM_CONDITIONS_SUSTAINING_LIFE_ORIENTATION_MAP_2027-01-01.md). The map records an initial selective source orientation and a five-domain sequence: water/hydrology; climate/energy; geology/soils/nutrient cycles; biosphere–Earth feedbacks; and limits/thresholds/timescales.

The repository's recursive tree and relevant existing materials were checked before creating the new map. Existing materials already covered broad programme scope, water and ecological learning, stewardship, and selected aquatic/organism outcomes, but did not provide a consolidated source-and-claims orientation for the full Earth-system direction. The workstream was recorded in the decision log, current checkpoint, research agenda, atlas register (EARTH-01), Research and Evidence Register (X-11), coverage evidence map, crosswalk and continuity log.

The initial external orientation used selective NASA, IPCC and National Academies sources. It does not constitute a systematic literature search, domain-complete review, comprehensive primary-study appraisal, raw-data analysis, fieldwork, consultation, Indigenous knowledge-holder participation or independent review. No external outreach or consequential action was undertaken. The next task is to deepen the five domains with claim-level evidence and counterevidence, then select a biological case in an underrepresented part of the living-world portfolio.


## 32. Water and life — first-pass hydrology research — 2027-01-01

Following the owner's agreement to begin the adopted Earth-system workstream with water, checked the repository tree and inspected existing LCSP water-protection, water-foundations, aquatic-biodiversity, organism/population and counterevidence materials. Created [Water and Life — Hydrology Research Note](WATER_AND_LIFE_HYDROLOGY_RESEARCH_NOTE_2027-01-01.md) to complement, not duplicate, the existing human water-security and aquatic-outcome documents.

The note provides a selected-source synthesis of water pools/fluxes and their biological relationships; quantity, timing, connectivity, quality and accessibility; flow regimes; groundwater-dependent ecosystems; temporary waters; and a multi-decadal river-invertebrate example. It records important qualifications: responses differ among taxa and scales; connectivity can have opposing effects; most flow-ecology relationships in one long-term study were not statistically significant; temporary drying can be a natural ecological phase; and water quality cannot be inferred from quantity alone.

Updated the parent Earth-system orientation map, current checkpoint, research agenda, Research and Evidence Register, Atlas Initial Register and Agent Continuity Log. External sources consulted are listed in the note. This is not a systematic search/review, comprehensive evidence grading, raw-data analysis, fieldwork, monitoring, community or Indigenous knowledge-holder consultation, or independent specialist review. No flagship biological case was selected; Oregon groundwater-dependent ecosystems remain a candidate for later comparison only. Files are to be fetched back and checked after commit.


## 33. Water quality and aquatic organism condition — 2027-01-01

Created [Water Quality and Aquatic Organism Condition](WATER_QUALITY_AND_AQUATIC_ORGANISM_CONDITION_2027-01-01.md) as a companion to the first-pass hydrology note. The selected-source synthesis covers temperature, dissolved oxygen, salinity/ionic composition, pH, nutrients, contaminants, turbidity and suspended solids; biological mechanisms; organism-level condition endpoints; and counterweights concerning multiple-stressor interactions and heterogeneous responses. It consults reviews/meta-analyses on aquatic insect energetics, freshwater chemistry and pollutant toxicity, salinity under multiple stressors, hydroclimatic extremes and river water quality, and freshwater deoxygenation.

The note does not claim universal thresholds or uniform responses. It distinguishes additive, antagonistic and synergistic stressor interactions, and records that river water-quality responses to extremes can be mixed and that dissolved oxygen has increased in a subset of rivers in the 2026 synthesis. The parent hydrology note and checkpoint now point to the new note. The next research step is life-stage-specific exposure windows and paired water-chemistry/organism-outcome studies, followed by groundwater-dependent, temporary-water and marine/coastal systems.

This is not a systematic review, formal evidence grading, raw-data analysis, fieldwork, monitoring, consultation, Indigenous knowledge-holder participation or independent specialist review. No flagship case was selected. Files were to be fetched back and checked after commit.



## 34. Water, life stages and exposure windows — 2027-01-01

Created [Water, Life Stages and Exposure Windows](WATER_LIFE_STAGE_DEPENDENCE_AND_EXPOSURE_WINDOWS_2027-01-01.md) after checking the repository tree and inspecting existing R-09 life-stage, aquatic organism/population, amphibian/fungal/microbial and marine/freshwater context material. The new note complements rather than replaces existing work. It compares selected evidence for amphibian hydroperiod and metamorphosis; river-fish embryo/larval microhabitats; aquatic-insect temporary-water strategies; aquatic-plant seed dormancy and germination; microbial/fungal drying–rewetting responses; and estuarine fish larvae.

The note records the importance of stage-specific exposure windows, timing/duration and actual microhabitat conditions; it does not infer universal water thresholds. It explicitly preserves context-dependent effects of drying and fluctuation, the possibility of hidden turnover beneath stable aggregate counts, and the distinction among hatching, germination, activity, survival, recruitment and later reproduction. The checkpoint, agenda, evidence register, Atlas register, Earth-system orientation map and continuity log were updated. This is selected-source desk research only, not systematic review, raw-data analysis, fieldwork, consultation or independent specialist review. No flagship case selected.



## 35. Comparative water-system evidence map — 2027-01-01

Created [Water Systems — Comparative Evidence Map Across Four Hydrological Settings](WATER_SYSTEMS_COMPARATIVE_EVIDENCE_MAP_2027-01-01.md) after checking existing life-stage, organism-outcome and Earth-system material. It compares groundwater-dependent ecosystems, temporary waters, rivers/floodplains/hyporheic zones, and estuarine/coastal transitions. The evidence map distinguishes hydrological event sequences, life stages and microhabitats, and preserves mixed/contrary findings: drying and inundation can each be beneficial or harmful depending on context; floods may favour alien species when timing mismatches native reproductive requirements; groundwater literature has geographical/ecological bias; and aggregate measures cannot stand in for organism/population outcomes.

Updated project navigation and status records. No flagship case selected. This is selected-source desk research only, not systematic review, formal evidence grading, raw-data analysis, fieldwork, consultation or independent specialist review. Re-fetch changed files and check workflow status before reporting completion.



## 36. Primary-study water exposure–outcome matrix — 2027-01-01

Created [Primary-Study Water Exposure–Outcome Matrix — First-Pass Extraction](PRIMARY_STUDY_WATER_EXPOSURE_OUTCOME_MATRIX_2027-01-01.md) after reviewing existing R-09 aquatic organism, microbial/fungal and E249/E284 material and the new four-setting comparative water map. The extraction spans groundwater fauna, temporary-pond ciliates and microbial eukaryotes, groundwater microbial communities, aquatic plant seedlings, marine gastropod larvae and soil protists. It explicitly records exposure measurement scale, life stage or sampling unit, biological endpoint, study design and limitations.

Important interpretive safeguards: community composition and gene copies are not individual survival/condition; community recovery after refill does not prove survival of the same organisms; plant germination and seedling growth do not establish lifetime reproductive success; and exact microhabitat exposure is stronger evidence than a broad habitat-level proxy. Updated checkpoint, agenda, evidence register, Atlas, Earth-system orientation map, decision implementation status and continuity log. Selected extraction only, not systematic review, raw-data analysis, fieldwork, consultation or independent specialist review.




## 37. Direct water-exposure life-history endpoint extension — 2027-01-01

Added [Water Exposure and Direct Life-History Endpoints — Targeted Primary-Study Extension](WATER_DIRECT_LIFE_HISTORY_ENDPOINTS_2027-01-01.md) after extending the paired exposure–outcome work beyond immediate survival and community proxies. The note records primary studies on mycorrhizal fungal hyphal development/sporulation and phosphorus transport, springtail reproduction versus growth/survival under measured soil water potential, marine larval salinity exposure and post-settlement/juvenile carry-over, oyster source-population differences, and wetland flooding effects on mycorrhizal colonisation/host plants. It preserves contrasting results and study-specific limitations.

Updated checkpoint, evidence register, Atlas register, Earth-system orientation map, decision implementation record and research agenda. This is selected primary-study research only, not systematic review, exhaustive search, formal evidence grading, meta-analysis, raw-data reanalysis, fieldwork, consultation or independent review. No flagship case selected.


## 38. Protist dormancy and rewetting evidence extension — 2027-01-01

Added [Protist Dormancy, Drying and Rewetting — Direct Life-History Evidence](PROTIST_DORMANCY_AND_REWETTING_LIFE_HISTORY_EVIDENCE_2027-01-01.md). The note compares amoebal wet–dry encystment in soil microcosms; desiccation/freezing survival of two ciliate cyst species with differing soil-matrix dependence; and a bromeliad-tank ciliate's motile-cell collapse, cyst formation, viability, excystment and food-dependent proliferation. It separately records a food-driven active/cystic ciliate population study (not a drought manipulation) and semi-field community moisture evidence (not individual viability tracking).

Updated checkpoint, research agenda, evidence register, Atlas register, Earth-system orientation map, decision implementation record and continuity log. Core safeguards: encystment is not active feeding/growth; cyst abundance is not viability; excystment is not sustained population recovery; community abundance is not individual survival. Selected-source synthesis only, not systematic review, raw-data reanalysis, fieldwork, consultation or independent review.
undefined

## 39. Local persistence, dormant emergence and recolonisation evidence — 2027-01-01

Added [Local Persistence, Dormant-Stage Emergence and Recolonisation After Drying — Selected Evidence Map](LOCAL_PERSISTENCE_DORMANT_EMERGENCE_RECOLONISATION_EVIDENCE_MAP_2027-01-01.md). The selected-source synthesis extends prior protist work to bacterioplankton, temporary-stream macroinvertebrates and wetland plants. It distinguishes active persistence in moist refuges, emergence from local dormant eggs/cysts/seeds, external recolonisation and mixed assembly. It documents limits on source attribution: post-refill community similarity does not prove same-individual survival or identify whether organisms came from a local dormant bank or external sources. Local seed banks can be persistent but finite/depletable; dispersal timing can influence reassembly.

Updated checkpoint, research agenda, evidence register, Atlas register, Earth-system orientation map, decision implementation record and continuity log. This is implementation of the already-agreed water research direction, not a new foundational decision. Selected-source desk synthesis only; no systematic review, field source attribution, raw-data reanalysis, fieldwork, consultation or independent review.


## 40. Source-attribution methods guide — 2027-01-01

Added [Source Attribution Methods for Post-Disturbance Recovery — Evidence and Inference Guide](SOURCE_ATTRIBUTION_METHODS_FOR_POST_DISTURBANCE_RECOVERY_2027-01-01.md). It compares environmental/sedimentary DNA, population genetic assignment, parentage/close-kin analysis, microbial strain-resolved sequencing, individual mark–recapture/PIT/telemetry, local dormant-stage emergence assays, exclusion/addition experiments and hydrological source mapping. It defines distinct inference levels: DNA detection, organism/propagule presence, viability, local or external origin, establishment, demographic contribution and multi-generation flourishing.

Key safeguards: eDNA may be transported or persist after organisms are absent; assignment depends on source differentiation and representative sampling; tag studies must model detection and emigration; local emergence assays demonstrate local potential but not necessarily contribution to field recovery. Taxon-specific combinations and repeated sampling are needed. Updated checkpoint, research agenda, evidence register, Atlas register, Earth-system orientation map, decision implementation record and continuity log. This implements the established water research direction; no new foundational decision, systematic review, field attribution, fieldwork, consultation or independent review is claimed.


## 2027-01-01 — Dormant-reserve research continuity

Added [DORMANT_BIOLOGICAL_RESERVES_REPLENISHMENT_MAINTENANCE_DEPLETION_2027-01-01.md](DORMANT_BIOLOGICAL_RESERVES_REPLENISHMENT_MAINTENANCE_DEPLETION_2027-01-01.md). This follows the existing water–life, protist dormancy, local persistence/recolonisation and source-attribution notes without replacing them.

The new note compares wetland plant seed banks, zooplankton resting eggs, temporary-stream invertebrate sediment banks and microbial dormancy. It separates production/deposition, viability, dormancy release, emergence, establishment, reproduction and replenishment. Selected evidence indicates finite, taxon-specific reserves and possible depletion under repeated/prolonged drying; external dispersal may complement local banks. Next bounded question: disturbance frequency relative to maturation and replenishment. Gaps: multi-year field reserve balances, protist/fungal banks, groundwater-dependent organisms, and sediment redistribution. No systematic review, fieldwork, consultation, Indigenous knowledge-holder engagement or independent review was performed. No new foundational decision was made.


## 2027-01-01 — Next-generation reserve replenishment evidence

Added [NEXT_GENERATION_RESERVE_REPLENISHMENT_AND_DISTURBANCE_INTERVALS_2027-01-01.md](NEXT_GENERATION_RESERVE_REPLENISHMENT_AND_DISTURBANCE_INTERVALS_2027-01-01.md). This note follows the previous dormant-reserves synthesis and asks whether populations complete reproduction and replenish viable banks before the next disturbance. Evidence spans a three-year field resting-egg study, aquatic plant seedling/reproduction and hydroperiod experiments, and fungal propagule-form-specific infectivity. It reinforces that emergence is not establishment and that a short wet phase may permit recruitment but not replenishment. No universal interval is inferred. No systematic review, fieldwork, consultation or independent review is claimed.


## 2027-01-01 — Connected habitats and ecological support audit entry

Added [CONNECTED_HABITATS_REFUGIA_AND_ECOLOGICAL_SUPPORT_FOR_RECOVERY_2027-01-01.md](CONNECTED_HABITATS_REFUGIA_AND_ECOLOGICAL_SUPPORT_FOR_RECOVERY_2027-01-01.md). The note extends the water/reserve-renewal thread to networks of refuges, source populations, resources and ecological interactions. It explicitly records the counterexample that a refuge can support resident persistence without supplying recolonists, and that perennial sources may be critical. Connectivity can carry organisms/resources and also stressors; no universal benefit is inferred. Selected-source desk synthesis only.


## 2027-01-01 — Ecological relationships audit entry

Added [ECOLOGICAL_RELATIONSHIPS_FOOD_WEBS_MUTUALISMS_AND_ECOSYSTEM_PROCESSES_2027-01-01.md](ECOLOGICAL_RELATIONSHIPS_FOOD_WEBS_MUTUALISMS_AND_ECOSYSTEM_PROCESSES_2027-01-01.md). This selected-source note covers food webs, mutualisms/pollination, decomposition and nutrient transfer, and ecosystem engineering. It distinguishes interaction networks from ecosystem functions and organism/population outcomes. Counterweights include drought-related food-web flow reduction despite preserved network properties, context-dependent pollinator effects, and beaver engineering that increased landscape plant richness in one setting but reduced local stream invertebrate richness while increasing production in another. Targeted desk synthesis only.


## 2027-01-01 — Life-cycle dependencies audit entry

Added [LIFE_CYCLE_DEPENDENCIES_AND_STAGE_SPECIFIC_ECOLOGICAL_REQUIREMENTS_2027-01-01.md](LIFE_CYCLE_DEPENDENCIES_AND_STAGE_SPECIFIC_ECOLOGICAL_REQUIREMENTS_2027-01-01.md). This selected-source note examines stage-specific habitat, resource and partner dependencies; metamorphic survival and adult recruitment; orchid pollinator/mycorrhizal requirements; and the gap between seed arrival and seedling establishment. It distinguishes evidence types and avoids a universal life-cycle template. Desk synthesis only.


## 2027-01-01 — Cross-taxon life-cycle dependencies audit entry

Added [CROSS_TAXON_LIFE_CYCLE_DEPENDENCIES_INSECTS_MARINE_LIFE_FUNGI_PROTISTS_2027-01-01.md](CROSS_TAXON_LIFE_CYCLE_DEPENDENCIES_INSECTS_MARINE_LIFE_FUNGI_PROTISTS_2027-01-01.md). Selected-source comparison covers insect host plants/adult resources, marine nursery and adult habitat links, fungal spore/substrate/partner requirements, and protist life-history knowledge gaps. It separates resource use, arrival, juvenile density, development and adult recruitment. Not systematic or independently validated.


## 2027-01-01 — Partner loss and ecological cascades audit entry

Added [ECOLOGICAL_DEPENDENCY_PARTNER_LOSS_REDUNDANCY_AND_CASCADING_EFFECTS_2027-01-01.md](ECOLOGICAL_DEPENDENCY_PARTNER_LOSS_REDUNDANCY_AND_CASCADING_EFFECTS_2027-01-01.md). Selected-source synthesis covers interaction loss, partner substitution, pollination and seed-dispersal networks, predator identity/phenology, habitat-mediated mutualism disruption and modelled network cascades. Evidence types and limits are stated; simulations are not field observations. Desk synthesis only.


## 2027-01-01 — Pollinator replacement research audit entry

Added [POLLINATOR_LOSS_REPLACEMENT_EFFECTIVENESS_AND_PLANT_REPRODUCTION_2027-01-01.md](POLLINATOR_LOSS_REPLACEMENT_EFFECTIVENESS_AND_PLANT_REPRODUCTION_2027-01-01.md). Selected-source note compares pollinator loss, functional complementarity, honeybee substitution limits, plant mating systems, pollen quality and seed/fruit outcomes. It identifies the gap between reproductive measures and multi-generation recruitment. Desk synthesis only.


## 2027-01-01 — Predator loss and trophic regulation audit entry

Added [PREDATOR_LOSS_REPLACEMENT_AND_TROPHIC_REGULATION_2027-01-01.md](PREDATOR_LOSS_REPLACEMENT_AND_TROPHIC_REGULATION_2027-01-01.md). Selected-source synthesis covers predator identity/diversity, functional complementarity, intraguild predation, behavioural effects, trophic cascades and restoration limits. It distinguishes field experiments, meta-analyses, long-term observations and community models. Desk synthesis only.


## 40. Host–symbiont partner switching research record

Added [HOST_SYMBIONT_LOSS_PARTNER_SWITCHING_AND_COMPLETE_LIFE_CYCLE_2027-01-01.md](HOST_SYMBIONT_LOSS_PARTNER_SWITCHING_AND_COMPLETE_LIFE_CYCLE_2027-01-01.md). The note compares orchid–fungal developmental shifts, experimental obligate aphid symbiont replacement, coral symbiont shuffling/inheritance and protist prey/symbiont dependencies. It explicitly separates partner presence, association, function, development, survival, reproduction, offspring viability and multi-generation persistence. It is a selected-source synthesis, not a systematic review or independent validation. The relevant continuity records were fetched before editing; updated records must be fetched after writes before claiming verification. No new foundational decision was made.


## 41. Ecological recovery and succession research record

Added [ECOLOGICAL_RECOVERY_SUCCESSION_AND_LONG_TERM_LIFE_OUTCOMES_2027-01-01.md](ECOLOGICAL_RECOVERY_SUCCESSION_AND_LONG_TERM_LIFE_OUTCOMES_2027-01-01.md). This first bounded synthesis compares pulse-disturbance meta-analysis, global recovery debt, wetland restoration, forest succession/chronosequences, long-lived understory plants, repeated coral heatwaves, coral recruitment and soil bacterial succession. It distinguishes resistance, recovery rate, resilience, succession and restoration, and emphasizes that aggregate abundance/biomass/cover can recover while composition, population fitness, life-cycle completion and relationships remain altered. Selected-source synthesis only; no systematic review, raw-data reanalysis, fieldwork, monitoring, consultation or independent review. This connected research does not supersede the adopted Earth-system lead.


## 42. Comparative ecological recovery case matrix record

Added [COMPARATIVE_ECOLOGICAL_RECOVERY_CASE_MATRIX_2027-01-01.md](COMPARATIVE_ECOLOGICAL_RECOVERY_CASE_MATRIX_2027-01-01.md). Selected comparisons span central Panama secondary forest, northern Michigan post-fire soil invertebrates, wetland restoration synthesis, Waiau wetland refugia after drought, eight-year intermittent-stream restoration, Moorea reef recovery, Great Barrier Reef fish after coral loss, Florida Keys coral restoration, Moab dryland soil bacteria and temperate grassland plant–soil legacies. The matrix distinguishes physical recovery from biological recovery and records taxon, life-stage, community and process limitations. Selected-source comparison only; not systematic or independently validated.


## 2027-01-01 — Freshwater population-renewal case study added

Added [Freshwater Refuge, Recolonisation and Population Renewal — Comparative Case Study](FRESHWATER_REFUGE_RECOLONISATION_AND_POPULATION_RENEWAL_CASE_STUDY_2027-01-01.md), based on primary field studies from the Waiau River mouth ponds and three intermittent streams in southeastern Australia. The note explicitly distinguishes refuge-associated persistence and recolonisation from demonstrated demographic renewal. It records that neither case measures a complete population sequence through reproduction and next-generation recruitment. Connected checkpoint, evidence register, research agenda, Atlas Initial Register, refuge synthesis and continuity records were updated. This is a targeted desk synthesis only; no fieldwork, consultation, independent review or workflow validation is claimed.


## 2027-01-01 — Additional fish demographic evidence added

Added [Freshwater Fish Survival, Recolonisation and Recruitment — Additional Field Evidence](FRESHWATER_FISH_SURVIVAL_RECOLONISATION_AND_RECRUITMENT_EVIDENCE_2027-01-01.md). It adds selected studies of juvenile Coho mark–recapture survival, post-drought fish/crayfish repopulation involving immigration and reproduction, a 2025 translocation study with young-of-year evidence, and a 2024 fish-community annual drying/rewetting study. The note distinguishes apparent survival from true survival, natural recolonisation from translocation, young-of-year evidence from recruitment to adulthood, and community recovery from multi-generation persistence. A source-author correction was made after checking the primary bibliographic record. Connected checkpoint, evidence register, agenda, Atlas register, freshwater case study and continuity records updated. No fieldwork, consultation, independent review or workflow pass claimed.


## 2027-01-01 — Cross-taxon repeated-disturbance synthesis added

Added [Cross-Taxon Evidence on Repeated Disturbance and Next-Generation Renewal](CROSS_TAXON_REPEATED_DISTURBANCE_AND_NEXT_GENERATION_RENEWAL_2027-01-01.md). The note extends the freshwater demographic thread to aquatic plants, zooplankton, protists, fungi and soil microbes, preserving differences in study design and endpoints. It explicitly avoids equating germination/hatching with population renewal, community similarity with individual survival, fungal richness with functional colonisation, or microbial biomass with growth. Connected checkpoint, evidence register, agenda, Atlas register, Earth-system orientation map, decisions log, reserve notes and continuity log updated. Targeted desk synthesis only; no fieldwork, consultation, independent review or workflow pass claimed.


## 2027-01-01 — Ecological capacities across generations synthesis added

Added [Ecological Capacities That Maintain Life Across Generations](ECOLOGICAL_CAPACITIES_MAINTAINING_LIFE_ACROSS_GENERATIONS_2027-01-01.md). It synthesises selected long-term biodiversity experiments, plant–soil microbial legacy research, biodiversity/global-change meta-analysis, functional-redundancy evidence, metacommunity ecology and ecological-memory literature. The seven-capacity framework is explicitly provisional; the note records empirical limits and identifies genetic/evolutionary capacity as the next evidence gap. Checkpoint, evidence register, agenda, Atlas, Earth-system map, decision log, continuity log and connected recovery/ecological-relationship notes updated. Desk research only; no fieldwork, consultation, independent review or workflow pass claimed.


## 2027-01-01 — Genetic diversity and adaptive persistence synthesis added

Added [Genetic Diversity, Effective Population Size and Adaptive Persistence](GENETIC_DIVERSITY_EFFECTIVE_POPULATION_SIZE_AND_ADAPTIVE_PERSISTENCE_2027-01-01.md). It records selected evidence and limitations on effective population size, genome-wide variation, inbreeding, gene flow, local adaptation, genetic rescue and multi-generation outcomes. Updated checkpoint, evidence register, agenda, Atlas, decision log, continuity log, ecological-capacities synthesis and Earth-system orientation map. Desk research only; no intervention, fieldwork, consultation, independent review or workflow pass claimed.
