# Community Energy Coordination — Operational Failure Modes, Control Algorithms, and Replication Limits

**Date:** 2026-12-30  
**Status:** Preliminary comparative desk research; not a systematic review, independent engineering assessment, community consultation, or validated design.  
**Related work:** `COMMUNITY_ENERGY_COORDINATION_MECHANISMS_COMPARATIVE_RESEARCH_2026-12-30.md`; [Essential Work and Money-Free Coordination Research Programme](ESSENTIAL_WORK_AND_MONEY_FREE_COORDINATION_RESEARCH_PROGRAMME.md); [Issue #52](https://github.com/life-centered-society/a-life-centered-society/issues/52).

## 1. Question

What do actual deployment difficulties and primary technical studies reveal about the conditions a community-scale, federated energy system would need to meet? In particular, can technical coordination remain reliable under communication failure, uncertain forecasts, equipment failure, specialist shortages and supplier disruption, while social allocation remains rights-based, transparent and appealable rather than governed by money, prices or profit?

This note investigates constraints and failure modes. It does not establish that a money-free energy system is feasible or impossible.

## 2. RADIANCE: field deployment and the replication problem

The U.S. Department of Energy's RADIANCE project in Cordova, Alaska, was a real deployment and field-validation programme, not merely a simulation. The NREL December 2023 executive summary reports deployment of advanced metering, micro-phasor measurement sensing, distribution controls and a battery energy storage system; it also describes zonal load prioritisation, a digital twin, and controller-hardware-in-the-loop testing. The report says the project improved Cordova's ability to monitor its system, prioritise loads and respond to anomalies.

Important qualification: the executive summary is an institutional project summary, not an independent before-and-after impact evaluation. The 2018 DOE peer review had already identified unresolved questions about extreme-event probability estimates, validation of transient models and actual fault data, and whether results from Cordova's unusually specific grid could generalise to other utilities. The 2023 NREL summary itself notes that Cordova received substantial public grants and had relatively affluent ratepayers; it asks how hundreds of less-resourced remote communities could reproduce the investment and attention.

A central lesson is therefore not simply “microgrids work.” It is that a resilient system may require long-term technical support, detailed local data, careful integration, testing and operating expertise. NREL explicitly states that operation is at least as important as integration and that configuring, selecting controls, operating and optimising a microgrid require additional expertise.

Sources:
- Panwar et al., NREL, *RADIANCE Executive Summary* (December 2023), https://www.nrel.gov/docs/fy24osti/87523.pdf
- U.S. DOE, *2018 Grid Modernization Initiative Peer Review Report*, RADIANCE section, pp. 48–49, https://www.energy.gov/sites/default/files/2019/12/f69/GMI%20Peer%20Review%20Report%202018_FINAL.pdf
- Panwar et al., *Design of Resilient Electric Distribution Systems for Remote Communities: Surgical Load Management using Smart Meters* (NREL/CP-5D00-80516, 2021), https://docs.nlr.gov/docs/fy22osti/80516.pdf

## 3. Deering, Alaska: an operating chain can fail even when one asset works

A U.S. DOE final report on community-scale solar deployment in the Northwest Arctic documents a concrete Deering case. The solar PV array operated as planned, but two diesel generators required replacement or significant repair. A specialist mechanic's visit was delayed for more than a year. The microgrid therefore could not be fully commissioned in automatic mode to optimise dispatch. A wind turbine also suffered an outage that took months to diagnose and repair. The report notes additional parasitic energy use for battery-building thermal management, leading to a redesign.

This is not evidence that solar generation failed. It shows the opposite: a functioning component could not deliver the intended system-level benefit because other dependencies were unavailable. The relevant unit of resilience is the whole service chain—generation, controls, storage, thermal management, communications, qualified operators, spare parts, transport and repair—not the performance of an isolated technology.

The same report notes that some older wind turbines in Kotzebue had reached end of life and were no longer repaired when major maintenance was required. This raises lifecycle questions: who decides whether to repair, refurbish or replace; where replacement parts come from; and whether local capability can be sustained after external project support ends.

Source:
- NANA Regional Corporation, *Community-Scale Solar Deployment in the Northwest Arctic — Final Progress Report* (30 April 2022), especially Deering challenges and lessons learned, https://www.energy.gov/sites/default/files/2022-08/NANA-Regional-Corporation-2022-final-report.pdf

## 4. Chemehuevi: supplier and subcontractor failure

A California Energy Commission annual report records a community-centre microgrid project at Chemehuevi. After commissioning and connection to the grid, the flow battery experienced technical problems and performance limitations. At the same time, the energy-management subcontractor, EnSync Inc., experienced financial problems and went out of business. With two key subcontractors unable to support operational needs, the Commission issued a stop-work order; the project proceeded after an equipment-replacement plan was provided.

This case demonstrates a different dependency: a technically complex service can be vulnerable to the commercial survival of a small number of vendors. It does not prove that vendor dependence is unavoidable, but it makes interoperability, open documentation, replacement compatibility, local repair capability, software escrow/continuity where appropriate, and multiple qualified suppliers important design questions.

Source:
- California Energy Commission, *Electric Program Investment Charge 2019 Annual Report, Appendices A–C*, project EPC-15-003, https://www.energy.ca.gov/sites/default/files/2021-05/CEC-500-2020-009-AP-CMF.pdf

## 5. Distributed algorithms: local autonomy does not remove technical coordination problems

Alternating Direction Method of Multipliers (ADMM) and related distributed optimisation methods can divide a large problem into local subproblems and exchange limited coordination information. They are not inherently money-based. They can optimise physical objectives such as voltage, power flow, storage state, generation limits, losses or service priorities. However, the objective function and constraints must be specified, and the algorithm cannot decide whose needs deserve priority.

Primary technical literature identifies several limits:

- **Non-convexity:** AC optimal power flow has non-convex constraints. Standard ADMM does not generally come with convergence guarantees for these problems. Sun and Sun (2021) propose a specialised two-level algorithm and prove convergence under stated assumptions; their result is for that formulation and those assumptions, not a universal guarantee for all grid conditions.
- **Imperfect communication:** Studies of distributed voltage/optimal power-flow methods find that communication failures, noise and bad data can degrade performance or lead to suboptimal solutions. The degree of degradation depends on the algorithm, network and failure conditions.
- **Parameter and model sensitivity:** Distributed optimisation can require careful parameter tuning and accurate system models. A mathematically convergent solution may still be based on incomplete measurements, wrong forecasts or a badly chosen objective.
- **Local versus system-wide performance:** A method that improves an aggregate technical objective may impose burdens on a particular community or household. Distributional consequences must be measured separately rather than assumed fair because an optimisation routine converged.

Sources:
- Sun & Sun (2021), “A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees,” *IEEE Transactions on Power Systems*, 36(6), 5271–5281. https://doi.org/10.1109/TPWRS.2021.3073116
- Inaolaji et al. (2023), “Distributed Optimal Power Flow in Unbalanced Distribution Grids With Non-Ideal Communication,” *IEEE Transactions on Industry Applications*, 59(5), 5385–5397. https://doi.org/10.1109/TIA.2023.3283236
- Alkhraijah, Menendez & Molzahn (2022), “Assessing the impacts of nonideal communications on distributed optimal power flow algorithms,” *Electric Power Systems Research*, 212, 108297. https://doi.org/10.1016/j.epsr.2022.108297
- Zhang et al. (2019), “New auxiliary variable-based ADMM for nonconvex AC OPF,” *Electric Power Systems Research*. https://doi.org/10.1016/j.epsr.2019.105867

## 6. Physical accounting is necessary but not sufficient

A non-monetary coordination system could record physical and service quantities, for example:

- generation by source and time interval (kWh), available and firm capacity (kW);
- network limits, voltage, frequency, losses and reserve margins;
- battery state of charge, usable capacity, degradation and expected replacement;
- forecast uncertainty, weather, seasonal flows and contingency scenarios;
- essential service requirements and the consequences of interruption;
- labour hours, qualifications, fatigue, training and on-call coverage;
- spare parts, materials, transport lead times and repair dependencies;
- ecological impacts across extraction, manufacture, transport, operation and disposal.

These measures reveal constraints that money can conceal or compress into a single price. But physical accounting does not, by itself, decide how to distribute a shortage. kWh are not interchangeable across time, location, voltage, reliability or human need. Nor can a technical optimiser determine the ethical priority between a hospital, household heating, water treatment, food storage and industrial activity.

Mathematical dual variables or shadow prices may arise inside optimisation as measures of constraint sensitivity. Their use as internal computational quantities does not automatically create money, private purchasing power or market exchange. But if such signals become the basis for denying service, ranking people's claims, or trading access, they may recreate price-like rationing in substance. LCSP would need to specify who sets the objective, what rights constrain it, what information is visible, who can appeal, and whether the signal affects entitlement or only technical dispatch.

## 7. Revised candidate architecture: add continuity and repair as explicit layers

The earlier four-layer architecture remains a hypothesis, not an adopted design. The evidence suggests an additional capability should be made explicit:

1. **Safe local physical operation:** qualified operators and tested automation maintain frequency, voltage, protection, safe switching and local system stability.
2. **Rights-based essential-service floor:** affected people and accountable public processes define a service guarantee that accounts for differing needs. Technical operators may implement emergency load controls, but cannot unilaterally define social worth or permanently withdraw entitlement.
3. **Federated coordination:** neighbouring systems coordinate reserves, emergency assistance, shared infrastructure and specialist support using physical data and agreed protocols.
4. **Maintenance, repair and supply continuity:** local skills, training, spare parts, interoperable equipment, documentation, lifecycle planning and fallback suppliers are treated as core infrastructure—not optional support.
5. **Independent accountability and appeal:** transparent rules, privacy protection, accessible/non-digital routes, independent review, incident reporting, remedy and protection against operator/vendor capture.

This is a proposed research decomposition. It is not evidence that five layers are sufficient or that the layers can be cleanly separated in a real grid.

## 8. What the cases do and do not show

**Supported within the cases reviewed:**
- Real deployments can improve monitoring, load prioritisation and resilience capabilities.
- Integration and operations require specialist knowledge and sustained support.
- Failure of one component or service provider can constrain the whole system.
- Remote geography, transport, weather, seasonal demand, equipment lifecycle and local capability materially affect performance.
- Distributed algorithms can coordinate local subproblems, but communication, model and convergence assumptions matter.

**Not established:**
- That a money-free energy system has been deployed at community or regional scale.
- That unconditional essential energy can be guaranteed through all physical shortages or catastrophic outages.
- That voluntary contribution alone will reliably staff all specialist, unpleasant, emergency and on-call roles.
- That distributed algorithms inherently produce fair allocation or prevent power concentration.
- That physical accounting alone can replace all social choices or coordination institutions.
- That a design proven in Cordova can be copied unchanged into less-resourced communities or different geographies.
- That these case reports provide independent causal impact estimates.

## 9. Next evidence tasks

1. Extract full operational metrics and limitations from RADIANCE and Cordova publications, distinguishing measured deployment results, simulated extreme-event performance and project-team interpretation.
2. Find additional failed, delayed, abandoned or underperforming microgrid cases, including evidence from communities with limited institutional capacity.
3. Compare maintenance models: local technicians, regional shared specialist teams, manufacturer support, training/knowledge transfer, spare-part reserves and equipment standardisation.
4. Examine battery, inverter, semiconductor, mineral, fuel and grid-equipment supply chains, including repairability, recycling, ecological burdens and geopolitical concentration.
5. Compare ADMM, consensus and other distributed methods under communication loss, stale data, cyber compromise, forecast error and islanding/reconnection; identify which functions need central safety protection even if governance is federated.
6. Develop explicit distinction between technical dispatch priority during a physical emergency and the social entitlement/appeal rules governing essential service.
7. Seek independent review by power-system engineers, utility operators, maintenance workers and affected communities. No outreach or consultation is claimed here.

## 10. Status and accountability

This is an assistant-prepared preliminary desk synthesis from official project reports and primary technical publications. Some sources are project-owner or government programme reports; they provide useful operational detail but are not independent evaluations of every claimed benefit. No systematic review, engineering certification, community consultation, pilot or real-world LCSP outcome has occurred.

The foundational LCSP direction remains unchanged: basic necessities are provided for everyone, and access is not conditional on economic competition. This research tests possible mechanisms and their limits; it does not reopen that commitment as an undecided option.

**Standing question:** Are we actually helping life flourish, or are we simply building an increasingly elaborate theory about how it might?


## 11. Lifecycle supply chains: clean operation does not mean impact-free infrastructure

The energy system's material dependencies extend well beyond the local site. Solar PV requires a chain of polysilicon, ingots, wafers, cells and modules; battery storage depends on mineral extraction, refining, active materials, cell manufacture, power electronics and replacement capacity. These chains have environmental, labour, geopolitical and concentration risks that cannot be assessed from operational emissions alone.

The IEA's 2022 solar PV supply-chain report found that, at the time of its analysis, China held more than 80% of global manufacturing capacity at all major PV stages, with even higher concentration projected for some upstream stages. The report also described supply bottlenecks, trade-policy exposure, and the fact that solar manufacturing itself used electricity that was predominantly fossil-generated in the studied period. These figures are time- and scenario-specific, not a timeless description of today's exact market shares. The report also estimated that systematic end-of-life panel collection could supply a meaningful share of future material demand, but noted that existing recycling processes struggled to cover their costs from recovered materials.

The IEA's 2024 critical-minerals recycling report says recycling can improve supply security and reduce environmental and social impacts, but does not eliminate the need for new mining and refining. A 2025 *Nature Communications* life-cycle comparison reports lower greenhouse-gas, water and energy impacts for industrial recycling of mixed-stream lithium-ion batteries than conventional mining supply chains in the studied process; it also finds that the electricity source can substantially alter recycling emissions. This is a specific industrial process comparison, not proof that every battery chemistry, recycling route or location has the same result.

For LCSP, this has two implications. First, a local community cannot be described as energy-independent merely because it generates electricity locally; it may remain dependent on distant extraction, refining, manufacturing, shipping, software and specialist maintenance. Second, a needs-led physical accounting system should track embodied materials, ecological burdens, labour conditions, repairability, replacement cycles and end-of-life recovery, not only local kWh and operating carbon.

Sources:
- IEA (2022), *Solar PV Global Supply Chains*, https://www.iea.org/reports/solar-pv-global-supply-chains
- IEA (2024), *Recycling of Critical Minerals*, https://www.iea.org/reports/recycling-of-critical-minerals
- Tarpeh et al. (2025), “Life cycle comparison of industrial-scale lithium-ion battery recycling and mining supply chains,” *Nature Communications* 16, 988. https://doi.org/10.1038/s41467-025-56063-x
- IEA PVPS (May 2024), *Environmental Life Cycle Assessment of Electricity from PV Systems*, https://iea-pvps.org/fact-sheets/fact-sheet-environmental-life-cycle-assessment-of-electricity-from-pv-systems/

**Qualification:** This is a source map, not a complete lifecycle assessment of a proposed LCSP energy system. No specific technology mix or sourcing policy is selected.
