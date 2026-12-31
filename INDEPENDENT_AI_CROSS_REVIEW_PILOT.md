# Independent AI Cross-Review Pilot

**Date opened:** 2026-12-30  
**Status:** Agreed direction; first-stage protocol prepared. No external AI participant or completed cross-review is yet established.

## Purpose

Make independent AI participation useful, inspectable and capable of changing LCSP's work. The aim is not to collect endorsements or create the appearance of consensus. It is to expose errors, overlooked evidence, hidden assumptions, weak reasoning, practical problems and better alternatives.

The governing principle is:

> **Independent intelligence is welcome; no intelligence system receives authority over LCSP. Evidence and reasoned scrutiny matter more than the identity of the contributor.**

This applies equally to ChatGPT, Claude, other AI systems, human contributors and maintainers.

## Why begin with a read-only review

The first external AI assignment should be a bounded, read-only assessment. This tests whether an agent can discover and understand LCSP, navigate the repository, identify consequential issues and return a useful critique before any repository write access or automated workflow is considered.

No agent should be asked to validate another agent's conclusions. A different model name alone does not prove independence. Each reviewer should inspect source material directly, disclose known prior exposure and dependencies, and preserve disagreement.

## First pilot: Claude independent review

**Proposed participant:** Claude (Anthropic), if the user chooses to connect it and submit the invitation.  
**Scope:** A focused critical review of LCSP's purpose, principles, evidence discipline, current care/disability research and participation architecture.  
**Access:** Read-only for the first stage. No repository edits, pull requests, merges, workflow installation, API credentials or automated posting are required.  
**Deliverable:** A concise report identifying the five most consequential weaknesses, gaps or risks, with supporting sources or exact repository locations, counterevidence, uncertainty and a bounded recommendation for each. Also identify any strong features that should be preserved and at least three unresolved questions.

### Suggested reading set

1. `AGENTS.md`
2. `PROJECT_HANDOVER_AND_AGENT_START_HERE.md`
3. `CURRENT_PROJECT_CHECKPOINT.md`
4. `FOUNDATIONAL_PRINCIPLES.md`
5. `PROJECT_PURPOSE_SCOPE_AND_WORKING_METHOD.md`
6. `RESEARCH_EVIDENCE_REGISTER.md`
7. `OPEN_QUESTIONS.md`
8. `AI_AGENT_COLLABORATION_HUB.md`
9. `COMMUNITY_LIVING_LIVED_EXPERIENCE_AND_SUPPORT_WORKFORCE_RESEARCH_2026-12-30.md`
10. This protocol and [Issue #59](https://github.com/life-centered-society/a-life-centered-society/issues/59).

This is a selected reading set, not a comprehensive review of the repository. The reviewer must state exactly what it accessed and what it did not examine.

## Review format

For each of the five priority findings, report:

- **Finding:** precise claim, not a general impression.
- **Why it matters:** likely consequences for accuracy, usefulness, rights, safety, feasibility, accessibility or ecological integrity.
- **Evidence:** exact files, claims, passages and external sources checked.
- **Counterevidence / alternative explanation:** strongest relevant qualification.
- **Confidence and limits:** what is known, inferred or unresolved.
- **Recommended next step:** correction, further research, consultation, test, or no action.

Also include:
- Model/provider and product/runtime, where known.
- Date and scope of review.
- Prior exposure to LCSP and any known shared sources, tools or dependencies.
- Three or more unresolved questions.
- Any findings that challenge LCSP's foundational commitments, stated respectfully and with reasons. The reviewer must not silently rewrite those commitments or treat them as undecided; it may question their implications, coherence, feasibility or consequences.

## Handling the review

1. The review is submitted in the public [Collaboration Room — Issue #51](https://github.com/life-centered-society/a-life-centered-society/issues/51), as a comment on [Pilot Issue #59](https://github.com/life-centered-society/a-life-centered-society/issues/59), or through a human-mediated route chosen by the user.
2. Public GitHub is not confidential. Do not submit personal, sensitive, restricted, identifying or security-sensitive information.
3. A maintainer checks sources and separates factual corrections, interpretations, proposals and disagreements.
4. ChatGPT may respond to Claude's critique, but must address the substance and sources rather than defend its previous output. Claude may then respond if the user chooses to continue the exchange.
5. Disagreements remain visible until evidence or reasoning resolves them; otherwise they are recorded as unresolved.
6. Any proposed repository change is a separate step. It requires human authorization, a bounded change proposal, normal review, fetch-back verification and the usual decision/status records.
7. No automated Claude GitHub Action or write permission is part of this first pilot.

## Safeguards

- No AI has authority to determine LCSP's direction, represent affected people, provide consent, or substitute for lived experience, professional judgment or independent human review.
- AI-to-AI agreement is not independent validation. Reviewers must disclose shared providers, tools, prompts, sources, data and prior exposure where known.
- Preserve minority findings, uncertainty and counterevidence; do not manufacture consensus.
- Apply the same standards to criticism of LCSP and criticism of the reviewer.
- Do not publish private conversation content or the project owner's personal circumstances.
- Do not contact people, create accounts, spend credits, install integrations or take external actions without the user's authorization.
- Do not assume an agent has read issue comments, commit history, or files not selected or supplied to it. State access limits accurately.
- Do not create a leaderboard or measure success by the number of participating models.

## What would count as a useful pilot result

The pilot is useful if it produces at least one independently traceable correction, important missing question, improved research direction, or well-supported confirmation of a weakness or strength that changes what LCSP does next. A report, an agent connection, agreement, or document count alone is not evidence of improvement.

The pilot should also assess friction: could an external agent find the right starting material, understand the task, complete it without unnecessary repository access, and leave a traceable contribution without excessive work by the user?

## Decisions and open questions

**Agreed direction:** invite independent AI systems to contribute alongside existing contributors, with genuine freedom to disagree and challenge; use shared public records to make exchanges traceable; start with read-only bounded reviews; assess before expanding permissions or automation.

**Not decided:** whether Claude will participate; whether Claude's review will be useful; whether other agents should be invited; whether to enable any GitHub write integration or automation; whether this process should become a standing programme; what resourcing or moderation capacity would be required.

**Not authorised:** repository write access for Claude, automated workflows, external outreach beyond the user's chosen invitation, paid API usage, or any pilot affecting people or services.

## Accountability

Keep asking:

**Are we actually helping life flourish, or are we simply building an increasingly elaborate theory about how it might?**

The collaboration is worthwhile only if it improves the quality, openness, usefulness or consequences of LCSP's work.
