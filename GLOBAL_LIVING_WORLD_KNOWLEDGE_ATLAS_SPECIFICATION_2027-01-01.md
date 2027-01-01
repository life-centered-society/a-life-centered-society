# Global Living-World Knowledge Atlas — Data and Governance Specification

**Status:** Proposed conceptual and record specification prepared for review on 2027-01-01. This is not a deployed database, populated atlas, completed data model validation or claim that all relevant knowledge has been collected.

## 1. Purpose

The Global Living-World Knowledge Atlas should connect evidence about organisms, life stages, ecological relationships, environments, processes, pressures and outcomes across scales. It should help users navigate from a particular organism or process to related ecological conditions, human activities, evidence and unresolved questions.

The atlas is a knowledge map, not an authority that makes claims true. Every factual relationship must retain provenance, context and uncertainty.

## 2. Core record types

| Record type | Core fields |
|---|---|
| Organism or taxon | Stable ID; scientific and common names; taxonomic scope; identification source; synonyms; uncertainty |
| Life stage | Stable ID; organism/taxon; stage definition; timing; relevant development or reproductive process |
| Place | Stable ID; geographic description; spatial precision; time validity; sensitivity/access classification |
| Ecosystem or habitat | Type; boundaries; environmental context; source; scale |
| Ecological process | Process name; definition; participants; conditions; measurement |
| Relationship | Participants; relationship type; direction where meaningful; mechanism; conditions; costs/benefits; context |
| Pressure or driver | Natural or human pressure; activity; intensity; duration; timing; pathway; system boundary |
| Exposure | Agent or condition; route; dose/intensity where known; duration; timing; affected organism or system |
| Outcome | Measured endpoint; unit; baseline/comparator; life stage; population or ecosystem scale; time |
| Evidence source | Full citation; stable identifier; source type; date; access level; relevant passage/data; rights |
| Claim or finding | Exact proposition; scope; interpretation; evidence links; counterevidence; status; version |
| Research task | Task ID; question; scope; dependencies; status; contributors; deliverables |
| Review or correction | Scope; reviewer role; methods; conflicts; prior exposure; date; findings; correction history |

Use stable identifiers and explicit relationships between records. Do not make free-text labels carry meanings that should be represented as structured fields.

## 3. Relationship model

Examples of explicit relationships include:

- organism **occupies** habitat;
- organism **passes through** life stage;
- organism **interacts with** another organism;
- organism **performs or participates in** ecological process;
- pressure **acts on** habitat or organism;
- exposure **occurs through** pathway;
- exposure **is associated with / experimentally affects** outcome;
- outcome **is measured in** population or ecosystem;
- claim **is supported by / challenged by** evidence source;
- task **investigates** claim, organism, process or pressure;
- finding **depends on** specified context or assumptions.

Use relationship terms that express the actual evidence. “Associated with”, “caused by”, “predicted by” and “hypothesised to affect” are not interchangeable. A connection in the atlas must not imply causation merely because two records are linked.

## 4. Context and provenance

Each record should preserve, where relevant:
- geographic and ecological scope;
- date or observation period;
- organism identification and taxonomic confidence;
- life stage;
- method and measurement;
- study design and evidence type;
- source passage, table, figure or dataset;
- access and licensing conditions;
- contributor and reviewer roles;
- version and correction history.

Record what source material was actually accessed. Distinguish a full-text review from an abstract-only or secondary-source review.

## 5. Uncertainty and evidence status

Store uncertainty at the claim and relationship level, not only at the document level. Include:
- evidence classification;
- directness and relevance;
- study limitations;
- conflicting findings;
- missing causal links;
- context and generalisability limits;
- review status;
- date of last assessment.

Use the evidence descriptions and claim-checking process in the [Living-World Research Operating and Evidence Framework](LIVING_WORLD_RESEARCH_OPERATING_AND_EVIDENCE_FRAMEWORK_2027-01-01.md). Do not assign false precision or a numerical confidence score without a defined, defensible method.

## 6. Human activity and life-sustaining processes

For human-pressure records, connect the activity or pressure to exposure, affected organisms/habitats/interactions, life stages or ecological processes, measured outcomes and wider consequences. Separately record the human need or function served, beneficiaries, cost-bearers, decision-makers, displaced effects and possible alternatives.

Keep observed effects separate from social or policy interpretations. Do not derive a social rule directly from an ecological relationship.

## 7. Search and navigation views

Potential views include:
- organism and taxon profiles;
- life-stage pathways;
- ecosystem and habitat maps;
- ecological relationship networks;
- pressure-to-outcome pathways;
- evidence and disagreement views;
- research task and dependency maps;
- geographic and temporal views;
- open questions and knowledge-gap views.

These are proposed views, not claims of implemented functionality. Search should support synonyms, scientific names, common names and cross-links without erasing taxonomic uncertainty.

## 8. Access, consent and knowledge governance

Public availability is not the default for every record.

Classify records as appropriate:
- public;
- public with attribution or reuse conditions;
- access restricted by contributor or source terms;
- community-controlled;
- Indigenous knowledge shared under specified authority and conditions;
- sensitive ecological location;
- private or not suitable for atlas inclusion.

Respect Indigenous sovereignty and the authority of knowledge holders over whether knowledge is shared, how it is represented, who can access it, and whether it can be retained. Do not infer permission to digitise, translate, aggregate, publish or reuse knowledge from permission to hear it. Some knowledge should not enter the atlas.

Use location precision proportionate to purpose and risk. Avoid exposing locations of threatened species, vulnerable habitats or culturally sensitive places.

## 9. Quality control and maintenance

Before a record is integrated:
1. Check that its source and provenance are adequate.
2. Check that the claim or relationship is accurately represented.
3. Preserve scope and limitations.
4. Link counterevidence and conflicting interpretations.
5. Check access, consent, copyright and sensitivity.
6. Assign a transparent review status.
7. Record version and date.

Maintain a correction history. Do not silently overwrite a record when evidence changes. Periodically review stale links, taxonomy updates, changed environmental conditions and records whose conclusions depend on superseded evidence.

## 10. Technical implementation questions

The following remain open and require a proportionate technical design:
- whether the first implementation should be a structured repository register, relational database, graph database or linked combination;
- stable identifier and versioning conventions;
- metadata standards and interoperability;
- source licensing and persistent links;
- search, export and accessibility requirements;
- backup, maintenance and stewardship capacity;
- sensitive-data access controls;
- community governance and withdrawal/correction procedures.

Do not select complex infrastructure merely because it appears sophisticated. Start with a maintainable structure that matches actual capacity and can be migrated without losing provenance.

## 11. Status

This specification is proposed. It does not establish that an atlas application, database, access-control system or complete dataset exists. Existing LCSP atlas and register documents remain the current project resources until implementation decisions are separately made and recorded.
