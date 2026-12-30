# LCSP Project Continuity, History, and Recovery Protocol

**Status:** Adopted project continuity protocol. This document defines how LCSP preserves its work, decisions, evidence, revisions, and direction so that work can resume after a lost conversation, change of assistant, personnel change, repository migration, or other interruption.

## 1. Purpose and limits

LCSP should be recoverable from durable project records rather than depending on any one conversation, person, AI system, device, or service.

No single online service can guarantee preservation "no matter what." GitHub provides a durable, version-controlled primary record, but it is not an independent backup against every form of loss, account compromise, deletion, outage, or service change. LCSP should therefore maintain more than one independent copy as the project develops.

## 2. Sources of truth

Use this order when records disagree:

1. **Current approved project decisions and principles** in the relevant canonical documents.
2. **The Git history** for the chronology of edits and the exact prior contents of tracked files.
3. **The Decision and Change Log** for why a direction, principle, or proposal was adopted, revised, paused, or rejected.
4. **Project Status and the Research/Evidence Registers** for current state, work in progress, evidence status, and next actions.
5. **Recovery records and conversation handovers** for context not yet fully incorporated into canonical documents.

A conversation summary is a navigation aid, not a substitute for source documents or original evidence. If an original source cannot be recovered, record the gap; do not invent or silently reconstruct it as verbatim text.

## 3. Required continuity records

Maintain and cross-link these records:

- **README.md:** concise entry point and links to the authoritative project documents.
- **PROJECT_STATUS.md:** current state, completed and verified work, active priorities, blockers, and limitations.
- **RECOVERY_REGISTER.md:** recovered historical commitments, provenance labels, missing original material, and recovery gaps.
- **PROJECT_DECISIONS_AND_CHANGE_LOG.md:** dated decisions, user-approved direction changes, rationale, alternatives considered, consequences, status, and links to affected documents/commits.
- **RESEARCH_EVIDENCE_REGISTER.md and atlas registers:** research questions, sources, claims, evidence quality, counterevidence, uncertainty, and review status.
- **This protocol:** how to restore project context and preserve independent copies.
- **A dated session handover:** what changed in the latest work session, what was verified, what remains unverified, and the next bounded tasks.

## 4. Record every meaningful change

For each significant decision or change of direction, record:

- date;
- what changed;
- whether it is a user-stated commitment, approved principle, working proposal, evidence-based finding, or unresolved question;
- why it changed and what prompted the change;
- evidence and sources, where relevant;
- affected documents and links to the relevant commit;
- implications, risks, trade-offs, and unresolved questions;
- whether the change is proposed, approved, implemented, tested, or superseded.

Do not erase earlier directions simply because the project evolves. Preserve the history and explain what replaced what. Correct errors transparently.

## 5. Evidence and status discipline

Every project record must distinguish:
- values and ethical commitments;
- hypotheses and research questions;
- proposals and candidate mechanisms;
- established findings;
- evidence-supported but context-dependent findings;
- contested claims and counterevidence;
- tested outcomes;
- unknowns and assumptions.

Never describe a document as published, deployed, verified, tested, accepted by contributors, or effective unless the relevant state has actually been checked. A public document is not proof that its proposal works. A research note is not a systematic review unless it follows a documented systematic method.

## 6. Recovery procedure after a reset

A new assistant, collaborator, or project maintainer should:

1. Open the repository README and this protocol.
2. Read PROJECT_STATUS.md and RECOVERY_REGISTER.md.
3. Read PROJECT_DECISIONS_AND_CHANGE_LOG.md.
4. Read the current foundational principles and relevant Master Blueprint sections.
5. Read the Global Living-World Knowledge Atlas programme and its initial register.
6. Review the Research and Evidence Register and the latest dated session handover.
7. Check the repository's recent commits and open issues before claiming what is current.
8. Confirm the current branch, deployment state, and any external platform status rather than relying on older summaries.
9. Continue only from verified state; list uncertainties and missing records explicitly.

A concise handover should include: project purpose; current approved principles; current architecture; verified repository and deployment state; decisions made since the last handover; active research; open questions; blockers; next bounded tasks; and links to the relevant files and commits.

## 7. Independent backups

The GitHub repository is the primary public version-controlled record. As a resilience measure, maintain periodic full repository exports (including Git history) in at least one independent storage location, ideally with an additional offline or separately controlled copy. Keep dated releases or snapshots for major milestones. Verify that exports can actually be restored. Do not store passwords, access tokens, private personal data, or confidential contributor information in the public repository.

An independent mirror or backup is a planned resilience measure until its existence and successful restore have been verified and documented.

## 8. Project scope and preventing drift

LCSP's purpose is to help develop a society that protects life, dignity, freedom, essential needs, and the living world. The Global Living-World Knowledge Atlas deepens that purpose by studying the conditions and relationships on which life depends, alongside human societies and their institutions.

The research scope may be broad; active work must remain bounded. Maintain a small number of current priorities, each with a concrete output, evidence standard, owner or responsible contributor where known, and a review point. Do not confuse a large research agenda with completed research or practical progress.

Review new directions against the project's purpose, ethical commitments, evidence, feasibility, and opportunity costs. A direction can be valuable without being urgent. It may be staged, paused, or declined without being lost from the historical record.

## 9. Continuity principle

**LCSP's memory must be larger than any one conversation and more reliable than anyone's recollection. Preserve what was decided, why it was decided, what evidence supports it, what changed, what remains uncertain, and how to resume the work.**

## Consolidated recovery starting point — 2026-12-29

The [Master Project Record and Recovery Handover — 2026-12-29](MASTER_PROJECT_RECORD_AND_RECOVERY_HANDOVER_2026-12-29.md) is now the concise consolidated starting point for reconstructing LCSP's purpose, principles, established directions, research programme, evidence standards, active focus, current limitations and priorities. It is a living summary and must be read alongside the canonical source documents listed in this protocol. It does not replace original sources, exact Git history, the detailed Recovery Register, or the Decisions and Change Log. Amend it when the project changes, preserve prior versions through Git, and clearly label provenance and uncertainty.
