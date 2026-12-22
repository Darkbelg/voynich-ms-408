# Which neighbour helps restore the triangle?

**Use the sign on the left to rank openings. Search both lengths.** For the ring, shafts, cups, double loop and pocket, the book includes a triangle after G75 in 47 of 58 reserve examples, after G9 in 1 of 12 and after G63 in 0 of 6. The next sign beyond the pocket contributes little. These are associations in the book. They cannot establish a word boundary or meaning.

The best failure is the [earlier five copies on f108v row 8](../../../../analysis/reading-book/evidence/leadone/README.md), 194008007–037, x805–1728 y626–754. All five follow G75. Training on the other ending gives each a 65% chance of G1. Only the third has it, at 194008019. Even the following G87 is identical for copies one, three and four. [Book](../../../../analysis/reading-book/index.html#194/194008019/0) · [Local photograph](../../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265)

## Held-out predictions

Hide the opening, including its length. Given two possible readings, predict the longer one from one outside neighbour, or from the training frequency alone. No spaces, widths or division proposals enter the test. The [same-ending scores](../../../../analysis/reading-book/evidence/attach22/same.tsv) give these correct counts on the reused reserve.

| Longer versus shorter before G3 | Ending | Frequency | Left | Right |
|---|---|---:|---:|---:|
| G1 G87 versus G87 | G64 G75 | 53/89 | 72/89 | 54/89 |
| G1 G87 versus no opening | G64 G75 | 53/101 | 81/101 | 56/101 |
| G1 G87 versus G87 | G75 alone | 89/175 | 139/175 | 89/175 |
| G1 G87 versus no opening | G75 alone | 129/215 | 186/215 | 119/215 |

The first left score splits into 39/47 with one cup and 33/42 with two. No zero-cup example qualified there. With G75 alone and zero cups the left score is 63/76. In the first row, matching different rows on scan, cup count and G3 tip gives 95 opposite-opening pairs. The left prediction ranks the triangle higher in 60, ties 32 and loses 3. Fix the following sign too and it wins 8, ties 6 and loses none. Pairs reuse sites. [Training only on the other ending](../../../../analysis/reading-book/evidence/attach22/scores.tsv) still gives 72/89 on the left. The right gives 41/89. [Individual transfer predictions](../../../../analysis/reading-book/evidence/attach22/tests.tsv)

**Is G1 freely inserted before any ring?** Compare all rings after G75 with or without the triangle. On 11 reserve scans containing both continuations, the mean triangle rates are 71% before G3 and 30% before G54. Ten favour G3 and one ties. Against G64 the difference is inconsistent across the seven eligible scans. [Other continuations](../../../../analysis/reading-book/evidence/attach22/hosts.tsv). The next form matters, so I would keep G1 with the opening for retrieval. A separate word selecting particular followers, a prefix and a spelling convention all remain possible. Repeated isolated triangles in continuous writing would strengthen the separate reading.

## Where the count of sites matters

[Open predictions](../../../../analysis/reading-book/evidence/attach22/open.tsv) compare the same anchor, cup count and ending on training scans, first requiring the indexed number of intervening sites and then allowing zero to three. Every eligible anchor counts, so the second denominator can reuse shafts. These are leads for inspection. I made no new visual readings.

* [f79v row 31](../../../../analysis/reading-book/index.html#144/144031014/0), 144031014–015, x1621–1694 y2280–2312. Try G1 G87, 120/134 at two sites but 120/308 allowing variable length. Look for a left descent through the fold and a closed right rim. The strongest two-site rival, G87 G54, puts the descending stroke on the second form. [Prior notes](../../../../analysis/parallel/review/open.tsv#L2152) · [Local photograph](../../../../images/144_79v_1006217.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006217)
* [f80v row 37](../../../../analysis/reading-book/index.html#146/146037014/0), 146037014–015, x1254–1303 y2665–2711. G1 G87 drops from 131/213 to 131/441. Check the [recorded possibility of one G5](../../../../analysis/parallel/review/open.tsv#L2178) across both sites. A bar between low cups with a raised hook would outweigh the two-site guess. Five single G5 matches survive. [Local photograph](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219)
* [f114r row 44](../../../../analysis/reading-book/index.html#201/201044023/0), 201044023, x1125–1155 y2938–2962. Try G87 after G9, 17/20 or 17/36. Check for an upper lobe of G64 as [previously noted](../../../../analysis/parallel/review/open.tsv#L2830). [Local photograph](../../../../images/201_114r_1006272.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006272)

## Reproduce

From analysis/reading-book run `python3 -B -m evidence.attach22.test`. The [script](../../../../analysis/reading-book/evidence/attach22/test.py) reads edition 21, SHA-256 `0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84`, or its [restored pages](../../../../analysis/reading-book/evidence/carry/previous.py). [Source records](../../../../analysis/reading-book/evidence/attach22/sources.tsv) · [Scan exclusions and folds](../../../../analysis/reading-book/evidence/design.md)

Use straight fragments without layout conflicts or detached rows. [Spans](../../../../analysis/reading-book/evidence/attach22/spans.tsv) retain extended runs. Tests use zero to two G296 parts, G13 expanded, taking the nearest assigned part on either side of the span and skipping unknown or tentative neighbours. Require both neighbours and exclude preceding G1 or G87 for both alternatives to prevent the extraction rule from deciding the result. Pool tips for fitting and keep catalogue tags for matching. Smooth counts with ten observations at the training rate, itself smoothed by five of each choice. Use a threshold above half. Omit the test band and all reserve scans from fitting. The reserve was explored in this and earlier work. It checks transfer only.
