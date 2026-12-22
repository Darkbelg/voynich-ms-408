# Does one stroke span two cups on f38r?

[Compare the 18 details](pairs.png) · [Full leaf](../../../index.html#75) · [Original colour scan](../../../../../images/075_38r_1006148.tif) · [Yale image 1006148](https://collections.library.yale.edu/download/tiff/1006148) · [Source record](../../../../dictionary/10-review/corpus/sources.csv#L76)

At **P06** the faint upper band rises from the left cup to the darker right one. The two initial readers described the part inside each box as a cup and both suspected a link. With the full space between the tops visible, both additional readers could follow the band. The book displays one G2 for 75008004 and 75008005. Both numbers remain searchable. This resolves the shape without deciding how many letters it represents.

At **P10** both additional readers saw a narrow gap between the high hook on the left and the upright on the right. A gap here could reflect a break in a marked pair. A hook on just one cup would lead to the same observation. Leave 75003003 open. At **P13** the pale upper band approaches the dark corner but only one reader could trace it all the way. Keep 75010001 and 75010002 open too.

## Selection and checks

We selected five possible links across pairs of boxes (P05, P06, P13, P16, P17) and seven other cases with potential upper strokes. We mixed in the five previously indexed G2 on this leaf (P02, P03, P04, P09, P18) and a pair previously indexed as separate cups (P14). These earlier assignments may themselves be wrong. Both readers were unsure at P04 and P14. Failure to see a link alone gives little support for separating the cups.

The independent readers received only [18 rectangles](locations.tsv) in shuffled order and the full colour scan. For pairs a single rectangle covered both ink numbers. They recorded contact between the tops without assigning groups or estimating letter counts. Compare [first observations](1-raw.tsv) and [second observations](2-raw.tsv) with the [index](ids.tsv) and [results](comparison.tsv). These targeted checks are separate from the blind controls in the [batch log](../../progress.md).

Run `python3 controls/bridges/check.py` from the review directory to verify the scan checksum, every rectangle and the two accounts, then rebuild the table and plate.
