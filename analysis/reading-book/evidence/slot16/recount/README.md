# Does the whole visible group help?

The [independent recount](../../../../../analysis/reading-book/evidence/slot16/recount/check.py) reproduces every field of [71,574 attachment questions](../../../../../analysis/reading-book/evidence/slot16/cuts.tsv) and [32,550 recovery trials](../../../../../analysis/reading-book/evidence/slot16/answers.tsv). It rebuilds the segments from [edition 15](../../../../../analysis/reading-book/readings.js), preserving variants and expanded G13 within one physical site. It uses no prediction code from the original experiment. Run `python3 -B ./analysis/reading-book/evidence/slot16/recount/check.py`.

**One visible site suffices to beat the whole visible group.** This exploratory control keeps the hidden candidates, width tolerance and scoring rule fixed. When hiding the right side, let V be the final site on the visible left and X the movable site. In the joint score replace the counts of the entire visible group with counts of all training groups ending in V X or V respectively. Mirror this with initial sites for leftward recovery. Both counts retain the half-count adjustment. The control still learns from proposed training cuts.

| [Recovery credits](../../../../../analysis/reading-book/evidence/slot16/recount/controls.tsv) | Trials | Frequency | Whole visible group | One visible site |
|---|---:|---:|---:|---:|
| Development | 26,598 | 2,294 | 3,731.03 | 4,146.08 |
| Reserve | 5,824 | 535 | 922.88 | 993.91 |
| Reserve, one trial per physical span | 4,941 | 462 | 852.38 | 922.41 |
| Reserve, identical candidate lists | 3,787 | 463 | 629.25 | 649.50 |
| Three test faces | 128 | 16 | 16 | 16 |

Ties split credit. On reserve the whole group wins on two scans and loses on 14, with ten ties. [Changed scores by ink number](../../../../../analysis/reading-book/evidence/slot16/recount/different.tsv) include both directions. The original `equal` subset requires two common candidates but ranks the union. The identical-list control reranks only the intersection, counting unavailable answers as misses. With both hidden ends supplied and at least two candidates under each division, reserve joint scores 537.33 out of 1,067 against 536.67 by frequency and 536.33 for one visible site.

**Limits.** No held leaf entered its own counts. The [plan](../../../../../analysis/reading-book/evidence/slot16/plan.md) selects questions using measured gaps, supplies the concealed length and width, and brackets one known wide gap. Only the oracle uses its side directly. The retrospective `both` subset depends on the hidden answer. Even the neighbours comparison uses a vocabulary selected by gaps. Of 128 strip trials, 53 repeat [earlier masks](../../../../../analysis/reading-book/evidence/unused16/masks.tsv) exactly. Only four avoid all sites masked earlier. The experiment helps prioritize likely sign sequences at edges. It gives no independent warrant for a complete word, sentence or meaning.
