# A passage to try across a line end

**Try reading [f80v rows 32–33](../../../../../analysis/reading-book/index.html#146/146032031/0) through the wrap.** Four ink locations before it and eleven after it occur together twice within lines. Another match covers seven on each side. All three keep the recorded variant tags. This is a lead for aligning the passages. It gives us no translation and cannot settle a sentence boundary.

| [Index matches](../../../../../analysis/reading-book/evidence/linkage/repeat/parallels.tsv#L2-L6) | Ink and box in original pixels | Photographs |
| --- | --- | --- |
| f80v 32–33, four then eleven | 146032031–034 x2096–2217 y2366–2427 and 146033001–011 x824–1191 y2419–2530 | [Local](../../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) |
| [f77v 35](../../../../../analysis/reading-book/index.html#140/140035024/0) | 140035024–038 x2022–2564 y2856–2991 | [Local](../../../../../images/140_77v_1006213.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006213) |
| [f83v 7](../../../../../analysis/reading-book/index.html#152/152007036/0) | 152007036–050 x2044–2571 y614–724 | [Local](../../../../../images/152_83v_1006225.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006225) |
| f80v 32–33, seven then seven | 146032028–034 x1891–2217 y2366–2436 and 146033001–007 x824–1027 y2419–2486 | [Local](../../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) |
| [f76r 13](../../../../../analysis/reading-book/index.html#137/137013017/0) | 137013017–030 x993–1567 y972–1064 | [Local](../../../../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210) |

[The f80v core](../../../../../analysis/reading-book/evidence/linkage/repeat/sites.tsv#L227) has 110 development matches at four on either side. Fourteen of 30 substitute openings also match somewhere at that length. None reaches 15 or seven on both sides at that closing. Across all ordinary wraps, **16 of 10,598** substitute pairings reach 15 and four reach seven on each side. These thresholds were chosen after seeing the longest real match. One actual site reaches both thresholds. A frequent formula could account for it.

## Do wraps differ from proposed entry breaks?

| [Minimum match](../../../../../analysis/reading-book/evidence/linkage/repeat/summary.tsv) | All sites | With controls | Expected count with openings swapped |
| --- | ---: | ---: | ---: |
| Ordinary wrap, four each side | 37/458 | 36/455 | 32.85 |
| Entry break, four each side | 6/89 | 6/85 | 2.83 |
| Ordinary wrap, at least one extra location | 26/458 | 25/455 | 21.44 |
| Entry break, at least one extra location | 4/89 | 4/85 | 1.95 |

The excess is about three transitions in each class. Only six entry breaks have parallels. One of the longest entry parallels, nine locations including variant tags, connects [f37v rows 7–8](../../../../../analysis/reading-book/evidence/linkage/repeat/parallels.tsv#L73), 74007005–008 and 74008001–005 ([local](../../../../../images/074_37v_1006147.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006147)), to f15v row 3, 30003002–010 ([local](../../../../../images/030_15v_1006103.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006103)). Recurrence alone gives little basis for deciding which transitions continue a sentence.

## Reproduce

Run `python3 -B repeat.py` here. [Plan](../../../../../analysis/reading-book/evidence/linkage/repeat/plan.md) · [Code](../../../../../analysis/reading-book/evidence/linkage/repeat/repeat.py) · [Inputs](../../../../../analysis/reading-book/evidence/linkage/repeat/inputs.sha256) · [Source checksums](../../../../../analysis/dictionary/10-review/corpus/sources.csv)

The [reading book](../../../../../analysis/reading-book/readings.js) and its [row model](../../../../../analysis/reading-book/evidence/model.py) supply all readings. The stored hash refers to the fifth edition, which [the reconstruction](../../../../../analysis/reading-book/evidence/carry/previous.py) verifies. The later [photographic follow-up](../../../../../analysis/reading-book/evidence/carry/README.md) changes no assignments used for these counts. Reuse the [reserve split](../../../../../analysis/reading-book/evidence/design.md) with 128–130, 132, 156, 164, 165, 171, 179 and 181 excluded. Ignore all word divisions. Compare exact tuples of base assignments, preserving expanded G13 parts together at each physical location. Unknown and tentative locations, fragment boundaries and rows with internal stops interrupt matching. Require consecutive straight rows and an unambiguous layout decision at the wrap. Search 83,427 eight-location windows in development straight fragments, extending every match maximally either way. Count each reserved transition once. Swap its opening with each other eligible transition of the same kind on the scan, excluding shared rows. Sum each site's proportion of successful swaps for the expected count. Sites share openings and repeated formulas. This is a descriptive follow-up to the [group pairing test](../../../../../analysis/reading-book/evidence/linkage/README.md).
