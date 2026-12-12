# Data

All data are public in NCBI GEO. Raw files go into `data/raw/` and are not tracked by git.

## Datasets used

| Study | Content | Lesional psoriasis | Lesional atopic dermatitis | Other samples |
| --- | --- | --- | --- | --- |
| [GSE121212](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE121212) | RNA-seq, 147 samples | 28 | 21 | 27 + 27 non-lesional (psoriasis, AD), 6 chronic AD lesions, **38 healthy donors** |
| [GSE154200](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE154200) | RNA-seq, 376 annotated samples | 90 | 48 | 88 + 46 non-lesional, 52 + 52 nummular eczema (lesional, non-lesional); no healthy donors |
| [GSE306437](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306437) | RNA-seq, 118 samples | 22 (week 1) | 16 (week 1) | 22 + 15 non-lesional (week 1), 43 samples from week 12 |

These counts are the reference for step 1: your own sample table should reproduce them.

## Download

Count matrices (supplementary files):

```
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE121nnn/GSE121212/suppl/GSE121212_readcount.txt.gz
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE154nnn/GSE154200/suppl/GSE154200_countMat.txt.gz
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306437/suppl/GSE306437_raw_counts.csv.gz
```

Sample descriptions (series matrix files):

```
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE121nnn/GSE121212/matrix/GSE121212_series_matrix.txt.gz
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE154nnn/GSE154200/matrix/GSE154200_series_matrix.txt.gz
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306437/matrix/GSE306437_series_matrix.txt.gz
```

## Known pitfalls

- **GSE121212:** the sample names in the count matrix (for example `AD_004_lesional`, `CTRL_...`) already contain diagnosis and skin type. The count matrix has gene symbols as row names.
- **GSE154200:** the count matrix contains 564 columns, but only 376 samples are described in GEO. Use only the described ones (matched by sample title such as `MUC2676`). Lesional versus non-lesional is stored in `!Sample_source_name_ch1`, not in the characteristics lines. The study also records its own internal `batch id` (1 to 7).
- **GSE306437:** genes are Entrez IDs, not symbols, so they need a mapping before genes can be compared across studies. Columns are library names; the link to GEO samples is the "Library name" in the sample description. Lesional status and visit (week 1 or week 12) are separate characteristics. Use week 1 only. Non-lesional samples are titled `PL` (for example `101V1PL`). Two people have two lesional and two non-lesional samples at week 1 (titles ending in 1 and 2), so the 22 psoriasis lesions come from 21 people and the 16 atopic dermatitis lesions from 15.
- **Gene overlap:** not every gene is measured in every study (CCL27 is missing in GSE121212). Use genes present in all three.

## Possible later additions

- Microarray studies with both diseases: GSE153007 (Agilent), GSE182740 (Affymetrix).
- Uniformly reprocessed data for the robustness check: ARCHS4 or recount3 (check which of the studies are included).
- A harmonised collection of 39 skin datasets: Federico et al. 2020, *Sci Data* 7:343, [Zenodo](https://doi.org/10.5281/zenodo.4009497).
