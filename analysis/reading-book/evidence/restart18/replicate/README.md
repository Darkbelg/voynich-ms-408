# Can we recover both groups after a proposed sentence end?

**No added sentence end is justified.** Of the 187 book questions after a proposed end, the role model recovered three complete pairs from their two lengths and outer neighbours. Two improve on the neighbour model, each through the first group alone. One starts a different panel. The other has a second group only one physical site long. After requiring physically nearby lines, both groups longer than one site and consistent cuts under both readings, only the previously predictable pair survives. These checks are numerical. They cannot decide whether a stroke forms a sign or whether an apparent break is a sentence.

## What was independently checked

I used the [frozen plan](../../../../../analysis/reading-book/evidence/restart18/plan.md), [reading book](../../../../../analysis/reading-book/readings.js), the shared row parser, the specified band assignment and the site's full variant key. G13 expands inside one physical site. Split parts stay together. Joined locations count once. Unassigned and tentative forms disqualify an answer and its required neighbours. A missing left context can contribute to training but never to the three restart tests. No prediction uses the first answer to predict the second. Exact pair credit is the product of two independently computed credits with ties shared.

The [independent calculation](../../../../../analysis/reading-book/evidence/restart18/replicate/verify.py) uses integer counts for ranking, and fractions for the products at each proposed split. I saved [hashes](../../../../../analysis/reading-book/evidence/restart18/replicate/independent.sha256) before examining the main implementation. [Comparison](../../../../../analysis/reading-book/evidence/restart18/replicate/match.py) with [the first calculation](../../../../../analysis/reading-book/evidence/restart18/questions.tsv) confirms all 30,325 input pairs, 4,913 eligible test spans, 117,912 sets of winning groups with and without their initial site supplied, 176,868 exact credits, 130,956 finite log probabilities within 0.0000000001 bit, the same unavailable answers and 39,304 division scores. For unsupported cuts the score is zero in both implementations. The independent column listing ties may contain all zero-score positions in that case, so check the coverage flag first. The two cutting methods overlap in the sites used. This confirms reproducibility given the same assignments. It gives no independent confirmation of the ink.

## What the apparent successes mean

* On f86v, the previous line ends at 157039021, (1935,2778)–(1976,2844). The next starts at 157040001 in another part of the foldout, over 2,400 pixels higher. Recognising a new panel here tells us little about where to try ¶ within continuous writing.
* At 198011001–005 on f112v, the fourth position ends 8 px before the fifth by the box measure. A 15 px cut merges them. The fifth position combines multiple parts of G13 and already ranks first from the neighbour. The difference is entirely in the first group.
* The strict comparison leaves 99 development cases and 12 reserve cases after a proposed end. Only f103r at 183045001–014 is restored under the book spacings, with two copies of the same seven positions. The ordinary turn model and the neighbour model both recover this pair too. Compare the same assignments after ordinary turns on f77r and f79v. The 14-site length also leaves only the seven-plus-seven choice in a test of the internal split. Tip variants may be unresolved in the underlying assignments.
* At 21011001–005 on f10r the illustration resumption role instead helps recover the first group. This works under both readings. The same three positions on f8v at 18017001–006 are immediately repeated in the book. Neither target had earlier direct visual coverage in the [exposure audit](../../../../../analysis/reading-book/evidence/fresh18/sites.tsv). Both have earlier numerical exposure. Preserve the possibility that the group continues a stretch interrupted by the picture.

## The gap test has fewer alternatives than it appears

The [count of supported positions](../../../../../analysis/reading-book/evidence/restart18/replicate/ambiguity.py) lets a cut compete only if training includes the first group in the first slot, the second group in the second slot and a pair with those lengths. These three observations may come from different contexts. At only **20 of 187** book spans after trial stops can two or more cuts compete. The immediate neighbours prefer the book split on all 20. Frequency gets 18 and using the stop as well as neighbours gets 19. The largest gap gets 17. Only three of the 20 are in the reserve. On f77v at 140024001–006, the neighbours prefer cutting after the third site with 12 px of room. The stop model favours the fourth, with a 4 px box overlap. The largest gap can fail too. At 22004001–008 on f10v it falls one site before the book cut. At 145030001–005 on f80r the largest interval is zero while the book cut has 7 px of overlap. At 185030001–006 on f104r there are 2 px after the first and a 2 px overlap after the fifth. These are selection leads for the photograph. The book already used spacing in making its trial divisions. A match with those divisions is not independent evidence that a space was intended.

[All candidate counts](../../../../../analysis/reading-book/evidence/restart18/replicate/options.tsv) · [Restricted results](../../../../../analysis/reading-book/evidence/restart18/replicate/ambiguous.tsv) · [Extracted passages](../../../../../analysis/reading-book/evidence/restart18/replicate/extracted.tsv) · [Division scores](../../../../../analysis/reading-book/evidence/restart18/replicate/cuts.tsv) · [Prediction results](../../../../../analysis/reading-book/evidence/restart18/replicate/scores.tsv)

## Which information helps?

The [secondary analysis](../../../../../analysis/reading-book/evidence/restart18/replicate/secondary-plan.md) uses role only to predict the first group, leaving the second to its right neighbour. At ordinary line turns in the development bands the first group improves from 172.5 to 248 hits, while the full role model reduces second-group hits from 220 to 128. Combining role for the first group and neighbour for the second gives 27 complete pairs against 21 from neighbours only. That gain shrinks from six to two in the strict cases and vanishes on the strict reserve. The strict comparison restricts tests only, leaving training untouched. [Counts](../../../../../analysis/reading-book/evidence/restart18/replicate/sensitivity.tsv) · [Recovered examples with exposure flags](../../../../../analysis/reading-book/evidence/restart18/replicate/inspect.tsv)

A [further control](../../../../../analysis/reading-book/evidence/restart18/replicate/weight-plan.md) tests whether the different numbers of examples of each role distorted those gains. Reweighting the role counts to match the prior gives this result for ordinary turns when only lengths and flanks are known. The panel was used before. These checks are exploratory.

| Questions | First from flanks → equal weighting | Second from flanks → equal weighting | Both from flanks → equal weighting |
|---|---:|---:|---:|
| Book, development, 1932 | 172.5 → 246 | 220 → 224 | 21 → 28 |
| Book, reserve, 408 | 33 → 61 | 50.5 → 54 | 2 → 5 |
| 15 px, development, 1588 | 115 → 161 | 166 → 154 | 15 → 17 |
| 15 px, reserve, 351 | 27 → 37 | 48 → 38 | 2 → 0 |

The strong loss on second groups depends on the weighting. The gain for first groups survives much better. That result helps search for a damaged line opening and does not demonstrate a comparable dependence across a sentence. [Weighted results](../../../../../analysis/reading-book/evidence/restart18/replicate/weights.tsv)

## Reproduction

Run in the order shown. Keep the [book table](../../../../../analysis/reading-book/evidence/restart18/book.tsv), the [15 px table](../../../../../analysis/reading-book/evidence/restart18/px.tsv), the main question table and the exposure audit available.

```sh
cd ./analysis/reading-book/evidence/restart18/replicate
python3 -B verify.py
sha256sum -c independent.sha256
python3 -B ambiguity.py
python3 -B match.py
python3 -B secondary.py
python3 -B weight.py
python3 -B register.py
```

[Source records and verified checksums](../../../../../analysis/reading-book/evidence/restart18/replicate/sources.tsv). All coordinates are from the ordinary TIFFs, measured from the top left. The examples below were chosen from book assignments after scoring. No new visual readings were made for this calculation.

| Local and original photograph | Positions | Box x1 y1 x2 y2 |
|---|---|---|
| [f8v](../../../../../images/018_8v_1006091.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006091) | 18017001–18017006 | 1399 1089 1709 1167 |
| [f10r](../../../../../images/021_10r_1006094.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006094) | 21011001–21011005 | 1548 1049 1840 1116 |
| [f10v](../../../../../images/022_10v_1006095.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006095) | 22004001–22004008 | 936 723 1279 834 |
| [f77r](../../../../../images/139_77r_1006212.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006212) | 139029001–139029014 | 957 1631 1379 1734 |
| [f77v](../../../../../images/140_77v_1006213.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006213) | 140024001–140024006 | 940 2220 1161 2300 |
| [f79v](../../../../../images/144_79v_1006217.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006217) | 144004001–144004014 | 1032 527 1428 631 |
| [f80r](../../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218) | 145030001–145030005 | 532 2262 704 2339 |
| [f86v (part) (part of 85-86 foldout)](../../../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006230) | 157040001–157040012 | 3024 295 3390 395 |
| [f103r](../../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254) | 183045001–183045014 | 456 2601 886 2715 |
| [f104r](../../../../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256) | 185030001–185030006 | 438 2116 596 2201 |
| [f112v](../../../../../images/198_112v_1006269.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006269) | 198011001–198011005 | 837 790 1114 878 |
