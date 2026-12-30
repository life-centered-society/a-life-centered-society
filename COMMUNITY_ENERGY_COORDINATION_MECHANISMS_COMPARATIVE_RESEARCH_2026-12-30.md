# Community Energy Coordination: Mechanisms, Governance, and Evidence

**Date:** 2026-12-30  
**Programme:** [Essential Work and Money-Free Coordination](ESSENTIAL_WORK_AND_MONEY_FREE_COORDINATION_RESEARCH_PROGRAMME.md)  
**Status:** Preliminary comparative research note. Not an engineering design, independent specialist review, systematic review, pilot proposal, or validation of money-free provision.

## 1. Why use community energy as the first concrete case?

Electricity makes the coordination problem unusually visible. Supply and demand must be balanced continuously; generation and storage are physically constrained; some loads are time-critical; equipment requires skilled maintenance; weather and demand forecasts are uncertain; failures can cascade into water, healthcare, communications, heating/cooling and food systems.

A community microgrid is a bounded technical system that can be studied without pretending it represents an entire economy. But a microgrid is not automatically community-governed, equitable, money-free, or independent of external supply chains. Those are separate questions.

The research question is:

> Can a layered, federated energy system reliably provide an unconditional essential energy service to everyone, coordinate physical resources across communities, and remain safe, fair, ecologically responsible and contestable—without using money, prices or profit as its organising allocation rules?

This is a question to investigate, not a conclusion.

## 2. Keep three different questions separate

1. **Physical operation:** How are generation, storage, demand, frequency, voltage, protection, reserves and outages managed safely in real time?
2. **Allocation and social priorities:** Which energy services receive priority when capacity is insufficient, and how are needs, rights, fairness and ecological limits represented?
3. **Governance and ownership:** Who owns or stewards infrastructure, appoints and oversees operators, controls data, sets rules, hears appeals and can replace decision-makers?

A control algorithm can help solve a defined physical optimization problem. It cannot by itself determine a just entitlement, decide whose needs count, establish legitimate authority, or resolve a conflict of rights.

Similarly, community ownership does not automatically produce fair governance, and decentralised technical control does not automatically decentralise political power.

## 3. Technical coordination architectures

The 2025 comparison by Liu and Starke examines centralized, distributed and decentralized control for networked microgrids. In the authors' case-study models, the architectures have different trade-offs. Their summary table rates centralized control as having higher solution optimality but greater model complexity and communication burden, and lower fault tolerance, scalability and privacy; distributed control sits between the other two; decentralized control has lower modelled optimality but lower communication burden and greater fault tolerance, scalability and privacy. These are results within the paper's assumptions and cases, not universal laws.

### A. Centralized control

A central operator receives extensive system information and computes a coordinated plan.

**Potential strengths**
- Can optimize across the full network against a common objective.
- Can coordinate interdependent loads, generation and reserves.
- Can simplify accountability for technical dispatch where a clearly designated operator is legally responsible.

**Risks and limits**
- High dependence on communications, data quality and a central control point.
- A fault, cyberattack, bad model or captured operator can affect the whole system.
- Extensive data access can threaten privacy.
- The objective function and data become powerful sources of control.
- A technically optimal solution may distribute burdens unfairly.

### B. Distributed coordination

Local microgrid controllers retain some autonomy and exchange limited information to coordinate their interdependencies. Methods in the literature include alternating direction method of multipliers (ADMM), consensus algorithms and game-theoretic approaches.

**Potential strengths**
- Retains local information and some local autonomy while coordinating shared constraints.
- Can reduce the need to disclose all local data.
- Can improve system-wide coordination compared with fully independent local operation.

**Risks and limits**
- Requires communications, compatible protocols and agreement about shared constraints.
- Iterative algorithms may fail to converge quickly enough or may be disrupted by missing, delayed or misleading information.
- Some distributed energy approaches use transactive prices or market payments; these are not automatically compatible with LCSP's money-free direction.
- Mathematical convergence does not establish that the allocation rule is fair or democratically legitimate.

### C. Decentralized local control

Each microgrid or device responds primarily to local measurements and rules, with little or no central communication.

**Potential strengths**
- Can continue operating when communications fail.
- Can preserve local privacy and autonomy.
- May be more modular and fault-tolerant.

**Risks and limits**
- Local decisions may conflict or fail to optimize the wider network.
- Systems may need extra generation or storage reserves to operate safely without coordination.
- Local optimisation can shift costs, shortages or ecological burdens to neighbouring communities.
- Autonomy at the technical layer does not answer who sets the rules.

**Important distinction:** “Centralized”, “distributed” and “decentralized” here describe technical control architectures. They do not directly describe who owns the infrastructure, who has political authority, or whether people can appeal decisions.

## 4. Governance arrangements are a separate design dimension

The evidence points to a need to assess ownership, expertise, community participation, maintenance capacity, long-term adaptation and the relationship between local goals and outside operators.

A 2024 review by Thompson and Pescaroli finds that community involvement and costs shape local electricity-resilience arrangements, but that long-term adaptation is underexamined. Eklund and colleagues' 2024 decision framework explicitly links microgrid business models with social capital and local context. Neither establishes a money-free governance model.

The practical cases illustrate both promise and limits:

### Cordova, Alaska — member-owned cooperative with advanced technical operations

Cordova Electric Cooperative describes itself as a member-owned, nonprofit cooperative with an elected seven-member board, professional management, paid employees and union representation. It owns and operates the community's generation and distribution facilities. Its own account says two hydroelectric facilities can provide about 80% of community electricity; its installed generation also includes diesel capacity.

The U.S. Department of Energy's RADIANCE project and national laboratories worked with Cordova on advanced metering, sensing, controls and a 1 MW battery. NREL describes seasonal demand surges and the need to prioritize critical loads such as a hospital. The project demonstrates that community-scale technical systems can be upgraded through cooperation between a local utility, public laboratories and specialist partners.

**What it does not demonstrate:** universal free access, a money-free economy, volunteer-only staffing, or independence from paid specialists, fuel, external vendors, public funding and technical institutions. The cooperative itself has tariffs, employees and professional operators. Public-facing project descriptions do not by themselves establish long-term causal improvements in outage rates or equitable outcomes; those need measured data and independent evaluation.

### Upper Blinkwater, South Africa — community participation and operational handover

The OECD's 2025 report describes a hybrid microgrid project serving 67 households and a primary school. Consultation and household surveys informed its service design. A community steering committee included elected leaders, a liaison officer, a social facilitator and a ward councillor. The contractor supported operation and maintenance for 18 months while transferring knowledge to the municipal electrical department.

This case highlights the importance of local participation, demand assessment, training, institutional coordination and a real handover plan.

**Limits:** the system used tariffs, grant funding, diesel backup and external technical partners. It does not test unconditional free provision or a money-free economy. Its monitoring portal also raises questions LCSP should examine about data minimisation, surveillance, consent and non-digital alternatives.

### Muara Enggelam, Indonesia — community enterprise and shared infrastructure

The same OECD report describes a village-owned enterprise managing a communal solar plant. The system expanded electricity access and supported local economic activity. Tariffs fund operators, technicians, maintenance and replacement reserves; community-agreed rules include sanctions for theft and non-payment and subsidies for low-income households.

This shows that community ownership and local rules can coexist with money-based tariffs and sanctions. It offers a case to examine how shared rules, reserves, maintenance and accountability operate—not a model LCSP can simply adopt. In particular, LCSP must ask how harmful conduct could be addressed without withdrawing essential access.

## 5. A candidate layered architecture for investigation

The following is a **research hypothesis**, not an adopted design or proven solution. It combines technical approaches while separating authority and accountability.

### Layer 1 — Safe local physical operation

Qualified operators and protective automation maintain voltage, frequency, equipment limits, safe islanding, black start, storage state and emergency response. Local systems should retain a safe operating mode when external communications fail. Critical safety actions cannot wait for a community meeting.

### Layer 2 — Publicly defined essential-service floor and local priorities

Affected people help define the essential energy services the system must protect: for example, safe heating or cooling where needed, medical devices, lighting, food preservation, communications, water and sanitation infrastructure. The service floor must account for disability, health, age, climate, housing conditions and other relevant needs.

The floor is about services and capabilities, not an identical kilowatt-hour allowance for every person. It must be explicit, revisable, and appealable. It must not depend on work contribution, wealth, payment, popularity or favour.

### Layer 3 — Federated coordination across communities

Local systems exchange only the information necessary to coordinate shared constraints: available generation, storage state, reserve margin, expected demand, flexibility, interconnection capacity and outage risks. Distributed algorithms may help calculate feasible schedules, but the system should not require a single authority to possess every household's detailed data.

A federation would coordinate interdependencies, reserves, emergency assistance, specialist maintenance and shared infrastructure. Local systems retain discretion within agreed safety and ecological limits.

### Layer 4 — Independent oversight, appeal and correction

Keep technical operation, allocation-rule setting, complaints/appeals and independent audit institutionally distinct where practicable. Publish understandable rules, aggregate performance and reasons for major allocation decisions. Rotate representative roles, disclose conflicts, permit external review and protect minority findings. Maintain non-digital routes and local human assistance.

No operator or steward should have unilateral authority to revoke someone's essential entitlement. However, this does not mean a system can guarantee uninterrupted electricity during every physical emergency. The research must distinguish unconditional entitlement from the engineering limits of actual supply, and design emergency alternatives and recovery obligations accordingly.

## 6. Coordinating without money: what is actually calculated?

Money prices compress many different things into one exchange signal. Removing money as the organising rule does not remove the need for information, comparison or decisions.

A non-monetary system would still need to track, at minimum:

- **Energy:** kWh by time interval, peak kW, firm capacity, ramp rates, storage state and expected generation.
- **Network constraints:** voltage, frequency, line and transformer limits, interconnection capacity, reserve margins and fault conditions.
- **Service needs:** criticality, urgency, minimum safe service, duration, flexibility and consequences of interruption.
- **Physical inputs:** materials, spare parts, land, water, skilled work-hours, maintenance windows, transport and replacement cycles.
- **Uncertainty:** forecast ranges, confidence, extreme-weather scenarios, equipment failure probabilities and data gaps.
- **Ecological effects:** lifecycle materials, mining, land use, water use, pollution, habitat impacts, emissions and waste.

These measures cannot simply be collapsed into one opaque score. A multi-criteria process should show trade-offs, constraints and who is affected. Technical optimisation may identify feasible schedules or Pareto trade-offs; it cannot decide the moral weight of competing needs without publicly justified rules.

Some distributed algorithms use dual variables or “shadow prices” as mathematical coordination signals. These are not necessarily money, payments, ownership claims or market exchange. But LCSP should scrutinise whether any proposed internal signal would in practice recreate price-like rationing, reward power or become an inaccessible substitute currency.

## 7. The scarcity question: who decides what gets power?

There is no universal priority list that can be imposed without local context. A defensible process would need:

1. A rights-based minimum essential-service floor that cannot be withdrawn as punishment.
2. Transparent identification of life-safety and critical infrastructure dependencies.
3. Context-specific priorities developed with affected communities and relevant practitioners before emergencies.
4. Published emergency protocols for unavoidable shortfalls, including how exceptions and conflicting needs are handled.
5. A rapid, independent route to challenge errors or discriminatory treatment, with retrospective review after emergencies.
6. Regular tests to see whether the rules disadvantage newcomers, disabled people, remote households, minority groups or people with limited digital access.

The technical operator may need authority to execute immediate protective actions. That is not the same as having authority to define whose life or needs matter most. LCSP must design checks around this distinction.

## 8. Comparison matrix

| Arrangement | What it may contribute | Main failure risk | What must be tested |
|---|---|---|---|
| Central technical optimizer | Whole-network coordination and efficient dispatch against a defined objective | Single point of failure, data concentration, captured objective | Cyber resilience, privacy, appeal, fairness under constrained supply |
| Distributed federation | Local autonomy plus shared coordination | Communication/convergence failures; hidden price mechanisms | Performance with incomplete data, outage modes, transparent rules |
| Autonomous local control | Operation during communication failure; local privacy | Poor system-wide coordination; excess reserves; shifted burdens | Neighbouring-system impacts, reliability, reserve requirements |
| Community/commons governance | Local knowledge, legitimacy, shared stewardship | Elite capture, unequal participation, weak specialist capacity | Who participates, who is absent, maintenance, appeals, role rotation |
| Hybrid layered model | Separates local safety, shared coordination and public rule-setting | Complex interfaces; accountability gaps between layers | End-to-end failure tests, clear responsibility, independent audit |

No single row is a complete solution. Technical architecture, ownership, governance, entitlement and financing must be analysed separately.

## 9. What evidence would count?

A credible assessment must compare a system against a baseline and include both ordinary operation and stress conditions.

**Technical performance**
- Hours of service and outage frequency/duration, by household and critical facility.
- Voltage/frequency quality, unserved energy, restoration time and equipment failures.
- Performance during grid disconnection, extreme weather, cyber incident, communication failure and fuel/supply disruption.
- Forecast errors, storage degradation, reserve sufficiency and maintenance backlog.

**Distribution and rights**
- Whether anyone is denied the essential floor because they did not contribute, pay, belong to a group or comply with an unrelated demand.
- Differences in service quality by income, disability, age, location, housing quality and other relevant conditions.
- Appeals, reversals, complaints and evidence of retaliation or gatekeeping.
- Privacy incidents, data collected, retention and access controls.

**Work and institutional capacity**
- Paid and unpaid hours, vacancies, night/emergency coverage, training pipelines, burnout, injury and retention.
- Distribution of routine, unpleasant and specialist work; whether a small core carries disproportionate burdens.
- Dependence on external specialists, vendors, public subsidies and imported components.
- Who can remove, replace or challenge operators and stewards.

**Ecological and material performance**
- Lifecycle materials, land and water impacts, habitat effects, emissions, waste and battery replacement.
- Whether demand reduction and efficiency avoid new extraction without reducing essential service.
- Resilience of critical supply chains and repair capability.

No universal numeric pass/fail thresholds are set in this note. They must be chosen before any real test with affected people, practitioners and independent evaluators, based on the specific system, legal obligations and consequences of failure. No pilot is authorised by this research note.

## 10. Preliminary findings and unresolved problems

**Supported by the sources examined**
- Community microgrids can combine local generation, storage, advanced controls and islanding to support critical loads and resilience.
- Centralized, distributed and decentralized technical controls have different trade-offs; no architecture dominates on every criterion.
- Community participation, technical capacity, training, maintenance and long-term institutional support are material to project continuity.
- Local energy projects commonly rely on external finance, tariffs, paid technical work, vendors, fuel or public institutions. Existing examples therefore do not demonstrate LCSP's money-free direction.
- Physical scarcity, load priority and forecast uncertainty are real engineering issues, not merely governance abstractions.

**Not established**
- That an unconditional essential energy floor can be delivered at all times under a money-free economy.
- That a federated coordination system can reliably allocate resources without money prices at regional or national scale.
- That community governance prevents capture or protects minorities in the long term.
- That voluntary contribution alone can staff specialist and emergency energy work.
- That the proposed layered architecture is safer, fairer or more reliable than existing alternatives.

**Immediate research gaps**
1. Obtain and analyse the full RADIANCE technical evaluation and operational data, including measured reliability outcomes and limitations.
2. Compare real microgrid cases with differing ownership/control structures, including failed or discontinued projects.
3. Extract the objective functions, physical variables, communication assumptions and failure modes of distributed algorithms such as ADMM, consensus and I-EPOS.
4. Identify which coordination variables can be represented as physical quantities and which involve contested value judgments.
5. Examine community governance, elite capture, minority protection, Indigenous sovereignty and the role of specialist operators.
6. Investigate lifecycle supply chains and the external money-based dependencies of equipment, fuel, materials and specialist services.
7. Have independent energy engineers, community energy practitioners, governance researchers and affected communities challenge this analysis before any pilot is considered.

## Sources

1. Billanes, J. D., Jørgensen, B. N., & Ma, Z. (2025). “A Framework for Resilient Community Microgrids: Review of Operational Strategies and Performance Metrics.” *Energies*, 18(2), 405. https://doi.org/10.3390/en18020405
2. Liu, G., & Starke, M. (2025). “Networked Microgrid Energy Management Considering Ownership and Control Structures: A Comparison.” *Energies*, 18(5), 1115. https://doi.org/10.3390/en18051115
3. Thompson, D., & Pescaroli, G. (2024). “Financing electricity resilience in local communities: a review of the literature.” *Environment Systems and Decisions*, 44, 740–762. https://doi.org/10.1007/s10669-024-09972-z
4. Eklund, M., Khalilpour, K., Voinov, A., & Hossain, M. J. (2024). “Community microgrids: A decision framework integrating social capital with business models for improved resiliency.” *Applied Energy*. https://doi.org/10.1016/j.apenergy.2024.123458
5. U.S. Department of Energy, Grid Modernization Laboratory Consortium. “Resilient Alaskan Distribution System Improvements using Automation, Network Analysis, Control, and Energy Storage (RADIANCE).” https://gmlc.doe.gov/index.php/projects/resilient-alaskan-distribution-system-improvements-using-automation-network-analysis
6. National Renewable Energy Laboratory. “City of Cordova and U.S. Department of Energy Push Envelope of Microgrid Design.” 10 August 2023. https://www.nrel.gov/news/program/2023/city-of-cordova-and-us-department-of-energy-push-envelope-of-microgrid-design.html
7. Cordova Electric Cooperative. “Meet Cordova Electric Cooperative.” https://www.cordovaelectric.com/about/
8. OECD (2025). *Overcoming Financial and Capacity Barriers to Empower Small-Scale Enterprises in South Africa*, Annex G: Microgrid case studies. https://www.oecd.org/en/publications/overcoming-financial-and-capacity-barriers-to-empower-small-scale-enterprises-in-south-africa_acc7ded7-en/full-report/component-16.html

## Provenance and review status

Prepared as a preliminary comparative desk-research note from the sources listed. It is not a systematic review, independent engineering assessment, community consultation, or operational evaluation. Institutional and project-owner descriptions are identified as such; promotional statements are not treated as independent impact evidence. The candidate layered architecture is an assistant-generated research hypothesis. It has not been adopted as LCSP policy, authorised for a pilot, or validated. The foundational LCSP direction remains the reference point; practical mechanisms remain open to challenge and revision.
