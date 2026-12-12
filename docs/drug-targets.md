# Drug targets: starting list

**Status: unverified.** This list was compiled from general knowledge as a starting point. In step 6 every row gets a source (EMA product information or Open Targets), and rows without a source are removed.

| Disease | Target | Gene | Example drugs |
| --- | --- | --- | --- |
| Psoriasis | IL-17A | IL17A | secukinumab, ixekizumab |
| Psoriasis | IL-17 receptor A | IL17RA | brodalumab |
| Psoriasis | IL-23 (p19) | IL23A | guselkumab, risankizumab, tildrakizumab |
| Psoriasis | IL-12/IL-23 (p40) | IL12B | ustekinumab |
| Psoriasis | TNF | TNF | adalimumab, etanercept |
| Psoriasis | PDE4 | PDE4B (among others) | apremilast |
| Psoriasis | TYK2 | TYK2 | deucravacitinib |
| Atopic dermatitis | IL-4 receptor alpha | IL4R | dupilumab |
| Atopic dermatitis | IL-13 | IL13 | tralokinumab, lebrikizumab |
| Atopic dermatitis | IL-31 receptor A | IL31RA | nemolizumab |
| Atopic dermatitis | JAK1 | JAK1 | upadacitinib, abrocitinib |

## Questions for step 6

1. Are the target genes expressed differently in lesional psoriasis and atopic dermatitis skin?
2. Which of them does an honestly trained model weight strongly?
3. Does a confounded model weight them less, and what does it rely on instead?

A drug target does not have to be the gene with the largest expression difference. A drug can block a protein that is present in similar amounts in both diseases.
