# Independent check of whole-group prediction

The model cannot reliably restore these hidden groups. A plausible competing explanation is that adjacent signs constrain one another within a group, so moving a cut inside it gives the model more clues. This does not decide which gaps separate words.

[Recount](../../../../../analysis/reading-book/evidence/hidden/audit/check.py) reads [edition 12](../../../../../analysis/reading-book/readings.js) at SHA-256 `441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4`. I checked the [frozen files](../../../../../analysis/reading-book/evidence/hidden/frozen.sha256) and reproduced 432 interval predictions for 448 sites, 15 turns, 148,224 prediction rows and 83,738 swap scores across all settings. G13 expands within a single physical site. Exact hits require all base forms and part counts, with tip variants pooled. These tests judge agreement with the book. I did no photographic review.

## Exact recovery at gaps of 20–150 px

| Test | Fully assigned | Seen in training | Mode | Outer pair | Three per side |
|---|---:|---:|---:|---:|---:|
| Six bands | 11,022 | 7,227 | 235 | 243 | 219 |
| Earlier reserve | 2,182 | 1,550 | 32 | 56 | 50 |
| [16 selected rows](../../../../../analysis/reading-book/evidence/hidden/new-prediction.tsv) | 45 | 28 | 0 | 0 | 0 |

The [earlier table](../../../../../analysis/reading-book/evidence/hidden/prediction.tsv) retains 419 incomplete interiors excluded from the counts above. In the file, `available` means fully assigned and `known` means seen in training. In the new rows the three-site model got 5 beginnings and 24 endings right. The earlier reserve gives the strongest counterexample to a blanket failure of context. Even there the outer pair beat the longer flanks.

[Controls](../../../../../analysis/reading-book/evidence/hidden/audit/control.py) match the same original cut pairs in all three positions. On 12,334 shared earlier examples, three-site flanks recovered 244 at the original cuts, 492 one site left and 542 one site right. On the 44 shared new examples the counts were 0, 0 and 1. Removing immediate repeated strings from the original earlier cases left 233 hits against 245 by the mode in 12,738 attempts.

Of 8,880 earlier [wide swaps](../../../../../analysis/reading-book/evidence/hidden/swap.tsv), 103 expose one target in the other's flanks. After excluding these and requiring both answers in training, the score was 2,598 wins, 2,309 losses and 895 ties. Half credit gives 52.5% pooled, but equal weighting of the 135 scans gives 49.4%. Requiring separate rows, matching endpoint variants, segment third and expanded length, and excluding repeats gave 871 wins, 812 losses and 329 ties across 106 scans. The 2,012 comparisons reuse 2,172 targets. [New swaps](../../../../../analysis/reading-book/evidence/hidden/new-swap.tsv) had two wins, two losses and five ties. None met every restriction.

## Room and restarts

The 74 new mixed masks reuse the 45 single groups and add 29 double groups. Only one double appeared in training. Room alone predicted an internal cut with mean squared error 0.07432, rising to 0.08862 with flanks. A [further check](../../../../../analysis/reading-book/evidence/hidden/audit/sensitivity.py) excluded interruptions over 150 px, matched horizontal thirds from the outer boxes and kept G3 variants. Error still rose from 0.07419 to 0.07500 on the new masks and from 0.09577 to 0.10093 on 22,805 earlier masks. The two settings score the same masks and must not be added.

The [turn fit](../../../../../analysis/reading-book/evidence/hidden/predict.py) includes scan 139 rows 24→25 and 44→45 although both successors are detached. Removing them changed no combined score's sign. Only 12 of [15 turns](../../../../../analysis/reading-book/evidence/hidden/turns.tsv) stay inside the selected rows. All 15 have the same continuation label in the earlier layout, so they cannot measure restart sensitivity against that layout.

Run each linked Python script with `python3 -B`. No publication files are written.
