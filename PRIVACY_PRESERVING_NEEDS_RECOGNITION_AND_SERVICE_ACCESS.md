# Privacy-Preserving Needs Recognition and Essential-Service Access

**Status:** Proposed design protocol for research, local adaptation, and testing.  
**Date:** 2026-12-28  
**Scope:** How communities and service systems can recognize unmet needs and make essentials accessible without intrusive surveillance, social scoring, or unnecessary disclosure.  
**Important limitation:** This document does not prescribe a single registration system or establish that every unmet need can be detected. It requires multiple access routes, explicit blind-spot analysis, and independent review.

## 1. The problem

A needs-led system can fail even when resources exist if people cannot safely or practically ask for them. Needs may remain invisible because a person is isolated, disabled, displaced, distrustful of institutions, digitally excluded, unable to travel, unfamiliar with a process, afraid of stigma or retaliation, or caring for someone else.

The opposite failure is also serious: attempts to identify every need can become intrusive monitoring that exposes private lives, creates eligibility gatekeepers, or turns access to essentials into a surveillance relationship.

The goal is neither to track everyone nor to wait passively for requests. It is to make help easy to reach, offer consent-based outreach, detect systemic gaps, and collect only what is necessary.

## 2. Non-negotiable principles

- Essentials are not conditional on registration, employment, contribution, political agreement, loyalty, or disclosure unrelated to the service.
- No universal social score, productivity score, behavioral ranking, or automated worth assessment.
- No continuous location tracking or broad personal dossier for ordinary access to essentials.
- People may seek help privately, anonymously where feasible, through a trusted intermediary, or without using digital systems.
- Individual information is separated from aggregate planning wherever possible.
- Refusing optional data collection must not result in loss of essential access.
- Sensitive information is not shared with unrelated authorities, employers, marketers, or other systems except where required by applicable law and subject to rights and safeguards.
- People can see, correct, challenge, and request deletion of information where legally and operationally appropriate.
- Outreach must be supportive, non-stigmatizing, and consent-respecting; it must not become harassment or coercion.
- Affected communities help design the routes and safeguards.

## 3. Multiple access routes

No single channel reaches everyone. Provide a combination appropriate to the community:

1. **Walk-in access:** a clearly identified, accessible place where people can ask for essentials without an appointment where feasible.
2. **Telephone access:** a human-supported route, with language interpretation and relay options where possible.
3. **Digital access:** an accessible, low-data option for people who choose it; no app-only requirement.
4. **Mobile and outreach access:** visits or mobile services for people unable to travel, arranged with consent and safeguards.
5. **Trusted intermediaries:** healthcare providers, educators, disability organizations, community groups, Indigenous service organizations, caregivers, or other trusted contacts, with the person's consent and clear limits.
6. **Anonymous barrier reporting:** a way to report that a service is inaccessible, unavailable, discriminatory, or confusing without identifying oneself.
7. **Emergency access:** a rapid path that does not require completion of routine forms or proof unrelated to immediate safety.

Each route must publish what it can provide, its hours, how to reach a human, how privacy is protected, and what alternatives exist if it fails.

## 4. Minimal information model

Collect information in layers rather than requiring a comprehensive profile.

### Layer A — Immediate request
Only what is necessary to understand and respond to the current request. Depending on the service, this may include the requested item/service, location needed for delivery, urgency, accessibility accommodation, and a safe way to respond.

### Layer B — Temporary coordination
Additional information only where necessary to coordinate a time-limited service, delivery, safety plan, or follow-up. Explain why it is needed and when it will be deleted or reviewed.

### Layer C — Optional planning input
People may voluntarily share preferences, recurring needs, or ideas to improve service design. This information must not become an eligibility condition.

### Layer D — Aggregate system planning
Use de-identified or aggregated information to understand demand, gaps, capacity, geographic coverage, and service quality. Apply safeguards against re-identification, especially in small communities or rare conditions.

Do not collect information merely because technology makes collection possible.

## 5. Individual privacy and information rights

A service should explain in plain language:
- what information is requested;
- why it is needed;
- which role or organization can see it;
- whether it is shared and with whom;
- how long it is retained;
- how to correct errors;
- how to ask questions or make a complaint;
- what happens if the person declines optional information.

Provide role-based access, secure storage, audit logs for sensitive records, retention limits, breach response, and independent privacy review. Do not expose individual requests in public community dashboards.

Where an urgent safety exception or legal duty requires disclosure, apply the law narrowly, record the basis, minimize what is shared, and provide review and notification where lawful and safe.

## 6. Proactive outreach without surveillance

Proactive outreach may be necessary when people face barriers to accessing essential services. It must be based on transparent, limited, and reviewable methods.

Acceptable candidate approaches for testing include:
- public information in multiple languages and formats;
- community-led outreach through trusted organizations;
- voluntary check-in programs;
- service-location visits requested by the person;
- notices to people who opted into reminders;
- aggregate identification of neighborhoods with service gaps;
- follow-up after a service disruption when the person has agreed to be contacted.

High-risk approaches requiring strong justification and independent review include:
- inferring personal needs from unrelated data;
- combining healthcare, education, housing, location, or communications records;
- automated prediction of an individual's vulnerability;
- contacting people based on opaque risk scores;
- sharing identifiable lists across organizations.

Do not use covert monitoring, broad data linkage, or automated inference as the default way to discover unmet needs. If a proposed method cannot explain its purpose, necessity, accuracy limits, and appeal route, do not deploy it.

## 7. Reaching people who are least visible

Test for barriers affecting:
- people without stable housing or fixed addresses;
- rural and remote residents;
- people with disabilities or chronic access barriers;
- people who speak languages not well supported by the service;
- people without reliable internet, devices, transport, or phone service;
- people who distrust institutions because of prior harm;
- children, older people, and people dependent on caregivers;
- people experiencing displacement, domestic abuse, or unsafe living arrangements;
- people whose needs are stigmatized or not recognized by standard forms.

Do not presume that family members, partners, employers, police, or other authorities are safe intermediaries. Ask the person whom they trust and how contact can safely occur.

Outreach must not reveal someone's circumstances to neighbors, family, landlords, employers, or other parties without consent except where a clearly applicable legal duty requires otherwise.

## 8. Detecting system-level gaps

A community should assess not only who requests help but also where the access system may be failing.

Possible methods:
- anonymous reports of barriers and unmet need;
- service-user interviews and voluntary feedback;
- accessibility walkthroughs;
- review of wait times, rejected requests, abandoned processes, and service outages;
- comparison of service coverage with population and geography using appropriately aggregated data;
- independent community listening sessions;
- review of complaint themes and remedies;
- outreach to organizations serving people who are underrepresented in formal channels.

Do not interpret low request volume as proof of low need. It may indicate inaccessible channels, distrust, stigma, or lack of awareness.

## 9. Preventing gatekeeping and discrimination

- Do not require proof of moral worth, contribution, employment, citizenship status, political alignment, or social reputation for access to essentials, subject to applicable law and specific service safety requirements.
- Do not make a single official the sole route to a service.
- Provide clear criteria and accessible explanations for any service-specific information that is genuinely required.
- Separate request intake from consequential allocation and appeal where practicable.
- Audit aggregate outcomes for unequal access and denial patterns.
- Provide independent review and meaningful remedies.
- Protect people who report exclusion, discrimination, or misuse of information.
- Do not allow AI systems to decide unreviewably whether a person deserves support.

## 10. Data governance and technology

Any digital system supporting needs recognition must:
- use open, documented interfaces where feasible;
- support export and correction of records;
- provide non-digital alternatives;
- minimize data collection and retention;
- separate identity from planning data where possible;
- log and review access to sensitive records;
- undergo security, accessibility, privacy, and bias assessment;
- be independently auditable;
- have a tested exit and migration plan;
- remain optional for users where a non-digital equivalent is feasible.

AI may help translate, summarize aggregate trends, identify possible service bottlenecks, or assist with accessibility. It must not become an unchallengeable eligibility authority, infer personal worth, or quietly expand data collection. Human responsibility and review must remain clear.

## 11. Testing protocol

A pilot of a needs-access process should:
1. Define the specific service gap and affected population.
2. Map existing access channels and known blind spots.
3. Co-design the process with affected users and trusted community organizations.
4. Complete a privacy and security assessment before collecting new information.
5. Offer multiple routes, including non-digital and low-disclosure options.
6. Define what data are necessary, who can access them, and when they are deleted.
7. Establish a confidential complaint and correction route.
8. Test with people who face accessibility, language, transport, and trust barriers.
9. Measure unmet needs and access failures, not only number of registrations or successful transactions.
10. Stop or revise if surveillance, exclusion, retaliation, or unsafe disclosure occurs.
11. Publish methods, limitations, aggregate findings, and corrective actions.

No pilot should be a condition of receiving existing essential services.

## 12. Evaluation measures

Report separately:
- proportion of known service requests successfully reached and fulfilled;
- time to response and time to remedy;
- requests abandoned or blocked by the process;
- accessibility and language coverage;
- unmet needs identified through independent or anonymous channels;
- people who could not safely use available routes;
- privacy incidents and unnecessary data collected;
- complaints, corrections, and appeal outcomes;
- unequal access patterns and changes after remedy;
- service-user trust and reported dignity, collected voluntarily.

These indicators do not reveal every unmet need. State the limitations and do not use them to rank individuals or communities.

## 13. Worked example: a person needing food delivery but unable to use the online portal

A resident cannot travel easily and does not use the community's digital system.

1. They can call or visit an accessible contact point, or ask a trusted organization to help with consent.
2. The service asks only for the information needed to arrange food and safe delivery.
3. Dietary, medical, or cultural details are requested only to the extent needed to provide safe and suitable food, and are handled privately.
4. The resident is not required to register for unrelated services, disclose employment, or join a community activity.
5. The delivery route is agreed in a way that protects privacy and safety.
6. The service checks whether the need was met and whether the process created a barrier.
7. Aggregate service planners may record that a geographic delivery gap exists, without publishing the resident's identity or circumstances.
8. The resident can correct information, change the contact method, complain, or stop optional follow-up without losing access.

## 14. Open questions

1. Which outreach methods most effectively identify unmet needs while respecting consent and privacy?
2. How can anonymous access work for services that require safe delivery or clinical continuity?
3. What data are strictly necessary for each essential service?
4. How can small communities avoid re-identifying people from aggregate statistics?
5. How should systems respond when a person cannot safely communicate directly?
6. What independent review is appropriate for automated or data-driven outreach?
7. How can trusted intermediaries be held accountable without undermining community trust?
8. How can service access be protected during digital outages and institutional transitions?
9. How can undercounted needs be estimated without turning estimates into intrusive individual surveillance?

## 15. Status and relationship to the framework

This is a proposed protocol for review and testing, not a final privacy policy or legal compliance certification. Service-specific data rules require privacy, security, accessibility, and legal review with affected people.

It connects the community needs cycle, needs-led economy, universal essentials, service continuity, privacy and technology safeguards, and the anti-corruption commitment.

**Foundational test:** People must be able to receive essential support without having to surrender their privacy, prove their worth, or become visible to an intrusive system. A humane system makes help reachable while collecting as little as it can.
