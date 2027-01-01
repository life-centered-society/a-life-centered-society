# R-09 — FAB2 tree mortality and ecosystem-context audit

**Date:** 2026-12-31  
**Status:** Draft findings.  
**Scope:** Targeted review of Cedar Creek FAB2 experiment documentation, its E291 tree-mortality and sapling-census catalogue records, the 2024 primary experiment paper and its 2025 correction. This is not a raw-data analysis, complete EDI package inspection, systematic review, independent specialist review or comprehensive archive audit.

## 1. Why FAB2 is relevant to R-09

The E120/E249/E284 work provided important plant, microbial and phenological evidence, but direct organism-level outcomes remained uneven. FAB2 offers a useful complementary case because it records tree mortality and census outcomes alongside an experimental design intended to test tree diversity, composition, ecosystem processes and resilience.

FAB2 is experiment E291, part of Cedar Creek's Forest and Biodiversity platform. The current Cedar Creek experiment page reports 31,200 trees from 12 native species, planted in 2016 and 2017 in a combination of 100 m² and 400 m² plots. The platform also includes FAB1 (E271), planted in 2013 at higher density and smaller plot size. Do not merge FAB1 and FAB2 as one experiment; they are adjacent, coordinated studies with distinct plot sizes, densities, and establishment histories.

## 2. Direct organism-level records

The current public catalogue lists:
- **E291 Tree mortality:** 2016–2022, seven data years, EDI package knb-lter-cdr.737.newest.
- **E291 Sapling Census:** 2016–2021, six data years, EDI package knb-lter-cdr.654.newest.
- E291 also lists allometry and sapling-volume records (2016–2022, seven data years each).

The catalogue pages confirm titles and year coverage but not the raw variables, census protocol, individual identifiers, death criteria, treatment-level sample sizes, missingness, or whether sapling census and mortality tables can be linked. EDI package contents were not accessible in this audit. The paper provides methods and summary results but does not substitute for direct inspection of the current data tables.

## 3. Published mortality evidence

Cavender-Bares et al. (2024), “Forest and Biodiversity 2: A tree diversity experiment to understand the consequences of multiple dimensions of diversity and composition for long-term ecosystem function and resilience,” *Methods in Ecology and Evolution* 15:2400–2414, DOI https://doi.org/10.1111/2041-210X.14435, reports the experiment's design and initial mortality results.

FAB2 tests 12 native tree species across monocultures and mixtures with species richness levels of 1, 2, 4, 6 and 12, with variation in functional and phylogenetic diversity. The main 100 m² plots were planted in 2016; 400 m² plots were planted in 2017. Trees were spaced at 1 m. The experiment was irrigated during establishment, and dead seedlings were replanted annually in the 100 m² plots during 2017–2020 and in the 400 m² plots through 2022.

### Main reported results

- During the first six years, mortality in 400 m² monoculture plots was higher than in 100 m² plots.
- Across all species, annual mortality averaged approximately **5% in 100 m² plots** and **17% in 400 m² plots**.
- In 100 m² plots, mortality differed among species and diversity treatments; overall mortality was lower in more diverse plots, with a significant species × diversity interaction.
- *Tilia americana* (American basswood) and *Acer negundo* (boxelder) showed especially high mortality in monoculture and low-diversity settings; their mortality declined as plot diversity increased.
- In 400 m² plots, mortality differed strongly among species and plot size, but no diversity effect was discernible in that subset. The authors note the limited power: 36 large monoculture plots but only five 12-species polycultures.
- The authors suggest drought and light stress as likely mechanisms, including the possibility that heterospecific neighbours provided shade that reduced evaporative stress for vulnerable species. These are proposed explanations, not mechanisms independently demonstrated by the mortality analysis.

This is meaningful evidence that tree diversity can be associated with improved survival of particular tree species under the conditions of this experiment. It is not a universal rule that every species benefits from higher diversity or that greater richness alone explains all survival differences. Species identity, functional traits, phylogenetic composition, plot size, drought exposure and local interactions matter.

## 4. Important design and interpretation limits

### Replanting and cohort survival

Mortality percentages in the paper include trees newly or previously planted in the plots. Because dead seedlings were replanted during establishment, the annual mortality figures should not be interpreted as cumulative survival of the original planting cohort. They describe annual mortality in a changing mixture of original and replacement individuals. The raw data are needed to reconstruct original-cohort survival, replacement histories and age/planting-cohort effects.

### Plot-size and treatment imbalance

The 100 m² and 400 m² designs are not balanced replicas of the same richness treatment structure. The 100 m² plots include 148 plots across five richness levels; the large plots began with 36 monocultures and five 12-species polycultures. The large-plot monoculture structure was later altered: in spring 2022, eleven large monoculture plots were removed from the main experiment and converted to the Oak-DIV experiment because of low initial survival in several species. The published table reports that 25 of the original 36 large monocultures remained. This attrition and redesign affect later comparisons and must be represented explicitly.

### Drought and establishment conditions

The experiment was irrigated during its first six years (2016–2022), but the authors attribute high early mortality in some large monocultures partly to several consecutive drought years and discuss shade/light conditions as possible mechanisms. The paper also notes especially high susceptibility among some newly planted replacements during the 2022 extreme summer drought. Distinguish initial establishment stress, mortality of replacement trees and longer-term survival after canopy closure.

### Ecosystem-function integration is still incomplete

FAB2 is designed to connect tree survival and growth with other trophic levels, soil biota, microclimate, nutrient cycling, decomposition, productivity and resilience. The 2024 paper explicitly presents its mortality results as early findings from a long-term platform; it does not provide a fully integrated analysis demonstrating how the measured tree mortality outcomes caused or altered ecosystem functioning. The E291 mortality and sapling-census records are valuable organism/population-level endpoints, but the corresponding raw datasets and paired ecosystem-process measurements still need inspection.

The experiment is adjacent to the BioDIV grassland experiment, enabling comparisons under the same broad soil and climate setting. Adjacency is not itself evidence that measurements share plot IDs, sampling schedules or directly comparable methods.

## 5. Correction to the 2024 publication

A 2025 correction (DOI https://doi.org/10.1111/2041-210X.70035) clarifies that FAB2 is the largest of the IDENT tree-diversity experiments in North America, not the largest tree-diversity experiment of any kind in North America. LCSP should use the corrected description if discussing its comparative scale.

## 6. Life-centred interpretation

FAB2 contributes stronger direct organism-level evidence than aggregate biomass or ecosystem-function metrics alone:
- individual-tree mortality is a direct outcome for the planted organisms;
- sapling censuses and volume/allometry records may help characterize growth and population structure;
- species-specific mortality responses show that a community-level average can conceal substantial differences among species;
- higher diversity was associated with lower mortality for some vulnerable species in the 100 m² plots, but this was not uniform across all plot sizes and treatments.

However, mortality alone does not establish flourishing. It does not measure the condition, growth trajectory, reproduction, physiological stress, symbiotic relationships or lifetime performance of every surviving tree. Nor does a surviving tree necessarily experience good condition. These outcomes should be examined alongside mortality, not inferred from it.

This case supports the standing LCSP safeguard: ecosystem functioning and organism/population outcomes must be examined alongside one another; neither substitutes for the other.

## 7. Next work

1. Obtain EDI metadata and raw tables for E291 mortality (knb-lter-cdr.737.newest), sapling census (.654.newest), sapling volume and allometry. Identify tree IDs, plot IDs, species, planting cohort, replacement events, dates, death status, measurement variables and missingness.
2. Reconstruct original-cohort survival separately from annual mortality including replacement trees.
3. Document the 2022 conversion of eleven large monoculture plots to Oak-DIV and how those plots are represented in mortality/census tables.
4. Inspect paired FAB2 soil, microclimate, productivity, nutrient-cycling, decomposition, microbial, herbivore and remote-sensing records. Determine which share plot/year keys with the mortality and census data.
5. Keep FAB1 and FAB2 distinct while considering whether their adjacent, same-site designs permit carefully controlled comparisons with BioDIV grassland experiments.
6. Do not claim that FAB2 has already demonstrated an integrated mortality–ecosystem-function relationship until the paired data are inspected and analysed.

**R-09 remains Draft findings.** This note is a targeted desk synthesis of public experiment documentation, catalogue metadata and the published experiment paper. No raw EDI data were downloaded or analysed, and no comprehensive archive audit or independent specialist review was performed.
