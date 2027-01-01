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

This is useful evidence that E249 collected phenology observations in a climate-manipulation context and that phenological timing and production responses changed over the growing season. However, the proposal describes key results partly as “in preparation” at the time. It is a site-level proposal/report, not a substitute for the underlying dataset or a full peer-reviewed analysis of phenology. The reported advancement of phenophases is not itself evidence of improved organism condition or fitness. Earlier flowering can have different consequences depending on frost exposure, pollination synchrony, water availability, seed development and life history; these downstream outcomes need direct measurement rather than assumption.

### E249 design documentation is not fully consistent

The current experiment page says E249 used **38** E120 plots: 14 monocultures, nine 4-species plots, nine 16-species plots and six 32-species plots. It describes a split-plot diversity × warming design with control, low and high heat subplots.

The 2012 LTER proposal instead describes BAC as using **32** plots, with a different description of treatment structure: warming crossed with a 40% precipitation reduction via rainout shelters, and it reports early experimental years. These documents may describe different phases or revisions of the BAC design, or may contain inconsistent summaries. They must not be merged into one assumed fixed design. The precise chronology of plot selection and treatment changes needs the original treatment tables and dataset metadata.

This matters for interpretation: the 2009–2011 phenology records may have been collected under a treatment configuration that differs from the current summary page. Before linking phenology to temperature, rainfall, NDVI, biomass or soil variables, reconstruct the treatment history by plot, subplot and year.

## 2. E284: distinguish two related microbial studies

E284's experiment page places rhizosphere microbial work in long-term E120 plant-diversity plots and describes July 2009 sampling, four target plant hosts, multiple plant-richness treatments, soil chemistry, bacterial/streptomycete sequencing and culture-based pathogen-suppression assays. Two peer-reviewed publications provide more precise but not identical sampling descriptions.

### Bakker, Bradeen & Kinkel (2013), FEMS Microbiology Ecology

“Effects of plant host species and plant community richness on streptomycete community structure,” FEMS Microbiology Ecology 83(3):596–606, DOI https://doi.org/10.1111/1574-6941.12017.

The paper reports July 2009 sampling from four host plant species across five richness treatments (1, 4, 8, 16 and 32 species). Soil cores from multiple plants of the same host species within each plot were bulked into a sample. The design yielded 60 soil samples (4 hosts × 5 richness treatments × 3 replicates). It measured soil chemistry, culturable streptomycete density and streptomycete community composition using targeted 16S rRNA gene amplicon sequencing and pyrosequencing. The paper reports approximately 230,000 partial reads, with 73,980 retained after equalizing sampling effort; 445 OTUs were identified across the analysed samples. Plant host identity and plant richness altered community structure, and physical distance among sampling points significantly influenced community similarity.

This is community composition, culturable density and soil-context evidence. It is not a longitudinal census of microbial populations, nor direct measurement of individual microbial survival, growth trajectories, reproduction or physiological condition.

### Bakker et al. (2014), Molecular Ecology

“Diffuse symbioses: roles of plant–plant, plant–microbe and microbe–microbe interactions in structuring the soil microbiome,” Molecular Ecology 23:1571–1583, DOI https://doi.org/10.1111/mec.12571.

This related study reports 48 soil samples (four plant hosts × four richness treatments × three replicates), using 1-, 4-, 8- and 16-species communities. It combines targeted Streptomyces community structure, broader bacterial community sequencing, and in-vitro Streptomyces antagonistic activity. It reports that host plant and plant richness altered coassociation networks; relationships between OTU relative abundance and antagonistic activity varied with host plant; and microbial diversity/richness relationships with biotic and abiotic soil conditions differed between bacterial communities and Streptomyces.

The 48-sample design differs from the 60-sample, five-richness design in the 2013 FEMS paper. Although both concern E284-related rhizosphere work in the E120 experimental setting, do not assume they are the same sample set or directly pool their observations. Resolve sample IDs, treatment tables, and collection details from the underlying packages before any joint analysis.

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
- the actual variable names, observation units, sampling dates, species lists and individual IDs in E249 phenology files;
- whether individual phenology observations can be matched to population phenology records or E249 treatment/plot/subplot keys;
- whether the E249 phenology records include reproductive output, seed set, survival, or only timing of phenophases;
- whether E249 microbial-function, soil chemistry, plant biomass, NDVI and phenology data share plot/subplot/date keys;
- whether the E284 48-sample and 60-sample studies share any individual sample identifiers or can be legitimately integrated;
- whether E284 sequence/OTU tables and antagonism data share sample IDs and treatment metadata in the archived files.

## 5. Next research steps

1. Obtain the E249 package metadata and data tables for knb-lter-cdr.575.newest and .576.newest; document variable definitions, units, observation unit, taxonomic scope, dates, sample size, plot/subplot identifiers and missingness.
2. Obtain E249 treatment tables and reconstruct treatment changes from 2009 to 2015, resolving the 32-versus-38 plot discrepancy and precipitation-treatment description.
3. Inspect E249 package .591 (microbial functions), .600 (ants), .386 (plant biomass), .623 (soil moisture), .624 (nitrate/ammonium) and associated metadata for compatible keys.
4. Obtain Dryad files for DOI 10.5061/dryad.2fc8m3 and inspect whether they share sample identifiers with E284 sequencing/antagonism records; keep the 2013 and 2014 study samples separate unless evidence demonstrates overlap.
5. If data access succeeds, build a documented variable/identifier crosswalk before statistical analysis. Do not claim integrated evidence until a reproducible join is demonstrated.

**R-09 remains Draft findings.** This note is a targeted desk audit of public pages, published methods and a site proposal. It is not raw-data reanalysis, systematic review, complete archive audit, independent specialist review or field study.
