# R-09 — E249 phenology and E284 microbial evidence audit

**Date:** 2026-12-31  
**Status:** Draft findings.  
**Scope:** Targeted audit of Cedar Creek E249 dataset metadata, experiment design documentation, a 2012 LTER proposal, and two peer-reviewed E284-related microbial studies. This is not a raw-data reanalysis, complete EDI package inspection, systematic review, comprehensive archive audit, independent specialist review or field study.

## 1. E249: individual and population phenology records

The current Cedar Creek catalogue lists two separate E249 datasets:
- **Phenology of individuals**, 2009–2011, three data years, package knb-lter-cdr.575.newest.
- **Population level phenology**, 2009–2011, three data years, package knb-lter-cdr.576.newest.

The public dataset pages confirm the titles, date coverage, investigators and package identifiers, but do not expose the variable dictionary, observation protocol, species list, individual identifiers, plot/subplot keys, sampling frequency, phenophases, or missingness. The EDI package pages were not accessible through the web retrieval route used in this audit. Therefore the dataset titles alone do not establish whether “individual” means marked individual plants repeatedly observed, a sample of individual organisms, or another observation unit; nor do they establish what the population-level records aggregate.

### What a 2012 Cedar Creek LTER proposal reports

The 2012 site proposal's BAC section reports that during the first three years (2009–2011), warming advanced all monitored phenological phases, especially flowering. It also reports that warming and plant diversity positively affected aboveground plant community biomass, and that an early-season positive diversity × warming interaction visible in weekly NDVI measurements in 2010 had dissipated by August, based on both NDVI and clipped plant mass.

A peer-reviewed paper subsequently reported the three-year phenology experiment in detail: Whittington et al. (2015), “Phenological responses of prairie plants vary among species and year in a three-year experimental warming study,” Ecosphere 6(10):208, DOI https://doi.org/10.1890/ES15-00070.1. It directly confirms that the study followed ten perennial prairie species at both individual and population scales. Tagged individual plants were observed weekly for budding, flowering onset and flowering duration; population observations estimated the percentage of individuals flowering in a marked strip each week and derived first flowering date, peak flowering date and flowering-season length. The same study measured patch-level NDVI in 2011.

The paper reports that three species (Amorpha canescens, Dalea purpurea and Andropogon gerardii) flowered five to eight days earlier under high warming. For seven species, year-to-year variation in flowering time equalled or exceeded the warming-treatment effect in a given year; responses were not consistent among years for several species, especially Liatris aspera. High warming lengthened the flowering season by 9% across species and years; duration of flowering for tagged individuals in 2010 was 16% longer under high warming than ambient. Warming increased spring NDVI but did not significantly affect senescence. The authors also note that burning date and precipitation varied among years and may contribute to interannual variation.

The primary paper adds several interpretation limits. All plots were burned in spring during each study year (dates differed among years), and the authors state they could not estimate the effect of fire because all plots were burned. They also state that their flowering analyses did not include plant diversity as a statistical term: most observations were in 16-species plots, with a smaller number in 32-species plots. Thus this paper tests warming effects on phenology, not whether increasing plant richness changes phenological responses.

There is a separate **NDVI year discrepancy** that must remain visible. The 2012 site proposal describes an early-season diversity × warming NDVI interaction in 2010 that had dissipated by August. The peer-reviewed 2015 phenology paper describes its patch-level reflectance/NDVI observations as collected in **2011**, with warming effects detected only early in that growing season for 4- and 16-species plots; it reports no significant diversity × warming interaction in those analyses. The current Cedar Creek catalogue separately lists an E249 NDVI dataset for **2012**. These may be distinct NDVI records, differing versions or inconsistent catalogue/proposal descriptions. Do not combine them or attribute all three year references to one dataset until package metadata, raw files and the proposal's original tables are checked.

This peer-reviewed paper resolves much of the earlier uncertainty about what “individual” and “population” phenology mean. These are direct observations of reproductive timing and flowering status, not measurements of successful pollination, seed set, seed viability, plant survival, lifetime reproduction or fitness. The paper's implications for pollinators and carbon cycling are plausible ecological consequences, not outcomes directly measured in the phenology study.

### E249 design documentation is not fully consistent

The current experiment page says E249 used **38** E120 plots: 14 monocultures, nine 4-species plots, nine 16-species plots and six 32-species plots. It describes a split-plot diversity × warming design with control, low and high heat subplots.

The 2012 LTER proposal instead describes an earlier/planned BAC configuration of **32** plots and warming crossed with a 40% precipitation reduction via rainout shelters. The peer-reviewed 2015 phenology paper's methods confirm that the implemented 2008–2011 warming study selected **38** plots (14 monocultures, nine 4-species, nine 16-species and six 32-species plots), each divided into three subplots: ambient control, low warming and high warming. Thus, for the published 2009–2011 phenology study, the 38-plot heat-treatment design is supported by the primary paper; the earlier proposal should be retained as a historical design/proposal description, not treated as the final implemented phenology design. The reason for the change from the 32-plot/rainfall-treatment proposal is not established here.

Crucially, the phenology observations did **not** cover all 38 plots. The paper says observations were restricted to nine 16-species plots and two 32-species plots, where target species were more represented. Up to three tagged individuals per target species were followed in each subplot of eleven plots planted with 16 or 32 species. The population-level observations were also made in the marked strips in each subplot. This narrower sampling frame must be used when considering any join to other E249 measurements. The paper also says the diversity term was not included in its phenology analyses because the study was not designed to examine diversity effects on flowering and most measurements came from 16-species plots.

Before linking phenology to other E249 temperature, rainfall, NDVI, biomass or soil variables, verify plot/subplot keys and treatment-year coverage. Do not infer that the phenology dataset represents all 38 plots or provides a balanced factorial test of plant diversity.

## 2. E284: distinguish two related microbial studies

E284's experiment page places rhizosphere microbial work in long-term E120 plant-diversity plots and describes July 2009 sampling, four target plant hosts, multiple plant-richness treatments, soil chemistry, bacterial/streptomycete sequencing and culture-based pathogen-suppression assays. Two peer-reviewed publications provide more precise but not identical sampling descriptions.

### Bakker, Bradeen & Kinkel (2013), FEMS Microbiology Ecology

“Effects of plant host species and plant community richness on streptomycete community structure,” FEMS Microbiology Ecology 83(3):596–606, DOI https://doi.org/10.1111/1574-6941.12017.

The paper reports July 2009 sampling from four host plant species across five richness treatments (1, 4, 8, 16 and 32 species). Soil cores from multiple plants of the same host species within each plot were bulked into a sample. The design yielded 60 soil samples (4 hosts × 5 richness treatments × 3 replicates). It measured soil chemistry, culturable streptomycete density and streptomycete community composition using targeted 16S rRNA gene amplicon sequencing and pyrosequencing. The paper reports approximately 230,000 partial reads, with 73,980 retained after equalizing sampling effort; 445 OTUs were identified across the analysed samples. Plant host identity and plant richness altered community structure, and physical distance among sampling points significantly influenced community similarity.

This is community composition, culturable density and soil-context evidence. It is not a longitudinal census of microbial populations, nor direct measurement of individual microbial survival, growth trajectories, reproduction or physiological condition.

### Bakker et al. (2014), Molecular Ecology

“Diffuse symbioses: roles of plant–plant, plant–microbe and microbe–microbe interactions in structuring the soil microbiome,” Molecular Ecology 23:1571–1583, DOI https://doi.org/10.1111/mec.12571.

This related study reports 48 soil samples (four plant hosts × four richness treatments × three replicates), using 1-, 4-, 8- and 16-species communities. It combines targeted Streptomyces community structure, broader bacterial community sequencing, and in-vitro Streptomyces antagonistic activity. It reports that host plant and plant richness altered coassociation networks; relationships between OTU relative abundance and antagonistic activity varied with host plant; and microbial diversity/richness relationships with biotic and abiotic soil conditions differed between bacterial communities and Streptomyces.

The 2014 paper explicitly identifies its targeted Streptomyces community-structure data as coming from Bakker et al. (2013a), and its in-vitro antagonistic-activity data as coming from Bakker et al. (2013b, “Plant monocultures produce more antagonistic soil Streptomyces communities than high-diversity plant communities,” Soil Biology and Biochemistry 65:304–312, DOI https://doi.org/10.1016/j.soilbio.2013.06.007). Its 48-sample analysis across four richness levels is consistent with using the 1-, 4-, 8- and 16-species portion of the 60-sample/five-level design in the 2013 FEMS paper, while adding broader bacterial sequencing. This is evidence of reuse of earlier data components, not an independent replication. The exact sample-ID mapping between the 48- and 60-sample descriptions was not inspected, so do not assert a precise one-to-one subset or pool the sample counts. Resolve sample IDs and treatment tables from the underlying packages before any joint analysis.

The 2014 paper also notes that the targeted Streptomyces and universal bacterial sequencing used different primer sets, so OTUs could not be matched between those two sequence datasets. Its cross-dataset integration is therefore based on community-level coassociation/network analyses and relationships with the antagonism assays, not a direct one-to-one mapping of every bacterial OTU to a Streptomyces OTU. This is an important limit when interpreting inferred microbial interaction networks.

The 2014 paper's methods define Streptomyces antagonistic activity as an in-vitro estimate of potential pathogen suppression, using colony density, inhibitory-colony proportion and inhibition-zone size against indicator organisms. These assays characterize a microbial functional trait under laboratory conditions, not pathogen suppression rates in the whole field ecosystem or the fitness of every microbial taxon.

The paper states that raw sequences are deposited under SRA accessions SRA019985 and SRR786944; aligned sequences, OTU abundance tables and processing records are archived at Dryad DOI 10.5061/dryad.2fc8m3; and Streptomyces antagonistic-activity data are in the Cedar Creek E284 catalogue. This establishes that multiple data layers are archived, but the Dryad and EDI files were not downloaded or inspected in this audit.

## 3. Cross-scale interpretation

The E249 and E284 evidence offers useful but distinct bridges:
- E249: climate treatments, individual/population phenology records, plant production, soil processes and ant community sampling.
- E284: plant-host and plant-richness context, soil chemistry, microbial community composition, culturable streptomycete density and pathogen-antagonism assays.

The measured endpoints remain non-equivalent:
- phenological timing is not survival, growth, reproduction or lifetime fitness;
- population-level phenology is not individual-level life history;
- plant biomass or NDVI is not condition of each plant or associated organism;
- microbial sequence abundance/OTUs are not direct counts of viable individuals or demographic rates;
- culturable density is a method-dependent subset, not total microbial abundance;
- in-vitro antagonism is not a whole-ecosystem process rate or a measure of microbial flourishing.

A life-centred interpretation should ask how these variables relate to organisms' survival, development, reproduction, interactions and environmental constraints, while acknowledging which outcomes are not measured. The standing LCSP safeguard remains: ecosystem functioning must be examined alongside organism- and population-level outcomes; neither substitutes for the other.

## 4. Data access and unresolved questions

Publicly established:
- E249 individual phenology package: knb-lter-cdr.575.newest, 2009–2011.
- E249 population phenology package: knb-lter-cdr.576.newest, 2009–2011.
- E249 microbial enzyme/function package: knb-lter-cdr.591.newest, 2011–2012.
- E249 ant-response package: knb-lter-cdr.600.newest, 2011.
- E284 sequence accessions SRA019985 and SRR786944; Dryad DOI 10.5061/dryad.2fc8m3; E284 culture-based antagonism record in Cedar Creek catalogue.

Not established in this audit:
- the actual variable names, raw individual IDs, sample-level dates and missingness in E249 phenology files, despite the published paper clarifying the observation protocol and derived measures;
- whether the E249 phenology records can be matched by plot/subplot/week to population phenology, treatment, NDVI, biomass and soil packages;
- whether any unreported reproductive outcomes such as seed set, seed viability, recruitment or subsequent survival were measured elsewhere; the 2015 phenology paper itself reports timing/status, not those outcomes;
- whether E249 microbial-function, soil chemistry, plant biomass, NDVI and phenology data share plot/subplot/date keys;
- whether the E284 48-sample and 60-sample studies share any individual sample identifiers or can be legitimately integrated;
- whether E284 sequence/OTU tables and antagonism data share sample IDs and treatment metadata in the archived files.

## 5. Next research steps

1. Obtain E249 package metadata and data tables for knb-lter-cdr.575.newest and .576.newest; reconcile raw columns and IDs with the published weekly tagged-individual and population-strip phenology protocol; document sample size, missingness, species, plot/subplot and dates.
2. Obtain E249 treatment tables and reconstruct the transition from the 2012 proposal's 32-plot/rainfall-treatment description to the 38-plot heat-only design confirmed in the 2015 paper; distinguish treatment chronology from actual phenology sampling.
3. Inspect E249 package .591 (microbial functions), .600 (ants), .386 (plant biomass), .623 (soil moisture), .624 (nitrate/ammonium) and associated metadata for compatible keys.
4. Obtain Dryad files for DOI 10.5061/dryad.2fc8m3 and inspect whether they share sample identifiers with E284 sequencing/antagonism records; keep the 2013 and 2014 study samples separate unless evidence demonstrates overlap.
5. If data access succeeds, build a documented variable/identifier crosswalk before statistical analysis. Do not claim integrated evidence until a reproducible join is demonstrated.

**R-09 remains Draft findings.** This note is a targeted desk audit of public pages, published methods and a site proposal. It is not raw-data reanalysis, systematic review, complete archive audit, independent specialist review or field study.
