# R-09 — Cedar Creek E120 public dataset coverage audit

**Date:** 2026-12-31  
**Status:** Draft findings; targeted public-catalogue audit.  
**Scope:** Review of the Cedar Creek LTER E120 experiment description, public data catalogue entries, selected dataset metadata pages, and a published supplementary-data description. This is not a complete audit of all Cedar Creek archives, restricted datasets, investigator-held data, publications, raw data files or data quality. No raw data were downloaded, harmonized or statistically reanalysed.

## Question

What evidence is publicly catalogued for E120 (Biodiversity II), how do its time spans differ across measurement types, and what can the catalogue establish about the integration of ecosystem processes with organism-level outcomes?

## Experiment design and stated objectives

E120 began in 1994. It manipulates plant species richness in replicated grassland plots and was designed to investigate primary productivity and soil feedbacks, stability under environmental variation and biotic pressures, planted-species abundance, insect trophic groups, small-mammal dynamics and habitat choice, soil nutrient dynamics, and soil microbial and macro-organism composition and biodiversity.

The experiment page describes 168 treatment plots of 9 × 9 m with 1, 2, 4, 8 or 16 planted perennial grassland species, drawn from 16 species in four functional groups. The stated objectives are broad, but they must not be mistaken for evidence that every variable was measured continuously or is represented in the public data catalogue.

Source: https://cedarcreek.umn.edu/research/experiments/e120

## Public catalogue coverage observed

The live Cedar Creek data catalogue page was inspected on 2026-12-31. It lists the following E120 datasets and coverage:

| Dataset | Catalogue year span | Catalogue-reported number of data years |
|---|---:|---:|
| Plant aboveground biomass data | 1996–2023 | 28 |
| Main plots all arthropod insect sweep-net sampling | 1996–2006 | 10 |
| Root biomass | 1997–2017 | 11 |
| Soil carbon | 1994–2017 | 8 |
| Soil nitrogen | 1994–2017 | 8 |
| Soil nitrate and ammonium | 1996–2007 | 7 |
| Plant aboveground biomass carbon and nitrogen | 1996–2006 | 7 |
| Plant species percent cover | 1996–2007 | 6 |
| Root carbon/nitrogen | 1997–2006 | 6 |
| Percent light penetration | 1996–2000 | 5 |
| Soil phosphorus | 1994–2017 | 2 |
| Fire behavior | 1997–2014 | 9 |
| Fire severity | 2011–2014 | 2 |
| Fire temperatures | 2000–2014 | 4 |
| Local plant diversity and soybean biological-control aphid/enemy/harvest datasets | 2011–2012 | one year per listed dataset |
| Invasion-strip root biomass and soil nitrogen | 2002 | one year each |
| Plant traits and plot coordinates | 2008 and 1994 respectively | one year each |
| Developing seedheads treated with fungicide/insecticide; fire fuel load | 2005 and 2015 respectively | one year each |

The catalogue's “number of years with data” should be treated separately from the inclusive start/end span. For example, soil carbon is listed as spanning 1994–2017 but with eight years of data; it is not a 24-year annual time series. Similarly, the biomass catalogue page currently reports 1996–2023 and 28 years, whereas an older indexed search result showed 1996–2021 and 26 years. This audit uses the current live catalogue page and notes the discrepancy rather than silently combining versions.

Sources:
- Catalogue: https://cedarcreek.umn.edu/research/data
- Plant aboveground biomass metadata: https://cedarcreek.umn.edu/research/experiments/e120/dataset/plant-aboveground-biomass-data
- Arthropod sampling metadata: https://cedarcreek.umn.edu/research/experiments/e120/dataset/main-plots-all-arthropod-insect-sweepnet-sampling-1996-2006
- Soil carbon metadata: https://cedarcreek.umn.edu/research/experiments/e120/dataset/soil-carbon

## What a published supplementary dataset shows

Clark et al. (2015), “Spatial convergent cross mapping to detect causal relationships from short time series,” *Ecology* 96:1174–1181, DOI https://doi.org/10.1890/14-1479.1, publishes an E120 file named e120_bmins.csv described as containing plant biomass and insect dynamics. Its documented variables include sampling year/month, plot, assigned and maintained plant species counts, aboveground plant biomass, soil nitrate, insect individuals in a sweep-net sample, and insect species richness.

This is a useful paired dataset because it places plant production, a soil nutrient measure and sampled insect abundance/richness in a common plot/time record. However, the insect variables in this described file are aggregate sweep-net count and species count, not individual insect survival, lifetime reproduction, condition or demographic trajectories. The supplementary file is a selected analysis dataset, not a comprehensive account of all E120 observations.

Source: https://esapubs.org/archive/ecol/E096/105/suppl-1.php

## What can and cannot be concluded

### Supported by the inspected public records

1. E120 has substantial long-term plant-production data: the current catalogue lists 28 data years between 1996 and 2023.
2. The public catalogue also lists arthropod sweep-net data over ten years, root biomass over eleven years, and several soil nutrient/carbon datasets with fewer sampling years.
3. At least one published supplementary dataset explicitly pairs plot-level plant biomass and soil nitrate with insect sample counts and insect richness.
4. The experiment's research objectives are broader than the organism groups and time series visible in the catalogue entries inspected.
5. The catalogue coverage is uneven. Long plant-biomass coverage does not imply equally long insect, soil, or organism-demographic coverage.

### Not established by this audit

1. Whether all planned small-mammal, fungal, bacterial, earthworm and other soil-organism observations were collected, retained, published or deposited under another experiment identifier.
2. Whether there are additional E120 datasets not visible in the catalogue page or indexed by the search interface.
3. Whether the publicly listed datasets have compatible plot identifiers, sampling dates, methods and missingness patterns that would permit a single integrated analysis.
4. Whether plant species-level biomass/abundance data are available in a sufficiently detailed and comparable form across all years; the catalogue entry title alone does not establish the underlying variable structure.
5. Whether insect sample counts and richness represent broader insect population trends; sweep-net samples are method- and season-dependent indices.
6. Whether any measured organism-level outcome demonstrates individual condition, survival, reproductive success or flourishing. The inspected catalogue and supplementary variable descriptions do not provide such a demonstration.

## Important interpretive distinction

The public E120 record supports a meaningful but partial integration of ecosystem processes and sampled organism abundance: plant biomass and soil nitrate can be considered alongside insect counts and richness. This is stronger than relying on ecosystem productivity alone. It remains insufficient to infer that individual insects, small mammals, fungi, bacteria, or all plants are surviving well or flourishing.

A measured aggregate abundance or richness is not a direct measure of individual condition, survival or reproduction. Likewise, the presence of a research objective is not proof of a complete dataset.

## Next evidence work

1. Inspect the EDI metadata and data tables for the main plant biomass, arthropod, soil carbon/nitrogen and root biomass records; determine exact variables, plot coverage, sampling dates, methods, missingness and whether records can be joined.
2. Search Cedar Creek's other experiment identifiers and platform records for the small-mammal, fungal, bacterial and soil-fauna work described in E120's objectives. Do not assume those measurements are absent because they are not listed under E120 in the public catalogue view.
3. Review published E120 analyses to distinguish plot-level productivity, species-level abundance, insect sampling indices, soil processes and demographic endpoints.
4. Identify whether any paired studies include direct organism-level measures such as survival, reproduction, condition, disease or life-stage transitions.
5. If a raw-data analysis is later undertaken, document the exact dataset versions, variables, join keys, exclusions, statistical methods and reproducible code before making inferential claims.

## Limits and status

Targeted desk audit of selected public pages and one supplementary-data description. No raw data download, statistical reanalysis, systematic review, comprehensive archive audit, fieldwork or independent specialist validation has been performed. Public catalogue entries can change; catalogue-reported coverage is not a substitute for metadata and raw-data inspection.

**R-09 remains Draft findings.** This audit does not establish that all relevant organismal measurements are absent; it identifies the next verifiable data-inspection tasks and prevents research objectives from being confused with completed measurement coverage.