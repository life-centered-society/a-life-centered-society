# R-09 — FAB2 Data Provenance and Raw-Table Access Audit

**Date:** 2026-12-31  
**Research track:** R-09 — Biodiversity, ecosystem functioning and context dependence  
**Status:** Targeted provenance/access audit; raw-table inspection not completed. R-09 remains **Draft findings**.

## Purpose

Clarify the publicly documented provenance of the FAB2 (Cedar Creek experiment E291) mortality and sapling-census datasets, identify the exact version information supported by the primary paper, and record the boundary between catalogue metadata and actual raw-data inspection.

## Verified public records

The Cedar Creek public catalogue identifies:

- **Tree mortality:** 2016–2022, seven data years; EDI package `knb-lter-cdr.737.newest`. Catalogue record: https://cedarcreek.umn.edu/research/experiments/e291/dataset/tree-mortality
- **Sapling census:** 2016–2021, six data years; EDI package `knb-lter-cdr.654.newest`. Catalogue record: https://cedarcreek.umn.edu/research/experiments/e291/dataset/sapling-census
- The E291 catalogue also lists allometry and sapling-volume records for 2016–2022. Live catalogue: https://cedarcreek.umn.edu/research/data

The primary FAB2 platform paper (Cavender-Bares et al. 2024, *Methods in Ecology and Evolution* 15:2400–2414, DOI https://doi.org/10.1111/2041-210X.14435) explicitly cites the tree-mortality package as **EDI revision 2**, with package DOI https://doi.org/10.6073/pasta/9dd4a62f134757068a7d0a2992ef4593. The paper's data availability statement therefore gives stronger version provenance for mortality than the catalogue's moving `.newest` alias. The sapling-census catalogue link currently uses `.654.newest`; this audit did not independently establish its revision number.

## Access attempt and exact limitation

The EDI portal links for packages .737 and .654 were opened through the available research interface, but the portal pages did not render there. The PASTA metadata and data endpoints were also not retrievable through that interface during this session.

This is an access limitation of the current research interface, **not evidence that the public datasets are unavailable**. The primary paper and Cedar Creek catalogue continue to identify the records and their access links.

## What has and has not been inspected

**Inspected:** Cedar Creek catalogue records; the primary FAB2 paper and its data-availability statement; the exact mortality package revision cited by that paper; the catalogue years and package identifiers.

**Not inspected:** EDI EML metadata contents; downloadable data tables; table/column names; tree identifiers; plot identifiers; planting-cohort fields; annual status coding; death criteria; replacement-tree identifiers; missingness; raw-data version history; or whether the mortality and census tables can be joined reliably.

No raw data were downloaded, parsed, harmonized or statistically reanalysed. No cohort survival was reconstructed.

## Implications for interpretation

The previously documented FAB2 mortality findings remain findings from the published paper, not independent results from LCSP reanalysis. Replanting during establishment, multiple planting cohorts, plot attrition and the 2022 conversion of large monoculture plots must be accounted for before interpreting a joined longitudinal record.

The next data task must determine whether each tree can be followed through time and whether original planting cohorts can be distinguished from replacements. It must not infer this from the existence of a sapling census or mortality package.

## Next steps

1. Obtain the EDI metadata and data tables for mortality package .737, revision 2, and record all entity names, attributes, units, missing-value codes and methods.
2. Obtain the EDI metadata and tables for sapling census package .654, recording its exact revision.
3. Inspect allometry and sapling-volume packages and test whether stable tree, plot, species and year identifiers permit defensible linkage.
4. Determine how deaths, missing trees, replacements, replanting dates and the 2022 plot redesign are represented.
5. Build a variable/identifier crosswalk before any join; preserve source versions and raw files.
6. Search for paired E291 ecosystem-process measurements, but treat a common experiment label or plot identifier as insufficient proof of temporal or observational compatibility.

## Method safeguard

An ecosystem’s continued functioning is not, by itself, evidence that the organisms within it are surviving well or flourishing. Ecosystem-level functions must be examined alongside organism- and population-level outcomes; neither substitutes for the other.

## Sources

- Cavender-Bares, J. et al. (2024). “Forest and Biodiversity 2: A tree diversity experiment to understand the consequences of multiple dimensions of diversity and composition for long-term ecosystem function and resilience.” *Methods in Ecology and Evolution* 15:2400–2414. https://doi.org/10.1111/2041-210X.14435
- Cedar Creek LTER, E291 Tree mortality catalogue record. https://cedarcreek.umn.edu/research/experiments/e291/dataset/tree-mortality
- Cedar Creek LTER, E291 Sapling Census catalogue record. https://cedarcreek.umn.edu/research/experiments/e291/dataset/sapling-census
- Cedar Creek LTER, Data Catalog. https://cedarcreek.umn.edu/research/data
- EDI package DOI cited by the primary paper: https://doi.org/10.6073/pasta/9dd4a62f134757068a7d0a2992ef4593
