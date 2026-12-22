# Does an earlier line recover a hidden group?

An exact copy can restore a missed group on f78v. The preceding row offers almost no net advantage across the reused reserve with the book's cuts. Supplying the first site helps the G1 comparison, but exchanging an arbitrary initial site works about as well. Keep these matches as possible readings for inspection. This test supplies no independent reason to insert a space or end a sentence.

## One success and its limits

In [f78v, scan 142](../../../../../images/142_78v_1006215.tif) ([Yale colour original](https://collections.library.yale.edu/download/tiff/1006215), [source record](../../../../../analysis/reading-book/evidence/carry17/sources.tsv)), the book assigns identical groups to 142007010–014 at (1370,714)–(1522,782) and 142008007–011 at (1215,787)–(1365,872). The latter is missed with flanks alone and recovered by looking one row back. The next row has a match after removing initial G1 at 142009034–039, (2144,784)–(2332,887). These are book assignments, not fresh visual identifications. The [six previously selected misses](../../../../../analysis/reading-book/evidence/carry17/near/f78v.tsv) yield just that one recovery by literal match to the previous row. Three previous rows recover it plus 142013011 and 142018008. Rows four through six back also recover 142008007 and 142018008. The next three rows recover 142008007 and 142013011. Local repetition alone does not establish a dependency on the nearest line.

## Complete masks

Each value after availability is credit for the first guess, divided among ties. Missing candidates score zero. Every rule uses the same candidate set. The previous row must contain an eligible internal group. The pixel comparison uses gaps of at least 15 px, so its targets differ from the book's.

| Cuts and panel | Targets | Available | Flanks | Literal | Literal or G1 | G1 alone | G87 alone | G1 then G87 | Swap first | Add or drop first |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Book, reused reserve | 2014 | 1687 | 327 | 325 | 328 | 320 | 317 | 320 | 285 | 288 |
| Book, other folds | 10108 | 7996 | 1253 | 1372 | 1405 | 1296 | 1246 | 1244 | 1112 | 1220 |
| Pixel, reused reserve | 1444 | 1155 | 203 | 210 | 217 | 207 | 199 | 197 | 182 | 189 |
| Pixel, other folds | 6889 | 4992 | 760 | 815 | 828 | 775 | 747 | 753 | 687 | 747 |

On identical book targets with both neighbours usable, literal or G1 scores 303 looking back and 321 looking ahead, against 308 of 1872 with flanks alone. The other folds give 1320 and 1324 against 1178 of 9508. Requiring all three windows leaves 1183 reserve targets. The previous three rows score 202, the next three 219 and rows four to six back 198 against 205. The other folds give 826, 850 and 828 against 694 of 5658. There is no consistent preference for earlier information.

The next row across a proposed stop gives 45 against 46 of 312 on the reserve, within a passage 277 against 263 of 1566. The other folds show gains in both cases, 185 against 164 of 1428 and 1142 against 1017 of 8108. The main masks exclude passage starts. In an additional comparison looking back across a stop from the opening row, reserve credit falls from 61 to 57 of 536 while other folds rise from 239 to 263 of 2226. These samples have different targets. They cannot establish that the stops delimit sentences.

## First site supplied

For groups of four or more sites with the first site supplied, literal or G1 on the previous row improves reserve book credit from 272 to 292 of 1224. With both neighbours available the same rule gives 277 looking back and 279 looking ahead against 262 of 1151. Among the 741 with all three windows it gives 202 looking back three, 197 ahead three and 179 farther back against 179. Exact repetition could drive this.

Exclude every intact match from the prefix bonuses, then count only targets absent intact in the context after scoring. With the first site supplied the previous row gives the following results.

| Cuts and panel | Targets | Available | Flanks | G1 | G87 | G1 then G87 | Swap first | Add or drop first |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Book, reserve | 1143 | 864 | 231 | 238 | 228 | 226 | 237 | 239 |
| Book, other folds | 5931 | 4105 | 1143.34 | 1186.34 | 1151.34 | 1140.34 | 1168.34 | 1192.34 |
| Pixel, reserve | 891 | 630 | 185 | 190 | 183 | 183 | 189 | 188 |
| Pixel, other folds | 4447 | 2742 | 760.83 | 776.83 | 759.83 | 757.83 | 778.83 | 769.83 |

The book reserve gain of seven for G1 spans seven improving scans and two declining scans. One failure at 145030032 reverses a correct baseline choice by favouring a second G296 where the book has G64. The arbitrary insertion or deletion control gains eight. This gives no specific evidence that G1 is a grammatical prefix. Without the first site supplied, excluding intact answers, G1 alone changes reserve book credit from 261 to 259 of 1852.

## Inspection and reproduction

[Plan](../../../../../analysis/reading-book/evidence/carry17/near-plan.md) · [Edition 16 extraction](../../../../../analysis/reading-book/evidence/carry17/base.py) · [Book groups and coordinates](../../../../../analysis/reading-book/evidence/carry17/book-groups.tsv) · [Pixel groups](../../../../../analysis/reading-book/evidence/carry17/px-groups.tsv) · [Reference model](../../../../../analysis/reading-book/evidence/carry17/predict.py) · [Reference predictions](../../../../../analysis/reading-book/evidence/carry17/predictions.tsv)

Run `python3 -B ./analysis/reading-book/evidence/carry17/near/predict.py` followed by `python3 -B ./analysis/reading-book/evidence/carry17/near/score.py`. The [predictor](../../../../../analysis/reading-book/evidence/carry17/near/predict.py) checks all 20,614 frozen predictions before testing any bonuses. Pool size, availability, winning guesses including ties, credit and available answers' rounded log scores matched. See [baseline counts](../../../../../analysis/reading-book/evidence/carry17/near/baseline.tsv), [individual predictions](../../../../../analysis/reading-book/evidence/carry17/near/trials.tsv), [scoring script](../../../../../analysis/reading-book/evidence/carry17/near/score.py) and [summary with scan comparisons](../../../../../analysis/reading-book/evidence/carry17/near/summary.tsv).

Each target is an internal group of two through seven sites with both flanks observed. The model excludes the reserve and the target fold from training. It uses groups of the same length and width within 15 px. The first site, when supplied, restricts that pool. Every eligible group from each specified row on the scan can supply a match. Every row in a window must have at least one such group. This local lookup gives a single fivefold multiplier to matching candidates. G1, G87 and their pair are added or removed as a unit at the beginning. Swap requires an identical remainder with a different first site. Add or drop permits any first site. Only the literal and combined literal-or-G1 rules reward intact matches. Blank change fields retain the baseline guess. The different subset is selected after scoring. Balanced comparisons hold targets fixed across windows of the same size. Results are exploratory, including repeated use of the reserve. They measure recovery of book assignments conditional on supplied cuts and lengths. They do not recover meanings or independently validate those cuts.
