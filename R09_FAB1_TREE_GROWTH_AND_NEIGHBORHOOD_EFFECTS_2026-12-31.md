# R-09 — FAB1 tree growth and neighbourhood effects audit

**Date:** 2026-12-31  
**Status:** Draft findings.  
**Scope:** Targeted review of the Cedar Creek FAB1 (E271) experiment description, public catalogue records and Grossman et al. (2017) primary paper. This is not a raw-data analysis, complete EDI package inspection, systematic review, independent specialist review or comprehensive archive audit.

## 1. Experiment and data context

FAB1 (E271) is the higher-density Cedar Creek forest biodiversity experiment. It was planted in late May 2013 with 8,960 trees from 12 native species in three blocks, with 64 trees per plot at 0.5 m spacing. The design varies species richness and selected functional/phylogenetic dimensions. FAB1 is distinct from FAB2 (E291), planted in 2016–2017 at wider spacing and larger plot sizes. The two experiments share a coordinated research programme and site context but are not one experiment.

The public FAB1 catalogue lists a sapling census dataset for 2013–2020 (eight data years; EDI package knb-lter-cdr.614.newest), alongside other measurements including a one-year carbon-budget record (2019), chlorophyll fluorescence (2018), soil and fungal-community datasets. The EDI package contents were not inspected in this audit.

## 2. Direct tree-growth observations

Grossman et al. (2017), “Species richness and traits predict overyielding in stem growth in an early-successional tree diversity experiment,” *Ecology* 98(10):2601–2614, DOI https://doi.org/10.1002/ecy.1958, analysed growth three years after establishment.

In September of 2013, 2014 and 2015, researchers measured basal diameter and height to the tallest leader of all living trees. Allometric equations were used to estimate incremental stem biomass growth from one year to the next. Growth was examined at two biological scales:
- **Individual/focal-tree scale:** growth of a focal tree in relation to the species composition of its local neighbourhood (approximately 0.25 m²).
- **Plot scale:** per-tree average stem biomass growth in a plot (approximately 12 m²), calculated from the previous and current plot stem biomass totals and the number of living trees.

The authors report that species richness and community-weighted mean functional traits—including mycorrhizal association, leaf nitrogen and calcium, and waterlogging tolerance—were strong independent predictors of stem biomass growth at the plot scale. At the focal-tree neighbourhood scale, local neighbour composition was the stronger predictor. The reported positive biodiversity effect was driven mainly by complementarity, while selection effects were smaller and more variable. Greater phylogenetic diversity did not consistently produce more biomass than expected, and individual trait values or trait-specific diversity could predict growth better than a single multidimensional functional-diversity metric.

This provides a useful link between tree-level growth, neighbourhood composition and plot-level productivity. It shows why the spatial scale of an organism's immediate interactions matters: whole-plot diversity measures did not substitute for local neighbour composition when predicting focal-tree growth.

## 3. Important limits

- This paper measures stem growth, not a complete measure of individual tree condition, survival, reproduction, stress or lifetime fitness.
- It uses allometric equations to estimate stem biomass from measured dimensions; the estimate is not a direct weighing of whole-tree biomass.
- Dead trees were replanted as needed in 2014–2015. The paper's growth analysis concerns living trees and per-capita growth calculations; it is not a direct cohort-survival analysis.
- The study examines early establishment (three years after planting), not mature forest dynamics or long-term ecosystem resilience.
- The authors note that some trait values were drawn from adult trees and assumed to preserve species rankings during seedling development. Ontogenetic changes could affect trait interpretation.
- The paper's positive complementarity result concerns stem biomass growth under this experiment's conditions. It should not be generalized to all tree species, forest types, life stages, ecosystem functions or organismal flourishing.
- The one-year FAB1 carbon-budget record and other catalogue datasets are not shown by catalogue metadata alone to be paired with the 2013–2015 individual-tree growth measurements.

## 4. Relationship to FAB2 and the life-centred research question

FAB1 and FAB2 together offer complementary evidence:
- **FAB1:** early individual-tree and plot-level stem growth, local neighbourhood effects and diversity/trait predictors.
- **FAB2:** longer early-period mortality records across larger plots, with evidence that mortality differed among species, plot sizes and diversity treatments.

These endpoints should not be merged or treated as direct replications. Planting density, plot size, years, treatment structures and response variables differ. Their shared site and 12-species pool may support carefully designed comparisons, but only after the treatment tables, data versions and variable definitions are inspected.

A life-centred reading asks whether individual trees survive, grow, maintain condition and eventually reproduce, while also examining how their communities influence ecosystem processes. FAB1's stem-growth results are valuable but do not establish that individual trees flourish. FAB2's mortality results add survival evidence but do not establish growth, condition or reproductive success for each survivor.

## 5. Next work

1. Inspect EDI metadata and raw tables for FAB1 sapling census (knb-lter-cdr.614.newest), allometry, tree dimensions and mortality/replanting records.
2. Identify whether individual tree IDs persist across annual measurements and distinguish original seedlings from replacements.
3. Determine whether FAB1 growth, survival, carbon-budget, soil, microbial and trophic datasets share plot/tree/year identifiers.
4. Compare FAB1 and FAB2 only with explicit controls for planting density, plot area, establishment year, treatment design and replanting history.
5. Avoid describing early stem growth or plot-level overyielding as complete evidence of organism flourishing or whole-ecosystem resilience.

**R-09 remains Draft findings.** This is a targeted desk synthesis of public experiment documentation, catalogue metadata and one peer-reviewed primary study. No raw data were downloaded or analysed.
