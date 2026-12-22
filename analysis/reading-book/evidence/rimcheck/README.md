# When G75 returns after G64

**Check the row end before using a short gap to predict another G75.** The ninth book has 164 firm returns after G75 and G64 in the same straight segment. Of these, 66 end a row, 12 precede another fragment on that row and 86 occur inside a segment. The first gap alone gives weak guidance inside. Keep both word divisions available. This test gives no translation.

## How often is the third site G75?

[Counts](../../../../analysis/reading-book/evidence/rimcheck/counts.tsv) use the gap between the first two sites in original pixels. The denominator is all firm third sites in that segment. Blank cells have no cases.

| Position of third site | Box ≤6 | Box 7–19 | Box ≥20 | Stable optical ≤6 | Optical 7–19 | Optical ≥20 |
|---|---:|---:|---:|---:|---:|---:|
| All | 30/79 | 72/267 | 62/847 | 3/15 | 66/163 | 78/833 |
| Inside | 7/53 | 30/200 | 49/793 | 0/11 | 21/103 | 53/762 |
| Before another fragment | | 10/14 | 2/13 | | 6/9 | 5/16 |
| Row end | 23/26 | 32/53 | 11/41 | 3/4 | 39/51 | 20/55 |
| Of row ends, likely turns | 21/23 | 27/46 | 10/35 | 2/3 | 34/44 | 18/47 |

A likely turn requires a consecutive straight row, excludes open and proposed entry endings in the original layout and skips detached or internally broken next rows. A fragment boundary is a proxy for an interruption by a drawing. It does not independently establish the cause. For example, the [earlier layout notes](../../../../analysis/reading-book/layout/h.tsv) describe six rows across a stem on [f65v](../../../../images/118_65v_1006191.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006191). Row 1 has a 46 px optical gap in ink 118001009–011, x1245–1381 y2343–2425. The next fragment starts at x1813, ink 118002001.

[Matching within scans](../../../../analysis/reading-book/evidence/rimcheck/matches.tsv) also shows how little information is available inside. Require the same preceding firm site and both widths in that scan. For optical gaps of 7–19 versus ≥20 px, the interior counts are 14/45 versus 16/127. Nine of 40 matched groups favour the middle width, seven favour wide, and 24 tie. For ≤6 versus ≥20 only two matched groups remain, both tied at zero returns. Box gaps ≤6 versus ≥20 yield 4/13 versus 3/41 in eleven groups, with three favouring close, one wide and seven tied.

## Do all the last gaps contract?

[Compare the same three sites](../../../../analysis/reading-book/evidence/rimcheck/repeats.tsv) at row end and inside on the same scan. Subtract the inside median from the row-end median for each match, then give each match equal weight. Negative differences mean shorter intervals at the end. [Summary](../../../../analysis/reading-book/evidence/rimcheck/compression.tsv) compares the optical estimate only for the first internal interval. All other intervals use boxes, which can overlap.

* For the target on 16 scans, the first interval shrinks by a median 11.5 px by box and 8.75 px optically. It shrinks optically on 13 scans and grows on three. The second interval changes by just −0.75 px by box. For 28 matched groups starting with G75 and G64 and ending with something else, box changes are −0.5 and −1.75 px. Uniform compression alone is a poor account of the pooled difference.
* Requiring the preceding site to match too leaves six target groups on five scans. Median box changes before the triple and in its two intervals are +0.5, +0.5 and −3.5 px. Five groups with stable optical measurements give 0, +1 and −4 px. This small subset cannot distinguish differing contexts from a change in attachment. Repeated intervals can share sites.

On [f14v](../../../../images/028_14v_1006101.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006101), both triples follow G3. Row 3 ends with ink 28003025–027 at x2325–2440 y678–761. The first optical gap is 16 px against 36 inside row 7 at 28007009–011, x1203–1347 y1003–1114. Both adjacent box intervals grow by 13 px. On [f11r](../../../../images/023_11r_1006096.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006096), both follow G4 and the effect reverses. Row 7 ends with 33 px at 23007012–014, x995–1132 y935–1022, against 23 inside row 5 at 23005019–021, x1549–1673 y787–878. The layout proposes an entry end on row 7.

## Reproduce

Run `python3 -B -m evidence.rimcheck.count` from [analysis/reading-book](../../../../analysis/reading-book/). The [script](../../../../analysis/reading-book/evidence/rimcheck/count.py) uses the [ninth book](../../../../analysis/reading-book/readings.js), [site model](../../../../analysis/reading-book/evidence/model.py) and [existing optical estimates](../../../../analysis/reading-book/evidence/legroom/sites.tsv). [Input hashes](../../../../analysis/reading-book/evidence/rimcheck/inputs.tsv) identify the versions. No fresh visual readings. Pool variants and keep G13 expanded at one address. Omit PARTS, scans 129–130, detached rows and rows with internal layout breaks. [All 1,222 pairs](../../../../analysis/reading-book/evidence/rimcheck/pairs.tsv) include 19 without a third site and ten with an uncertain one. The optical comparison uses stable estimates only. [Originals and checksums](../../../../analysis/reading-book/evidence/legroom/sources.tsv) cover the target scans and [the source register](../../../../analysis/dictionary/10-review/corpus/sources.csv) covers controls.
