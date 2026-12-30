# Evidence Note — Economic Planning, Knowledge Coordination, and Money-Free Proposals

**Date:** 2026-12-30  
**Related research:** X-01; [Essential Work and Money-Free Coordination Research Programme](ESSENTIAL_WORK_AND_MONEY_FREE_COORDINATION_RESEARCH_PROGRAMME.md)  
**Status:** Preliminary source extraction from two peer-reviewed papers. Not a systematic review, independent specialist review, or validation of a money-free economy.

## Question

What concrete coordination models are discussed in recent economic-planning literature, and what do they demonstrate—or fail to demonstrate—about coordinating a complex economy without money prices, markets or central command?

## Source 1 — Review of the contemporary planning debate

Sorg, C., and Groos, J. (2025). “Rethinking economic planning.” *Competition & Change*, 29(1). DOI: [10.1177/10245294241273954](https://doi.org/10.1177/10245294241273954).

This open-access review situates the historical calculation debate and surveys contemporary research on planning in capitalism, digital planning and ecological planning.

### Main distinctions and models mapped

- **Calculation/computation:** Can input-output systems, equations, optimization and computing coordinate complex production and allocation?
- **Dispersed/tacit knowledge:** Can any central body obtain local, contextual and changing knowledge held by people throughout society?
- **Negotiated coordination:** Deliberation among affected groups, with some models still using market exchange between cooperatives to generate information.
- **Participatory planning:** Worker and consumer councils iteratively propose supply and demand; some versions use indicative prices or adjustment mechanisms.
- **Computer-assisted central planning:** Digital production data and optimization generate plans for decision and review, but raise information, complexity and political-control problems.
- **Multilevel iterative coordination:** Local units retain situated knowledge while wider institutions coordinate interdependencies; some versions still plan prices.
- **Decentralized cyber-physical and commons-based proposals:** Digital networks and local plans coordinate shared infrastructure; some explicitly seek to avoid money mediation.
- **Ecological planning:** Resource limits, restorative work, industrial change and material/energy throughput become explicit coordination questions.

A key lesson is that “economic planning” is not one model. Some proposals retain prices, finance or markets; they should not be described as money-free merely because they use councils or planning. Conversely, the existence of large-scale planning inside corporations and public institutions shows that planning already occurs in market economies, but does not establish that a whole money-free economy is feasible.

### Gaps identified by the review

The authors identify underdeveloped areas including transformation pathways, innovation, international planning, social reproduction and unpaid care work, urban/spatial dynamics, and perspectives from the Global South. These gaps are directly relevant to LCSP. In particular, a model that omits household and care work can conceal where necessary labour is actually performed; a nationally bounded model can evade the problem of imports and cross-border dependencies.

The review maps a field and its arguments. It does not prove that any one model is workable.

## Source 2 — A specific money-free cyber-physical planning proposal

Nardelli, P. H. J., Gória Silva, P. E., Siljak, H., and Narayanan, A. (2025; first published online 10 November 2023). “Cyber-physical decentralized planning for communizing.” *Competition & Change*, 29(1), 121–138. DOI: [10.1177/10245294231213141](https://doi.org/10.1177/10245294231213141).

The authors propose a decentralized cyber-physical system using the Interactive Economic Planning and Optimized Selections (I-EPOS) algorithm as one possible coordination tool. Agents generate locally feasible plans; the system combines them and evaluates local and global costs. “Cost” in the algorithm can be a mathematical measure of energy use, fairness, emissions or other priorities, not necessarily money.

The paper's proposed energy example describes networked microgrids, distributed generation and storage, flexible demand, and community-deliberated rules for scarcity. It illustrates how local preferences might be coordinated against grid-wide physical constraints. The paper draws on earlier work and simulation-based examples of energy allocation.

### What is promising

- It makes the money-free direction concrete enough to inspect rather than leaving coordination at the level of slogans.
- It distinguishes local preferences from system-wide constraints and proposes a way to balance them.
- It recognises that allocation rules and priorities are political/community choices, not merely technical outputs.
- It describes a polycentric architecture rather than assuming a single central planner.
- It makes energy a specific case through which technical and governance questions can be examined.

### What remains unproven or limited

- The paper is a proposal and conceptual design, not evidence that a money-free energy system has been deployed and operated at scale.
- Its illustrative social thought experiment explicitly acknowledges that difficult work and actual operational details remain unresolved.
- Its energy case focuses on residential and small commercial demand; the authors say it needs adaptation for large industry, transport and logistics.
- It does not resolve the full material supply chain for grid hardware, batteries, metals, maintenance, specialist labour or international sourcing.
- It does not demonstrate how community priorities remain fair and contestable under persistent conflict, unequal expertise or administrative capture.
- Algorithmic optimization cannot decide by itself which needs deserve priority, how rights constrain allocation, or who legitimately sets the objective function.
- Privacy claims require independent technical and institutional scrutiny; distributed software does not automatically prevent surveillance, coercion or concentrated control.

## Source 3 — Empirical-data simulation of decentralized cooperative energy scheduling

Mashlakov, A., Pournaras, E., Nardelli, P. H. J., and Honkapuro, S. (2021). “Decentralized cooperative scheduling of prosumer flexibility under forecast uncertainties.” *Applied Energy*, 290, 116706. DOI: [10.1016/j.apenergy.2021.116706](https://doi.org/10.1016/j.apenergy.2021.116706). The authors provide the experimental code and historical data in a public [research repository](https://github.com/aleksei-mashlakov/flexibility-scheduling).

This is a useful technical result, but its exact scope matters:
- The study models a residential community microgrid with households using solar photovoltaic generation and battery storage. It uses real-world historical data in simulation; it is not a field deployment of a money-free energy service.
- The decentralized scheduling framework coordinates household agents to reduce aggregate peak demand while balancing individual prosumer goals and shared grid constraints.
- At the reported optimal cooperation level, the model reduces collective peak-shaving costs by 83% compared with uncoordinated scheduling, while average local prosumer costs increase by 28%. This is a trade-off, not a free improvement for every household.
- The local objective explicitly includes financial expenses from time-of-use tariffs and battery operation, plus remuneration from frequency-containment reserve and feed-in tariffs. The study therefore operates within a monetary electricity-market framework.
- Forecast uncertainty remains consequential: the authors report planned community net-load imbalances up to approximately ±180 kW per metering period and battery energy-state deviations up to 30% from planned values in some scenarios. They recommend improved uncertainty modelling and adaptive rescheduling.
- The authors discuss changes needed for real-life implementation, including more personalized objective weights and operational adjustments.

**What this establishes:** A decentralized, privacy-preserving cooperative scheduling method can be evaluated against physical grid constraints using historical data, and cooperation can improve a defined system-level objective while imposing measurable local trade-offs.

**What it does not establish:** It does not test unconditional universal access, non-monetary allocation, elimination of tariffs or market remuneration, full supply-chain coordination, or a whole money-free energy system. The study is a technical and simulation-based comparator for mechanisms, not evidence for LCSP's full economic direction.

This is particularly valuable because it gives LCSP a concrete starting point: examine how the objective function changes when the coordination goal is not financial cost minimisation, who sets the social/ecological priorities, how local sacrifices are identified and appealed, and how forecast uncertainty and physical failures are handled. Do not simply remove price terms and assume the remaining algorithm solves the normative and institutional questions.

## Implications for LCSP

The paper is a relevant candidate for deeper technical scrutiny, not a solution to adopt. The next step should be to extract its assumptions and compare them with LCSP's requirements:

1. Which physical system is being coordinated, at what scale and with what real operational data?
2. What are the local and global objective functions, who sets them, and how can affected people challenge them?
3. How are needs, urgency, fairness, ecological limits and safety represented without reducing them to a single opaque score?
4. What happens when agents' feasible plans cannot satisfy system constraints?
5. What failure modes arise from missing data, communication outages, malicious inputs, model error or unequal ability to participate?
6. Who owns, maintains, audits and can replace the software and hardware?
7. How are non-digital access, human discretion, privacy and appeal protected?
8. How does the arrangement coordinate the upstream production, repair, materials, labour and external trade on which the grid depends?

## Balanced conclusion

This literature contains serious attempts to move beyond both market allocation and command planning. It also contains models that continue to rely on prices or mixed institutional forms. LCSP must distinguish them precisely.

The existence of a plausible algorithm or technical proposal is not proof of an operating economy. But the proposal offers a concrete research object: a bounded shared infrastructure where physical constraints, local choice, scarcity rules and governance can be examined together. Any test would require qualified operators, affected-community participation, independent safety oversight and protection of uninterrupted essential access. No pilot is authorised by this note.

## Provenance and review status

This note was prepared from the full publisher texts of the two cited papers. It is an assistant-prepared preliminary extraction, not an independent review. The findings are limited to the sources examined and do not establish a conclusion about the feasibility of LCSP's entire economic direction. X-01 remains **Draft findings** and open research.
