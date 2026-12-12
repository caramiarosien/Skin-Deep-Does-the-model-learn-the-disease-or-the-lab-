# Roadmap

Planned at 10 to 15 hours per week. Each step ends with a commit and a short note in this file.

| Dates | Step | Goal | Done when |
| --- | --- | --- | --- |
| 16.12. – 23.12.2026 | 1. Data | Download the three RNA-seq studies, load counts and sample descriptions | `notebooks/01_data.ipynb` shows a sample table that matches [data.md](data.md) |
| 28.12.2026 – 10.01.2027 | 2. Baseline | log-CPM normalisation; logistic regression psoriasis vs atopic dermatitis; test on an unseen study | `02_baseline`: cross-study performance reported |
| 11.01. – 24.01.2027 | 3. The trap | Confounded training design; predict healthy donors from both studies | Figure 1 |
| 25.01. – 07.02.2027 | 4. Robustness | Repeat Figure 1 on uniformly reprocessed data | Decision: effect holds, or it is mostly preprocessing (then the project changes direction) |
| 31.01.2027 | Milestone | README with question, data and Figure 1 | Someone outside the field understands it in two minutes |
| 08.02. – 21.02.2027 | 5. Dose and fix | Confounding 0 / 50 / 100 %, 20 repetitions, test on a third study; reference to own non-lesional skin | Figure 2 |
| 22.02. – 07.03.2027 | 6. Drug targets | Verify the [target list](drug-targets.md) with sources; compare expression and model weights | Figure 3 and target table |
| 08.03. – 21.03.2027 | 7. Write-up | Short report in the README, limitations, clean code, one-command reproduction, feedback from a researcher | Repository complete |

## Progress

- 12.12.2026: repository set up (README, data notes, roadmap, drug target list).
- 12.12.2026: step 1 done (code by Claude). Sample table reproduces the reference counts; saved as `data/processed/samples.csv`.
