# Does doubling add evidence for a cut?

**The middle interval is always widest in these repeats. It is also widest in 186 of 189 controls with the same middle sites.** This makes the return followed by G64 a useful place to test a division. Repetition adds little independent evidence for a word boundary. No translation follows.

## Count

The [current book](../../../../analysis/reading-book/readings.js) gives 1,426 [starts](../../../../analysis/reading-book/evidence/arcnull/starts.tsv) of G64 followed by G57, two G8s and G9. Of these, 1,421 have one two-slant G13 and five have four distinct tail numbers. Searching across catalogue runs within a book row finds **29 [consecutive doubles](../../../../analysis/reading-book/evidence/arcnull/doubles.tsv)**, all with single-number tails, none tentative. All 29 have their unique maximum at the middle of nine signed gaps between expanded boxes. Two span separate segments on scan 76, rows 3 and 7 (147 and 133 px). The remaining [27](../../../../analysis/reading-book/evidence/arcnull/repeats.tsv) include two starts in one triple on scan 162, row 34.

## Test

For each horizontal four-site window in one segment and panel with four resolved, non-tentative sites, measure the next left edge minus the preceding right edge in original pixels. A negative value means boxes overlap horizontally. G13 counts as one site here. Using its expanded endpoints gives identical results. These are catalogue boxes, without a new visual reading.

* The [221 eligible windows](../../../../analysis/reading-book/evidence/arcnull/windows.tsv) all have a two-slant G13 then G64 at centre. Randomly re-pairing left and right neighbours within each [scan and panel](../../../../analysis/reading-book/evidence/arcnull/panels.tsv) predicts 26.98 repeats versus 27 observed. Ten are fixed by local counts. Overlaps make this a descriptive benchmark.
* Remove the repeats and five windows sharing their locations. Even changing only the final slant count gives 13/13 widest at centre. Across all controls, the median centre is 29 px versus 37 for repeats. [Within scan and panel](../../../../analysis/reading-book/evidence/arcnull/matched.tsv), 23 repeats have donors. The median difference from each donor median is only +1.5 px. Substituting donor centres while keeping repeat flanks predicts a unique middle maximum 98.55% of the time, giving each covered repeat equal weight.
* An additional [nearby comparison](../../../../analysis/reading-book/evidence/arcnull/nearby.tsv) asks whether copies are tighter internally. For pairs separated by one to four whole sites, only six repeats have same-panel controls. The median difference in the larger internal gap is −0.5 px. This is too sparse to resolve a small effect.

## Failures

Three controls lose by 3–5 px. On [f49v](../../../../images/098_49v_1006171.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006171)), row 19, ink 98023022–25, x1955–2204 y2145–2221, the three gaps are 15, 12 and 1 px. The other centres are zero at 19019019–20 and 157055036–37.

On [f37v](../../../../images/074_37v_1006147.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006147)), row 18, ink 74018007–10, x1014–1363 y1959–2034, the gaps are −4, 15 and 9 px. Substituting the 9 px centre from row 15, ink 74015013–14, produces the only tie. Changing the metric to distances between box midpoints also reverses this repeat (76.5, 88.5, 93 px). The [comparison](../../../../analysis/reading-book/evidence/arcnull/comparison.tsv) includes this sensitivity check.

Run [check.py](../../../../analysis/reading-book/evidence/arcnull/check.py) with Python 3 and Node, redirecting stdout to [counts.txt](../../../../analysis/reading-book/evidence/arcnull/counts.txt). It verifies the book against the [shared inventory](../../../../analysis/parallel/inventory.cjs). See the [original plan](../../../../analysis/reading-book/evidence/arcnull/PLAN.md).
