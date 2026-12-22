# Drawing 140 in continuous writing

[Open the comparison](index.html) · [Reading book](../../../reading-book/index.html#178) · [Every hit with ink numbers, boxes and both source links](hits.tsv) · [Counts](counts.tsv) · [Yale source register](../sources.tsv)

## What changes when a position is left open?

The six positions begin at [178110001](../../../parallel/index.html#178/1/178110001), [f. 100v](../../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)), x998–1197 y2156–2230. The search includes this label. With the book's proposed group divisions, three other whole examples are in the full-plant section. The remaining three whole examples are elsewhere. The [previous review](../readers.md#all-seven-candidates-for-drawing-140) questions the extra cup on f. 68r2 and a ring on f. 69v. Both are still part of the book's count.

I used the [published reading book](../../../reading-book/readings.js), SHA-256 `327b0b53549bffbe014d90886c4f4c336a5a4891937f11edfa0064a8723998c2`, verified against the [visual book inventory](../../../parallel/inventory.cjs). This excludes unsaved browser edits. The reading book uses G13 expanded, counted parts and joined positions, 204 scans with text, 39,479 runs, 173,526 assigned signs and 2,803 open positions. The reader's ordinary question mark selects an open reading. The [separate search](check.py) substitutes any one sign at the chosen position, without skipping or inserting signs. No result contains an open reading. One position in the f. 114v result starting at 202023007 is tentative. It contributes only to the position-two search.

All results count overlapping start positions once per scan. Two scans can show the same writing. Continuous matching keeps the order of the book’s rows and ignores spaces and joins within them. Detached labels remain separate. Only the across-lines mode crosses consecutive straight lines on one scan. Whole groups use the stored starts and ends. Firm edges require clear spaces or ends on both sides. A separate count by another researcher reproduced the three main totals and all six individual searches in each. Section assignments follow [the plant comparison](../panels.tsv), using the first ink’s panel. H marks full plants, I ingredients, O other pages.

The baseline pools recorded variants. Distinguishing them leaves 10 exact and 175 within one difference in the same row. An untagged tall form can have a visually discernible tip. Keep that separate from the book's recorded distinctions. Among 183 within-line results, 52 are entire groups, 50 are inside a longer group and 81 span group divisions. The 183 include 56 on full-plant panels and 36 on ingredient panels. The 59 extra results from opening position two include 47 with a proposed break immediately after that position. The third position adds 65, including 64 with G296 replacing G2. Of those 64, 33 are whole groups. This change replaces two joined cups with one open cup, leaving the following cup in place.

## The longer agreement

I compared every exact occurrence with every within-line example differing once. Starting at the matching six positions, I extended each pair to the left and right until the next difference, an open position or the end of the row. The [context check](context.py) found one 14-position span among 1,892 comparisons. The next longest was 11. Only these two passages match the 14-position pattern with position eight free. This is a result selected after examining the matches. It has no independent probability attached to it.

- [f. 93r, reading line 12](93r-line12.png) · [ink 167016004–017](../../../parallel/index.html#167/0/167016004) · x489–1079 y1155–1262 · [local scan](../../../../images/167_93r_1006238.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006238)
- [f. 102v2, reading line 12](102v2-line12.png) · [ink 181012002–015](../../../parallel/index.html#181/0/181012002) · x764–1355 y2620–2710 · [local scan](../../../../images/181_102v_part_1006252.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006252)

The alignment starts inside a group on both pages. Five positions before and three after agree in the index. The central change is 167016011 versus 181012009. The immediately preceding three-position group and the central six are complete in both. The book ends the 14-position span within another group. This supports testing two different written forms in similar surroundings. A shared phrase, two interchangeable terms or a difference in writing remain possible. A translation, grammatical role or ingredient name cannot be inferred from this alone.

## Independent observations

Readers used the [definitions](../../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../../dictionary/10-review/visual/reader-guide/variants.png) with the Yale photographs. The searches supplied locations. Readers did not receive the proposed readings. Each result in the [viewer](index.html#list) links its original and offline photograph. These are selected inspections.

**Reader of f. 93r alone.** Four clusters with gaps about 45, 43 and 36 pixels. The two shafts at x739–931 have a free left tip. Two low feet share a clear bar, followed by one free cup, round body and hooked foot. The preceding raised arc at x605–624 has a faint trace toward the first cup. About ten pixels interrupt the bar. The next raised curl at x982–994 approaches another broken bridge. Green paint crowds the ring at x1054–1076. Both G5 readings are tentative.

**Reader of f. 102v2 alone.** A dark round body and hook precede the raised oval near x886, which looks detached. The bar is faint. A narrow descending pocket follows a third cup. Gaps of about 58 and 44 pixels surround the middle inscription. Two shafts, two unbarred cups, a round and a hook. The small upright near x1260 y2635 could belong to the line above. A plain bar is possible here. A gap of about 12 pixels separates the ring from the crossing on the right.

**Reader of the endings.** On f. 93r a similar opening appears at [167013006](ink/167013006-0.png), [167016009](ink/167016009-0.png) and [167018009](ink/167018009-0.png). The first has a double lobe followed closely by a descending curl. Its last round has a weak top. The middle ends like drawing 140 with a fine hook over an angled foot. The third has a lower pocket and upper lobe. The first six positions of the first example form only part of its group.

**Reader of the low cups.** Three cup feet on drawing 140. Two unbarred feet on [f. 100r](ink/177115001-0.png), [f. 23v](ink/46004020-0.png) and f. 102v2 lines [3](ink/181003027-0.png), [5](ink/181005013-0.png), [12](ink/181012007-0.png) and [14](ink/181014001-0.png). The ring on f. 23v has a lower-right break. The top of the tall pair on f. 102v2 line 3 is partly covered by the illustration. The low cups on line 14 are faint.

**Reader of the additional exact hits.** [f. 4v](ink/10016002-0.png) has a roughly 27-pixel gap after the initial ring. The ring is linked to a preceding sign on [f. 17r](ink/33008010-0.png). [f. 47v](ink/94001004-0.png) has a left loop on the tall pair, and [f. 67v1](ink/122027009-0.png) has a possibly open round before the hook. [f. 3r](ink/7022006-0.png) differs at the second position, with a descending diagonal and a gap of about 18 pixels before the barred pair.

**My judgment.** The central change holds up in the photographs. It is unsafe to equate the two forms solely on the strength of the context. The same two-cup form can be compared on [f. 82r, line 1](ink/149001019-0.png) and in [a separate inscription below the figures](ink/149113001-0.png) ([local scan](../../../../images/149_82r_1006222.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006222)). It also appears beside plants. This leaves its reference open.

## Reproduction

From the repository root, run `python3 analysis/reading-book/build.py --check`, then in this directory run `python3 check.py`, `python3 context.py` and `node verify.cjs`. Native-pixel details use the original colour TIFFs with checksum verification. The source book and all recorded readings remain unchanged.
