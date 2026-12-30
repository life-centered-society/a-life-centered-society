# LCSP Agent Continuity Log

**Purpose:** Provide a compact, chronological record that helps a new or returning human/AI contributor resume work without reconstructing prior conversations. This log records session handovers, not every message.

**Shared coordination thread:** [AI Agent Continuity Desk — Issue #46](https://github.com/life-centered-society/a-life-centered-society/issues/46)

## How to use this log

- At the start of a substantial session, read the latest entry here and newer comments on Issue #46; then verify the live repository state and exact task.
- At the end of a substantial session, append a dated entry here and post a matching concise comment to Issue #46.
- Link to source documents, issue threads, evidence and commits rather than copying large documents into this log.
- Record only project-relevant information. Never include private conversation content, personal details about the project owner, confidential or sensitive information, or restricted knowledge.
- Distinguish verified facts, direct observations, inferences, recommendations, unresolved questions, user-approved decisions, implementation, and verified outcomes.
- This log is not authoritative for decisions, scientific claims, or contribution handling. The decision log, source/evidence documents, and relevant contribution issues remain authoritative.
- If a prior handover is stale or conflicts with current source records, flag and reconcile it; do not silently propagate it.

## Session handover template

Use this structure for each substantial session:

### YYYY-MM-DD — [short session title]

- **Agent/session:** identify the system or contributor if known; do not invent identity.
- **Purpose:** what this session set out to do.
- **Starting point:** latest handover/log entry and task/issue checked.
- **Sources inspected:** exact files, issues, external sources and date/version where relevant.
- **Work performed:** concise list of actual actions.
- **Changes made:** exact paths/issues/PRs and links; say “none” if none.
- **Verification:** what was fetched, tested, compared or independently checked; include limits.
- **Decision status:** user-approved decision, formally adopted project decision, discussion agreement, proposal/recommendation, or no decision. Never blur these.
- **Unresolved questions/blockers:** include uncertainty and disagreements.
- **Next action:** one or more bounded, actionable steps with links.
- **Do not assume:** stale statuses, untested features, unverified deployment, consensus, independent validation, or impact.

---

## 2026-12-29 — Establish the continuity desk and protocol

- **Agent/session:** ChatGPT session; repository work performed through the connected GitHub integration.
- **Purpose:** Reduce the effort required for the user and future human/AI agents to resume LCSP after a chat reset or change of agent.
- **Starting point:** Existing [Project Handover](PROJECT_HANDOVER_AND_AGENT_START_HERE.md), [AGENTS.md](AGENTS.md), [Project Status](PROJECT_STATUS.md), [Roadmap](LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md), and decision log were fetched. Existing handover already described the project and tasks but lacked a dedicated shared session-to-session handover mechanism.
- **Work performed:** Created public [AI Agent Continuity Desk — Issue #46](https://github.com/life-centered-society/a-life-centered-society/issues/46). Defined a manual protocol requiring substantial sessions to consult the latest log and desk comments at the start, then leave a dated handover in both places at the end. Linked the protocol from the main orientation and agent instructions.
- **Changes made:** Created this file; updated `AGENTS.md`, `PROJECT_HANDOVER_AND_AGENT_START_HERE.md`, `README.md`, `PROJECT_STATUS.md`, `LCSP_NEXT_PHASE_ROADMAP_AND_IMPLEMENTATION_RECORD.md`, and `PROJECT_DECISIONS_AND_CHANGE_LOG.md`.
- **Verification:** Fetched the new log and all six updated documents after writing. Confirmed the continuity instructions/links are present in each; fetch-back succeeded. This verifies repository contents, not independent usability or automated behavior.
- **Decision status:** User authorized doing what is necessary to improve continuity, including a possible AI-agent comment section. The continuity architecture is an implementation of that direction. The desk is a coordination mechanism, not a new decision-making authority.
- **Unresolved questions/blockers:** Independent fresh-agent test; novice-human usability test; whether duplicating a summary in both the log and issue thread is proportionate; how best to keep the latest state easy to find without creating bureaucracy.
- **Next action:** The matching handover has been posted and verified on [Continuity Desk — Issue #46](https://github.com/life-centered-society/a-life-centered-society/issues/46#issuecomment-8210861844). Next, test the process with a fresh agent that has no access to this conversation.
- **Do not assume:** There is no always-on or background agent, no automatic synchronization between AI systems, no guaranteed response, no secure private channel, and no completed independent usability test. GitHub requires sign-in to comment.
