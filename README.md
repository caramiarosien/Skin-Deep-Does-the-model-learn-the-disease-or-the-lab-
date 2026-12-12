# Skin Deep: Does the model learn the disease or the lab?

Psoriasis and atopic dermatitis (eczema) both cause inflamed skin, but they are driven by different immune pathways and are treated with different drugs. Gene expression in skin biopsies separates them well, and published classifiers report accuracies above 95 %.

This project asks a more uncomfortable question: **when such a model is trained on public data, does it learn the disease, or does it learn which study (lab, protocol, sequencing run) a sample came from?**

**Status:** started December 2026. Nothing is implemented yet; see the [roadmap](docs/roadmap.md).

## Why this can go wrong

In public data, the samples of one disease often come from one study and the samples of the other disease from another. Every lab processes and measures samples slightly differently (a *batch effect*). If disease and study coincide (*confounding*), a model can reach a perfect score by recognising the study and still be useless on new data.

## Approach

1. **Baseline.** Train a simple classifier (logistic regression) to separate lesional psoriasis from lesional atopic dermatitis, then test it on a study it has never seen.
2. **The trap.** Train on a confounded design (psoriasis only from study A, atopic dermatitis only from study B). Then show the model **healthy donors** from both studies. A model that has learned the study will call healthy people from study A "psoriasis".
3. **Dose and fix.** Vary the degree of confounding (0 %, 50 %, 100 %) and measure performance on a third study. Test a fix: express each sample relative to the non-lesional skin of its own study.
4. **Robustness check.** Repeat the key result on uniformly reprocessed data, to rule out that the effect only comes from different preprocessing pipelines.
5. **Drug targets.** Approved drugs act on different targets in the two diseases (for example IL-17 and IL-23 in psoriasis, IL-13 and IL-31 receptor in atopic dermatitis). Does an honestly trained model rely on these genes, and does a confounded model rely on something else?

## Data

Public RNA-seq data from NCBI GEO: [GSE121212](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE121212), [GSE154200](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE154200), [GSE306437](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306437). Sample counts, download links and known pitfalls: [docs/data.md](docs/data.md). Raw data are not stored in this repository.

## Related work

- Inkeles et al. 2014, *J Invest Dermatol*: classifier for 16 skin conditions with study-separated cross-validation.
- Garzorz-Stark et al. 2016, *Exp Dermatol*: two-gene classifier (NOS2, CCL27) for psoriasis versus eczema.
- Reimann et al. 2020, *Acta Derm Venereol*: four-gene classifier on 493 public samples.

Batch effects that coincide with the biological variable are a well-known problem in genomics. This project does not claim a new method; it tests how strongly the problem affects this specific disease pair and how a simple check with healthy donors exposes it.

## Repository layout

```
data/        raw and processed data (not tracked by git)
notebooks/   analysis notebooks, numbered by step
src/         reusable functions
figures/     final figures
docs/        roadmap, data notes, drug target list
```

## Use of AI

The project idea, the roadmap and this README were developed with the help of Claude (Anthropic). Before the project started, an AI-written feasibility check confirmed that the public data are suitable; that code is not part of this repository.

Code written by Claude is committed under the author name "Claude (AI assistant)" and says so at the top of the file. Code I write myself is committed under my name.

| Step | Code written by |
| --- | --- |
| 1. Data loading (`src/data.py`, `notebooks/01_data.ipynb`) | Claude |

## Author

Cara Rosien, B.Sc. Biological Sciences (University of Konstanz).
