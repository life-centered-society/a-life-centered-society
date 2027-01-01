# R-09 — Cedar Creek cross-experiment organism and process-data audit

**Date:** 2026-12-31  
**Status:** Draft findings; targeted public-catalogue and experiment-page audit.  
**Scope:** Follow-up to the E120 catalogue coverage audit. Reviewed Cedar Creek public experiment descriptions and live catalogue entries for E244, E249 and E284, plus selected older small-mammal records. This is not a complete Cedar Creek archive audit, raw-data analysis, systematic review, independent specialist review or field study. EDI package contents were not successfully opened in this pass; no raw data were downloaded or harmonized.

## Question

Do other Cedar Creek experiment identifiers contain organism-level or microbial measurements that can be related to ecosystem-process measurements, and what are the limits of those links?

## Findings

### E284 — rhizosphere microbial community work within E120 plots

The E284 experiment page explicitly says its work took place in long-term E120 experimental plots. It reports 2009 rhizosphere sampling from three individual plants of each of four target plant species across plots with 1, 4, 8, 16 or 32 plant species. The work included culture-based tests of pathogen-suppressive activity by soil streptomycetes, amplicon sequencing of bacterial/streptomycete communities, and soil chemistry measured for each sample. Resulting sequence data are identified as NCBI SRA accession **SRA019985**.

The live Cedar Creek catalogue lists one E284 dataset, “Streptomyces pathogen suppressive activity in plant communities varying in diversity,” with catalogue year **2010** (one year). This differs from the experiment page's stated 2009 sample collection. The discrepancy is retained; the catalogue year should not silently be substituted for the sampling year or vice versa.

This is an important microbial-community and functional assay addition to the E120 evidence picture. It does not establish microbial individual survival, lifetime reproduction, physiological condition or flourishing. Amplicon composition and culture-based pathogen-suppression assays answer different questions and neither is a complete measure of microbial life histories.

### E244 — food-web manipulation nested within E120

E244 manipulates insects, soil fungi and foliar fungi using insecticide/fungicide treatments in subplots associated with E120 plant-diversity plots. It measures vegetation indices frequently during the growing season and annually measures plant-species biomass, plant diversity and root biomass. The experiment page describes the design as testing how food-web components modify ecosystem functions.

There is an internal plot-count inconsistency on the public E244 page: its overview says E244 is nested within **32** BigBio/E120 plots, while its detailed methods say the 2008 food-web manipulation subplots were nested within **41** E120 plots. The catalogue or raw design records must resolve this before any quantitative interpretation; neither number is selected as definitive here.

The current public catalogue lists E244 plant aboveground biomass (2007–2021; 14 data years), plant percent cover (2008–2024; 13 data years), root biomass (2009–2024; 8 data years), multispectral reflectance (2008–2019; 12 data years), and one-year leaf nutrient and greenhouse pesticide-effect datasets. The catalogue listing inspected did not itself show a long-term insect or fungal abundance/demography dataset for E244. This is not proof such observations were never made or are absent from other records.

The experimental manipulations are potentially valuable causal evidence about food-web components and plant/ecosystem responses. However, reducing insects or fungi experimentally and measuring plant responses does not by itself reveal the condition, survival or reproduction of each affected consumer or decomposer taxon. The page also reports use of broad-spectrum pesticide treatments; any interpretation of treatment effects must consider direct and non-target effects and should inspect actual controls and validation measures rather than assume selectivity.

### E249 — biodiversity and climate experiment, using a subset of E120 plots

E249 (Biodiversity and Climate, 2009–2015) used a subset of **38** E120 plots and factorial warming treatments. Its stated design included productivity, carbon/nitrogen dynamics, stability, and plant, microbe and insect abundances under plant-diversity, composition, temperature and precipitation treatments.

The current catalogue contains a broader set of measurements than the short E249 summary initially suggested:
- ant responses to experimental warming and plant diversity (2011; one year);
- individual phenology (2009–2011; three data years);
- population-level phenology (2009–2011; three data years);
- soil microbial functions and enzyme activity (2011–2012; two data years);
- net nitrogen mineralization (2009–2010; two data years);
- plant aboveground biomass (2007–2015; eight data years);
- root biomass (2009–2012; three data years);
- soil temperature/air temperature/humidity and soil moisture records.

This provides potentially useful paired ecological context: an insect group (ants), individual- and population-level phenology, microbial process assays, plant production and soil processes. However, the catalogue titles and date spans alone do not establish the exact sampling units, plot-level join keys, species coverage, repeated measures per individual, or whether the individual phenology records include survival, growth or reproduction. Phenology is not equivalent to fitness or flourishing; microbial enzyme activity is not microbial demographic success.

E249 is a distinct experiment, albeit conducted in selected E120 plots. Its treatment structure and measurement dates must be retained rather than merged indiscriminately with E120.

### Small mammals and other organisms in older Cedar Creek experiments

The live catalogue shows small-mammal abundance datasets under several other experiment identifiers, including E172 and older nitrogen/herbivory experiments. For example, the E172 catalogue entry lists small-mammal abundance for 1982–1984 (three data years), alongside plant biomass, roots, soil carbon, soil nitrogen and soil nitrate/ammonium datasets with different temporal coverage. Other experiment records list small-mammal abundance over 1982–1985, and an older E014 record lists 1983–1993 (four data years).

These records demonstrate that Cedar Creek's broader archive contains small-mammal observations, but they are not E120 records and cannot be treated as measurements from E120 plots. Their experimental settings, plot identities, species, methods and sampling schedules require separate examination before comparison or integration.

## Cross-experiment interpretation

The audit now identifies several distinct levels of potentially relevant evidence:

1. **Within E120:** plant production, soil chemistry, and sampled arthropod counts/richness in selected datasets.
2. **Nested in E120:** E284 microbial community and pathogen-suppression measurements; E244 food-web manipulation and plant responses; E249 warming/diversity treatments with ant responses, individual/population phenology and microbial-function measurements.
3. **Other Cedar Creek experiments:** small-mammal and other organism records, which may offer comparative context but are not automatically joinable to E120.

These findings materially revise the earlier narrow impression that microbial and organism records were not visible beyond E120's own catalogue subsection. The broader platform and cross-experiment catalogue contains important additional evidence. They do **not** establish that all these data can be combined into a single integrated analysis.

## Data compatibility and life-centred safeguards

Before any cross-dataset analysis, inspect actual metadata and data tables for:
- experiment, plot, subplot and treatment identifiers;
- individual, species/taxon and sample identifiers;
- collection dates, sampling frequency and time of day/season;
- spatial footprint and nesting structure;
- measured variables, units, detection limits and missingness;
- direct observations versus indices, assays, sequencing-derived estimates or modelled quantities;
- whether the same plots and organisms are represented across process and organism datasets;
- whether measurements capture survival, growth, condition, reproduction, recruitment, movement or only abundance/phenology/community composition.

Do not treat ecosystem process rates, enzyme activity, plant biomass, microbial sequence diversity, ant abundance, phenology or small-mammal abundance as interchangeable measures. None alone establishes that organisms are surviving well or flourishing. Apply the standing LCSP safeguard: ecosystem functioning must be examined alongside organism- and population-level outcomes; neither substitutes for the other.

## Access and verification limits

Cedar Creek's information-management page says the majority of LTER data are released within two years and that users must create an account to access full datasets. The E284 EDI package link (catalogue package identifier **knb-lter-cdr.529.newest**) was not accessible through the web retrieval route used in this audit. Therefore this note records public experiment descriptions and catalogue metadata, not a raw-data or EDI metadata inspection. The same limitation applies to the E120 arthropod package and other linked EDI records unless separately accessed.

## Next work

1. Obtain and inspect EDI metadata and tabular files for E284 (package knb-lter-cdr.529.newest), E120 arthropods (knb-lter-cdr.418.newest), and selected E249/E244 datasets.
2. Resolve E284's 2009 sampling versus 2010 catalogue-year discrepancy from package metadata and methods.
3. Resolve E244's 32-versus-41 E120 plot-count discrepancy using treatment tables and publication methods.
4. Determine whether E249 individual/population phenology tables share plot/treatment/date keys with plant biomass and microbial-function records; identify precisely what “individual phenology” measures.
5. Inspect small-mammal dataset metadata under E172 and other experiment IDs, preserving their separate experimental provenance.
6. Only after data access, assess joinability and direct demographic endpoints. Do not claim an integrated analysis until a reproducible join and variable audit have been completed.

**R-09 remains Draft findings.** This audit is a targeted public-source desk review, not a systematic review, raw-data analysis, comprehensive archive audit, independent specialist review or field study.


### E249 ant-community publication cross-check

A related primary study, Clark, Eisenhauer and Tilman, “Experimental warming weakens positive plant diversity effects on pitfall trap sampled ant diversity” (*Soil Organisms* 94(1), DOI https://doi.org/10.25674/so94iss1id177), directly reports pitfall-trap-sampled ant diversity and activity in the Cedar Creek factorial plant-richness × warming experiment. Sampled ant diversity increased with sown plant richness, but the positive relationship weakened significantly under experimental warming, especially at more aggregated spatial scales. This supports the catalogue identification of an E249 ant-response dataset and provides a concrete example of an organism-community response whose relationship with plant diversity changes under warming. It measures sampled diversity/activity, not ant individual survival, body condition, colony persistence or reproduction. The article page stated that data download was not yet available at the time inspected; an EDI catalogue package is separately listed (knb-lter-cdr.600.newest) and still requires direct metadata/table inspection.
