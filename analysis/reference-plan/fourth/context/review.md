# Independent check of the prediction scores

24 December 2026 UTC · [Plan](plan.md) · [Scores](scores.tsv) · [Recount and checks](review.py)

**I would use a successful prediction as a location to inspect. The results do not justify filling in missing text.** The count of 61 against 48 is correct. The two-position and longer subsets are selected by the actual hidden length, which the predictor did not receive. On the full set of 252 answered questions, the difference is 66 against 58. These questions reuse 228 starts. For example, [f106v ink 190002026](index-strict.tsv#L211) contributes two wins against the opening alone at the same place. [Local photograph](../../../../images/190_106v_1006261.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006261), x1493–1663 y253–357.

| Recount on the recorded divisions | Questions | Neighbours | Opening alone |
|---|---:|---:|---:|
| Two positions, G1 G87 retained | 33 | 13 | 0 |
| Two positions, all other openings | 105 | 48 | 48 |
| Longer, G1 G87 retained | 53 | 4 | 9 |
| Longer, all other openings | 61 | 1 | 1 |
| Both lengths, shared by strict and pooled tests, retaining assignments | 217 | 58 | 52 |
| Same 217, pooling variants | 217 | 66 | 67 |

* On these 33 short questions the opening alone always chose **three positions**, ensuring zero hits after filtering by the actual length. All 13 wins involved a whole G13, which itself contains several strokes. Removing two-position guesses containing G13 leaves 48 against 48 on 114. This is a diagnostic after seeing the results.
* The flag called independent means it is possible to pick a winning example on a different block for each side. The two sets of supporting blocks can still overlap. Requiring no overlap at all between the winning blocks gives 31 against 26 on 131. Related writing can still occur across blocks.
* The [matched comparison](review.py) holds the three groups and retained length fixed between the recorded and pooled versions. Pooling can change both which examples train a prediction and how easy it is to score a hit. It does not isolate a causal effect of a specific variant.

For a real success against the index, [f80r, 145002018–021](index-strict.tsv#L94), x920–1090 y558–660, [local](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218), the neighbours predicted paired shafts and the one-slant G13. But the [earlier readers](../../../reading-book/evidence/cloze/README.md#three-parallel-passages) preferred an open cup and two free slants, while allowing a broken arch. For a miss, the same prediction after the same two positions on [f82v, 150005020–024](index-strict.tsv#L120), x1552–1698 y835–917, [local](../../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223), conflicts with the indexed G57 and G54 after the shafts. Compare [the first reader](../readers/82va.md) and [the second](../readers/82vb.md). These are checks of existing records. No new visual judgment, identification or expansion follows.

Run `python3 analysis/reference-plan/fourth/context/review.py` from the project root after [the main calculation](test.py). The review rescored saved agreements and compared the winning sets of ink numbers by the same definition of an overlapping block. It did not rebuild the training counts.
