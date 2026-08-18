# Supplementary Data Repository

## An expanded realm of anti-CRISPR-associated proteins and regulatory mechanisms

This repository contains the computational pipeline outputs, sequence alignments, predicted motifs, and protein annotations supporting the findings reported in **Nucleic Acids Research**.

---

## Overview

Many bacteriophages encode anti-CRISPR (Acr) proteins that inhibit the CRISPR-Cas immune systems. Rapid acr gene expression upon phage entry enables CRISPR-Cas neutralisation, but can impact phage fitness if unregulated. Therefore, Acr production is often controlled by distinct families of co-encoded anti-CRISPR-associated (Aca) proteins, which are usually helix-turn-helix (HTH) regulators that bind DNA within *acr–aca* operon promoters. Previously, we demonstrated that the Aca2 family additionally represses Acr production translationally by binding structured RNA motifs within the 5′ untranslated regions (UTRs) of the *acr–aca* mRNA. Here, through systematic bioinformatic analyses, we provide evidence of structured RNA motifs in the 5′ UTRs of operons encoding members of other Aca families, and that Aca1 also specifically binds its cognate RNA motif. Additionally, many Aca proteins are predicted to regulate not only their own but also adjacent operons with potential anti-defence genes. Indeed, we show that Aca14, newly identified in this study, represses two predicted anti-defence operons. Aca14 is a ribbon-helix-helix domain protein, revealing regulatory diversity beyond the canonical HTH Aca family members. Collectively, our findings expand the understanding of acr regulation in mobile genetic elements and reveal novel mechanisms by which phages fine-tune anti-defence gene expression.

---

## Directory Structure

### **Root Directory Scripts**

The root directory contains the main Python scripts used for the computational pipeline:

* **`Aca_workflow.py`**: Script used to extract the upstream regions of the *acr-aca* operons and predict motifs.


* **`Filter_motif_add_ATG.py`**: Script used to filter the motif, add start codons, and realign them.


* **`Double_CM_search.py`**: Script utilized to execute covariance model searches.



### **Aca1–Aca12 Folders**

Each folder (e.g., `Aca1/`, `Aca2/`, ..., `Aca12/`) contains:

* **`Aca[X]_operons_plus_2k.fa`**: Genomic sequences of operons encoding the respective *acr-aca* operon, extended 2 kb upstream and downstream to capture operon.


* **`DNA_motif_wAUG_[X]_0.001.align`** and **`.result`**: Alignment and search results for predicted DNA-binding motifs (E-value cutoff: 0.001).


* **`DNA_motif_wAUG_[X].sto`**: Stockholm format alignment of DNA motifs used as input for covariance model construction.


* **`DNA_RNA_wAUG_0.001.align`** and **`.result`**: Combined DNA and RNA motif alignments and CM search results.


* **`DNA_RNA_wAUG_0.001-refseq[version]-microbial.cmalignhits.sto`**: Covariance model hits from RefSeq bacterial genome searches.


* **`db_APIS_directly_regulated_IMGVR.tblout`**: Anti-Prokaryotic Immune System (dbAPIS) search results for proteins directly regulated by the Aca protein.


* **`directly_regulated_proteins_1.faa`**: Amino acid sequences of proteins predicted to be directly regulated by the respective Aca protein.


* **Aca1 and Aca2 specific files**: Phylogenetic trees (`.tree`), multiple sequence alignments (`.msa`), and RefSeq protein sequences (`.faa`).


* **`Aca[X]_workflow/` subdirectories (e.g., in Aca1)**: Detailed processing directories containing `input`, `intermediates`, and `results` folders, which hold step-by-step alignments (`.aln`, `.stk`, `.pp`) and intermediate sequence files.



### **Multi_operon Folder**

This directory contains outputs and alignments corresponding to the analysis of multiple operons:

* **`Aca[X].sto`**: Stockholm alignments for various Aca families, including Aca1-4 and Aca10-12.


* **`Operon_[ID]_Aca[X].gbk`**: Specific GenBank annotation files for individual operons (e.g., `Operon_171_Aca12.gbk`, `Operon_50631_Aca1.gbk`).


* **`all_combined.faa`**, **`all_combined.gbk`**: Aggregated sequence and annotation files spanning multiple operons.


* **`adf_al_combined.tblout`**: Combined outputs from the anti-defense finder.


* **`RHH.fna`**, **`RHH.sto`**: Nucleotide sequences and alignments related to RHH proteins.



### **RHH Folder**

Contains files related to the Ribbon-Helix-Helix (RHH) domain-containing Aca protein:

* **`All_regulating_RHH_proteins.faa`**, **`.aln`**, **`.tree`**: Amino acid sequences, alignments, and phylogenetic trees of RHH proteins.


* **`DNA_motif_wAUG_0.001.align`**, **`.result`**, **`.sto`**: DNA motif predictions for RHH-regulated operons.


* **`anti_defense_finder_RHH_regulated.tblout`**: Anti-defense genes predicted to be regulated by RHH proteins.


* **`Operon_regulated_proteins_1.faa`**: Proteins in operons regulated by RHH domain proteins.


* **`PSI_RHH.txt`**: PSI-BLAST search results for RHH homologs.


* **`MEME_Motif_long/`**: MEME Suite outputs for DNA motif visualization.

* **`protein_clusters_RHH_annotated.tsv`**: Tab-separated files containing protein clustering data and their corresponding annotations for the RHH-regulated anti-defense candidates.



### **Anti_defense_candidates Folder**

Contains aggregated data for anti-defense protein candidates regulated by Aca1–Aca12:

* **`anti_defense_finder_Aca1_Aca12.txt`**: Anti-defense gene predictions for Aca1–Aca12 operons from DefenseFinder with Anti-Defense modul.


* **`Operon_regulated_proteins_Aca1_to_12.faa`**: All proteins encoded in operons predicted to be regulated by Aca1–Aca12.


* **`.clstr`**: CD-HIT clustering results at 99% identity.


* **`_first.cdd`**, **`_second.cdd`**: Conserved Domain Database (CDD) annotations for clustered proteins.


* **`woAca/` subfolder**: Contains outputs analyzing candidates without Aca, including `adf_wo_aca.tblout`, `db_APIS_wo_Aca.tblout`, and related BLAST/CDD annotation files (`Operon_regulated_proteins_Aca1_to_12_1_wo_Aca.*`).

* **`protein_clusters_Aca1_12_annotated.tsv`**: Tab-separated files containing protein clustering data and their corresponding annotations for the Aca1-Aca12-regulated anti-defense candidates.

### **MEME_motifs Folder**

Contains high-confidence DNA motif sequences and MEME Suite outputs for visualization:

* **`high_confidence_motif_Aca[X].fa`**: FASTA sequences of high-confidence DNA motifs for each Aca protein.


* **`MEME_Aca[X]/`**: MEME output directories including:


* **`logo1.eps`**, **`logo_rc1.eps`**: Sequence logos of DNA motifs (forward and reverse complement).


* **`meme.html`**, **`meme.txt`**, **`meme.xml`**: MEME result files.





### **Operons_Aca1-10, Operons_Aca11, Operons_Aca12 Folders**

Operon prediction and annotation outputs:

* **`annotation_selected.gff`**: Annotated operons selected for analysis.


* **`input.genome.op.*`**: Operon clustering, flanking sequences, and gene predictions.


* **`PROKKA_[date]/`**: PROKKA annotation outputs (`.gbk`, `.gff`, `.faa`, etc.) for operons.


* **`db_APIS.tblout`**: dbAPIS search results for Acr and anti-defense proteins.


* **`input.genome.op.bed`**: Links the Operon numbers to the IMG/VR contig ID.



---

## File Formats

* **`.fa` / `.fasta` / `.faa` / `.fna` / `.ffn**`: FASTA nucleotide or amino acid sequences.


* **`.sto`**: Stockholm format multiple sequence alignment.


* **`.align` / `.result**`: Infernal CM alignment and search outputs.


* **`.tblout`**: HMMER or Infernal tabular output.


* **`.gff`**: General Feature Format (genome annotations).


* **`.gbk`**: GenBank format (annotated genomes).


* **`.tree`**: Newick format phylogenetic trees.


* **`.eps`**: Encapsulated PostScript vector graphics (sequence logos).


* **`.aln` / `.stk` / `.pp**`: Alignments and posterior probability intermediate files used during workflow analysis.



---

## Usage

### Reproducing DNA/RNA Motif Discovery

1. Use **Aca_workflow.py** to extract the upstream regions of the *acr-aca* operons (`Aca[X]_operons_plus_2k.fa`) and predict motifs via CMfinder.


2. After curating the motifs, use **Filter_motif_add_ATG.py** to filter the motif, add start codon and DNA motif and realign them via LocaRNA.


3. Build covariance models (CMs) from Stockholm alignments (`.sto` files).


4. Search genomes with Infernal's `cmsearch` using CM files and E-value cutoff 0.001 (Both steps can be done via **Double_CM_search.py**).



### Visualizing DNA Motifs

Navigate to `MEME_motifs/MEME_Aca[X]/` and open `meme.html` to view sequence logos and motif statistics.

### Anti-Defense Gene Annotation

Use HMMER with dbAPIS HMMs or AntiDefenseFinder to scan proteins in `.faa` files for anti-defense functions.

---

## Key Tools and Databases

* **CMfinder**: RNA motif discovery


* **LocaRNA 2.0**: Local RNA alignment


* **Infernal**: Covariance model search


* **MEME Suite**: DNA motif visualization


* **PROKKA**: Genome annotation


* **HMMER**: Protein domain search


* **dbAPIS**: Anti-Prokaryotic Immune System Database


* **IMG/VR**: Integrated Microbial Genomes & Virome database


* **RefSeq**: NCBI Reference Sequence Database


* **DefenseFinder**: HMM models used to annotate defense and anti-defense systems



---

## Citation

If you use these data, please cite:

**Feussner et al. (2025).** Dual regulation of anti-CRISPR proteins: DNA and RNA binding by Aca regulators. (In review).

---

## Contact

For questions or issues, please contact the corresponding authors or open an issue in this repository.

---

## License

This dataset is released under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.
