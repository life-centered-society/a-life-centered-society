# LCSP Agent Work Record and Handover Standard

**Status:** Mandatory repository-wide operating standard for every human or AI agent contributing substantive LCSP work.  
**Purpose:** Preserve continuity, prevent repeated work, make evidence and changes traceable, and let the next contributor resume without relying on private chat history.

## 1. Non-negotiable rule

Every agent must leave a durable, readable record of every substantive work session before handing work on. A session is not complete merely because an answer, search, draft or repository edit exists. The record must let the next agent establish what was actually done, what was not done, what was learned, what remains uncertain, and where to continue.

This applies to research, synthesis, planning, governance, technical work, repository housekeeping, external-source checks and implementation. Tiny administrative actions may be recorded in a concise batch entry; substantive work must have its own clear handover.

## 2. Before starting: read, reconcile, then act

1. Read `CURRENT_PROJECT_CHECKPOINT.md`, `PROJECT_HANDOVER_AND_AGENT_START_HERE.md`, `AGENTS.md`, `PROJECT_STATUS.md`, the latest `AGENT_CONTINUITY_LOG.md` entry and newer comments on Continuity Desk issue #46.
2. Read the exact task, relevant canonical decisions, existing source/evidence records and any linked predecessor handover.
3. Check current repository state and timestamps. Do not assume a previous agent's “next step” remains current.
4. Search the repository and evidence register for the topic, claim, study, file or method before doing new research. Check for prior negative results, limitations, unresolved questions and deferred work.
5. State the precise task boundary and what would count as completion. If the task overlaps existing work, explain what is genuinely new.
6. Preserve the current project priority and decision status. Do not silently convert a proposal into an adopted decision.

## 3. During work: maintain provenance and a work ledger

Keep enough notes to record, at minimum:

- Exact repository paths, issue/PR numbers, URLs, source titles, authors, publication dates, DOI/identifiers and access dates as relevant.
- Which files or source sections were actually read, and whether access was full text, abstract, metadata, snippet, extracted text or inaccessible.
- Searches performed, important query terms and meaningful search boundaries; do not imply exhaustive search when it was not exhaustive.
- Study design, taxon/system, treatment/comparison, sample or experimental context when available, measured endpoints, scale and time horizon.
- The specific claim each source supports, and what it does not support.
- Evidence type: primary experiment, field observation, model, review, synthesis, hypothesis, or cross-source interpretation.
- Uncertainty, counterevidence, null/negative findings, confounds, alternative explanations and limitations.
- Distinction between directly measured links within one study and connections inferred by comparing separate studies.
- Any proposed next action and why it follows from the evidence.

Do not upgrade evidence maturity because a result is repeated in another LCSP summary. Trace material claims to the underlying source where feasible.

## 4. Required end-of-session handover

For every substantial session, append a dated entry to `AGENT_CONTINUITY_LOG.md` and post a concise matching handover to Continuity Desk issue #46. Include all fields below; write “none” or “not checked” rather than omitting material fields.

1. **Agent/session:** identify contributor only if known; never invent identity.
2. **Purpose and task boundary:** what was asked and what was in/out of scope.
3. **Starting point/reconciliation:** latest handover read, live state checked, conflicts or stale instructions reconciled.
4. **Sources inspected:** exact paths, issue/PR references, URLs, source identifiers, sections and access level.
5. **Work performed:** actual searches, analyses, comparisons, calculations, tests or decisions attempted.
6. **Findings:** concise result, with claim-level source links and evidence status.
7. **Not done:** planned or tempting tasks not performed; make limits explicit.
8. **Changes made:** exact files/sections/issues/PRs, commit SHA or link; say “none” if none.
9. **Verification:** fetch-back, test, build, reproduction or independent check performed; report result and what verification does not establish.
10. **Decision status:** distinguish owner-approved direction, formally adopted project decision, proposal, recommendation, hypothesis and no decision.
11. **Unresolved questions/blockers:** uncertainty, missing access, contradictory evidence, incomplete review.
12. **Duplication warning:** related prior work that must not be repeated, and what specific new question would justify revisiting it.
13. **Deferred items:** relevant items added to or retained in the deferred register, with reason and trigger for return.
14. **Next action:** one bounded, actionable next step, with exact starting files/sources and expected output.
15. **Do-not-assume list:** anything the next agent might mistakenly infer (e.g. full text read, exhaustive search, all files audited, test passed, decision adopted, external action authorised).

## 5. Record changes safely

- Fetch the current file and SHA before editing; never overwrite a newer version from stale content.
- Make focused edits; preserve unrelated content and existing IDs/links.
- After every repository write, fetch the changed file back and verify the expected section/content and current SHA.
- Record commit SHA, resulting content SHA where available, and fetch-back outcome.
- If a write or verification fails, report it plainly. Do not describe intended edits as completed.
- Do not claim an issue comment, notification, test, backup, deployment or external action succeeded unless its result was returned and checked.
- If unable to write the log, state exactly why and leave the best permitted handover; never pretend continuity was recorded.

## 6. Prevent repeated work

Before new research, search the repository for the topic, claim, source, organism, method and endpoint. Check the central integration matrix, source register, deferred coverage register and prior handovers.

When a question has already been investigated:
- Link the prior work and summarise its actual result and limitations.
- Do not repeat the same introductory overview or re-run the same search without a reason.
- Revisit only to verify a disputed claim, access a previously unavailable source, test a specific unresolved connection, incorporate material new evidence, correct an error, or answer a newly defined question.
- State exactly what is different from the earlier work.
- If no meaningful new work is possible, say so and recommend the next distinct step.

A missing file or an unindexed search result is not proof that research was never done. Distinguish repository documentation gaps, access gaps and genuine scientific-literature gaps.

## 7. Research-specific evidence discipline

For every material claim, record source, design, taxon, context, endpoint, scale, time horizon and access/verification status where available. Keep direct evidence separate from interpretation. Do not conflate:

- environmental stimulus, predictive cue, organism-produced signal, material transfer and communication;
- sensing/detection, assessment, cognition and response;
- phenotype change, adaptive plasticity and demonstrated fitness benefit;
- individual condition, survival, reproduction, offspring viability, recruitment, population persistence, ecosystem function and flourishing;
- resistance, recovery, reorganisation, recolonisation and renewal.

A cross-source pathway is a useful synthesis but is not a within-study causal demonstration. Label each link accordingly. Preserve null findings and counterexamples.

## 8. Privacy, authority and decisions

Do not place private conversation content, personal owner details, credentials or sensitive information in public repository records. Record only project-relevant decisions and work. AI contributions are assistance, not independent validation, consent, lived experience or public opinion. No agent may infer permission for spending, outreach, recruitment, fieldwork, deployment, account creation or other consequential external actions from a research task. Owner approval and project safeguards still govern.

## 9. Handover quality check

Before closing a session, ask:

- Could a new agent identify exactly where to start without asking the owner to repeat context?
- Can each important claim be traced to a source and evidence type?
- Is it clear what was done versus merely proposed?
- Are changed files and verification results linked?
- Is unfinished work clearly separated from completed work?
- Have repeated-work risks and deferred items been recorded?
- Is the next step bounded and justified?

If any answer is no, improve the handover before ending the session.

## 10. Standard entry template

```markdown
### YYYY-MM-DD — [session title]

- **Agent/session:**
- **Purpose and boundary:**
- **Starting point/reconciliation:**
- **Sources inspected (with access level):**
- **Work performed:**
- **Findings and evidence status:**
- **Not done / scope limits:**
- **Changes made:**
- **Verification:**
- **Decision status:**
- **Unresolved questions/blockers:**
- **Duplication warning:**
- **Deferred items:**
- **Next action:**
- **Do not assume:**
```

This standard is mandatory for continuity. The log and issue thread are handover/navigation records; canonical decision documents and source/evidence records remain authoritative.
