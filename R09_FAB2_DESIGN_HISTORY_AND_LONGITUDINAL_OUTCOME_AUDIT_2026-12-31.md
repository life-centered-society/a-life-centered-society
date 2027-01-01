# R-09 — FAB2 Design-History and Longitudinal Outcome Audit

**Date:** 2026-12-31  
**Research track:** R-09 — Biodiversity, ecosystem functioning and context dependence  
**Status:** Targeted source cross-check; design discrepancies unresolved; no raw-data analysis. R-09 remains **Draft findings**.

## Purpose

Cross-check the current Cedar Creek E291 experiment description against the 2024 peer-reviewed FAB2 platform paper, focusing on treatment allocation, planting/replanting chronology, longitudinal organism measures and family-level tracking. This is needed before reconstructing cohorts or joining mortality with other outcomes.

## Source comparison

### Treatment allocation

The current Cedar Creek E291 page lists the 148 100 m² plots as 36 monocultures, 46 two-species plots, 46 four-species plots, 10 six-species plots and 10 twelve-species plots. The peer-reviewed 2024 paper instead reports 36, 47, 45, 10 and 10, respectively. Both total 148 plots, but the two- and four-species allocations differ by one plot in opposite directions. The discrepancy is unresolved; do not silently choose one count or infer which treatment assignment changed. The paper's Table 1 and Methods report the 47/45 allocation.

### Planting and replanting chronology

The current Cedar Creek page says the 100 m² plots were planted in April–May 2016, the 400 m² plots in April–May 2017, and dead seedlings were replanted from 2018 to 2021.

The 2024 paper states that all seedlings that died in the 100 m² plots were replanted each year between 2017 and 2020. It also says 100 m² plots were planted in 2016 and 400 m² plots in 2017, and that both were replanted as necessary for three years. These statements are not identical to the current site-page summary. The exact operational history by plot size, year and cohort remains unresolved pending dated protocols and raw census/mortality tables.

### Direct organism-level measurements

The 2024 paper states that all trees are measured annually for survival and growth; growth measures include height, stem basal diameter and diameter at breast height once attained. The paper's mortality calculations are annual species-by-plot percentages. It explicitly says mortality percentages include trees newly or previously planted in plots. This confirms that annual tree survival/growth is a stated measurement programme, but it does not establish how persistent individual tree identifiers or replacement histories are encoded in the public files.

### Within-species family tracking

The paper states that half-sib families were tracked for five species: *Acer rubrum*, *Betula papyrifera*, *Quercus ellipsoidalis*, *Q. macrocarpa* and *Q. rubra*. The Cedar Creek page independently lists these same five maternal-line species. This creates a potential family-level dimension for those species, but does not prove that maternal-family identifiers are present in every annual census or mortality table. Verify in metadata and data tables before proposing family-level analyses.

### Ecosystem and other-trophic-level measurement schedule

The 2024 paper reports archived composite soil samples from the start of the experiment, monthly growing-season multispectral imagery and LiDAR point clouds beginning in 2022, and future/periodic herbivore and disease surveys (approximately every five years, with opportunistic monitoring). Seed-output surveys are planned after most species reach reproductive maturity, estimated at roughly ten or more years after establishment.

These are not all equivalent to continuous annual measurements. Some are archived baseline samples, some are remote-sensing campaigns beginning in 2022, and some are planned future or periodic measures. The paper's stated long-term research programme must not be confused with currently available paired time series.

## Implications

1. The published tree-level measurement programme may offer a route to individual survival and growth histories, but persistent identifiers, cohort flags and replacement coding must be verified from the data.
2. Replanting means annual plot/species mortality percentages are not automatically original-cohort survival curves.
3. Five species have a documented maternal-family tracking design; family-level analysis remains conditional on data fields and coverage.
4. Ecosystem-process integration is temporally and methodologically heterogeneous: baseline soil archives, remote sensing from 2022, periodic biotic surveys and future seed output should not be treated as one synchronized series.
5. Current site-page and paper treatment/replanting summaries conflict in specific details. Preserve both source statements until dated design records resolve them.

## What was not done

No EDI EML metadata or raw data tables were retrieved. No tree IDs, plot IDs, maternal-family variables, cohort codes, annual status fields, replacement records, missingness or ecosystem-data join keys were inspected. No raw-data join, cohort reconstruction or statistical reanalysis was performed.

## Next steps

- Obtain the dated treatment tables and protocols linked from the Cedar Creek E291 page; preserve file dates/versions.
- Inspect EDI mortality (.737 revision 2), sapling census (.654 exact revision), allometry and sapling-volume metadata and tables.
- Test whether individual tree identifiers persist across years and whether original/replacement plantings and maternal families are separately coded.
- Reconcile the 46/46 versus 47/45 treatment count and the 2017–2020 versus 2018–2021 replanting summaries against source records.
- Inventory soil, remote-sensing, herbivore, disease and seed-output records by actual sampling date, plot coverage and identifier.
- Build a variable/identifier crosswalk before any data linkage.

## Sources

- Cedar Creek LTER, E291 experiment page: https://cedarcreek.umn.edu/research/experiments/e291
- Cavender-Bares et al. (2024), *Methods in Ecology and Evolution* 15:2400–2414, DOI https://doi.org/10.1111/2041-210X.14435. Relevant methods/results include FAB2 plot design, replanting, maternal-family tracking, annual tree survival/growth, archived soils, remote sensing and future biotic/seed-output monitoring.
- Cedar Creek LTER, E291 data catalogue: https://cedarcreek.umn.edu/research/data

## Method safeguard

An ecosystem’s continued functioning is not, by itself, evidence that the organisms within it are surviving well or flourishing. Ecosystem-level functions must be examined alongside organism- and population-level outcomes; neither substitutes for the other.
