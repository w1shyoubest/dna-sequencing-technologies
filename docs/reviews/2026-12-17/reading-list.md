# Reading list: Illumina, AVITI and Nanopore sequencers and flow cells

Compiled 2026-12-17 for the pages in `2nd-generation/` and `3rd-generation/nanopore/`.

How each entry was checked:
- **metadata**: authors, year, title, journal and DOI confirmed through Crossref. The full text was not read for this list.
- **opened**: the page or PDF was opened and read during the fact check of 2026-12-17.

Open access is marked only where it was seen.

## Illumina

| Reference | Journal or publisher | DOI or URL | Checked | Read it for |
|---|---|---|---|---|
| Bentley et al. (2008) Accurate whole human genome sequencing using reversible terminator chemistry | Nature | [10.1038/nature07517](https://doi.org/10.1038/nature07517) | metadata | The founding paper: reversible terminators, bridge amplification, cluster imaging. Check "about 35 rounds, about 1000 copies" against its methods |
| Goodwin, McPherson & McCombie (2016) Coming of age: ten years of next-generation sequencing technologies | Nat Rev Genet | [10.1038/nrg.2016.49](https://doi.org/10.1038/nrg.2016.49) | metadata | Review of all platforms; patterned against non-patterned flow cells |
| Sinha et al. (2017) Index switching causes "spreading-of-signal" among multiplexed samples in Illumina HiSeq 4000 DNA sequencing | bioRxiv (preprint) | [10.1101/125724](https://doi.org/10.1101/125724) | metadata; open | Index hopping on exclusion amplification flow cells |
| Costello et al. (2018) Characterization and remediation of sample index swaps by non-redundant dual indexing on massively parallel sequencing platforms | BMC Genomics | [10.1186/s12864-018-4703-0](https://doi.org/10.1186/s12864-018-4703-0) | metadata; open | Why unique dual indexes; index reads |
| Illumina, 2-Channel SBS Technology | Illumina web page | <https://www.illumina.com/science/technology/next-generation-sequencing/sequencing-technology/2-channel-sbs.html> | title and search summary only | Two dyes for four bases; G called from no signal |

## Element AVITI

| Reference | Journal or publisher | DOI or URL | Checked | Read it for |
|---|---|---|---|---|
| Arslan et al. (2023, print 2024) Sequencing by avidity enables high accuracy with low reagent consumption | Nat Biotechnol 42, 132 | [10.1038/s41587-023-01750-7](https://doi.org/10.1038/s41587-023-01750-7); open copy <https://pmc.ncbi.nlm.nih.gov/articles/PMC10791576/> | opened (PMC; the last part was not read) | The founding paper: avidites, polonies by rolling circle amplification, the Q30/Q40 figures on the reference card (one representative 2 x 150 HG002 run) |
| Liu et al. (2024) Utility analyses of AVITI sequencing chemistry | BMC Genomics | [10.1186/s12864-024-10686-4](https://doi.org/10.1186/s12864-024-10686-4) | metadata; open | Independent test (against NextSeq 550, by the search summary) |
| Höjer et al. (2025) Whole genome sequencing with AVITI and NovaSeq X Plus reveals comparable performance with contextual biases | bioRxiv (preprint, not peer reviewed) | [10.1101/2025.10.10.681584](https://doi.org/10.1101/2025.10.10.681584) | metadata; open | Direct comparison with NovaSeq X Plus |
| Drmanac et al. (2010) Human Genome Sequencing Using Unchained Base Reads on Self-Assembling DNA Nanoarrays | Science | [10.1126/science.1181498](https://doi.org/10.1126/science.1181498) | metadata | Background: DNA nanoballs made by rolling circle amplification |
| Element Biosciences, Cloudbreak chemistry | Element web page | <https://www.elementbiosciences.com/products/cloudbreak> | opened | Freestyle: linear library loaded, circularized on the flow cell; outputs per kit |
| Element Biosciences, AVITI24 specification sheet LT-00035 Rev G | Element PDF | no stable link recorded | opened | Reads and Gb per flow cell, about 38 h for 2 x 150, instrument size |

## Oxford Nanopore

| Reference | Journal or publisher | DOI or URL | Checked | Read it for |
|---|---|---|---|---|
| Deamer, Akeson & Branton (2016) Three decades of nanopore sequencing | Nat Biotechnol | [10.1038/nbt.3423](https://doi.org/10.1038/nbt.3423) | metadata | History and mechanism |
| Jain et al. (2016) The Oxford Nanopore MinION: delivery of nanopore sequencing to the genomics community | Genome Biol | [10.1186/s13059-016-1103-0](https://doi.org/10.1186/s13059-016-1103-0) | metadata; open | The MinION and its flow cell |
| Wang et al. (2021) Nanopore sequencing technology, bioinformatics and applications | Nat Biotechnol | [10.1038/s41587-021-01108-x](https://doi.org/10.1038/s41587-021-01108-x) | metadata | Current review |
| Van der Verren et al. (2020) A dual-constriction biological nanopore resolves homonucleotide sequences with high fidelity | Nat Biotechnol | [10.1038/s41587-020-0570-8](https://doi.org/10.1038/s41587-020-0570-8) | metadata | The CsgG-CsgF pore behind R10 |
| Oxford Nanopore, Flow cell check | ONT document | <https://nanoporetech.com/document/flow-cell-check> | opened | What the check does; minimum pores: MinION/GridION 800, Flongle 50, PromethION 5000 |
| Oxford Nanopore, Flow cell warranty and storage | ONT support page | <https://nanoporetech.com/support/customer-support/warranty-and-storage/flow-cell-warranty-and-storage> | opened | Storage at 2-8 °C, warranty periods, report within two business days, check before the first run |
| Oxford Nanopore, Ligation sequencing gDNA (SQK-LSK114) | ONT protocol | <https://nanoporetech.com/document/genomic-dna-by-ligation-sqk-lsk114> | opened | Priming mix, volumes, the 5 minute wait, loading through SpotON |
| Oxford Nanopore, Flow Cell Wash Kit (EXP-WSH004), WFC_9120_v1_revS | ONT protocol | <https://nanoporetech.com/document/flow-cell-wash-kit-exp-wsh004> | opened | Wash mix, the 5 minute and 1 hour steps, storage buffer |
| Oxford Nanopore, Hardware | ONT document | <https://nanoporetech.com/document/hardware> | opened | 2048 wells, 512 channels, 4 wells per channel |

The Nanopore flow cell page also carries its own nine references in the pore close-up (1996 to 2020); those were not rechecked here.

## Looked for, not confirmed

- A primary paper on exclusion amplification and patterned flow cells.
- A paper on poly-G artefacts in two-channel data.
- Element documentation on polony generation.
- Papers on pore blocking, flow cell life or the nuclease flush.
- "Accurate human genome analysis with element avidity sequencing" (BMC Bioinformatics 2025): seen in search results only.
