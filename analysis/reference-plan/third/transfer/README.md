# Does a short form identify the right panel?

24 December 2026 · [Plan](plan.md) · [Earlier panel evidence](../../../translation/labels/README.md) · [Earlier paired test](../../../translation/paired_labels/README.md) · [Candidate on f102v2](../order/README.md) · [Claims L2, L3 and D33](../../../../HYPOTHESES.md#ranked-assumptions)

**No second panel confirms this reading.** I tried to use the first three positions plus G75 to find the prose belonging to two captions. I allowed either order and different shelves. Even with the whole panel available, the only co-occurrence on the expected panel is the f102v2 example that prompted the question. These numbers concern the working inventory. The [first](../readers/verso1.md) and [second](../readers/verso2.md) readings of 181007023–026 both find only two separate cups before the curl. That costs the proposed second instance on line 7. Line 14 retains three cups, but the first proposed G75 has an interrupted descent. Both readers leave the alternative G57 open. See [f102v2 locally](../../../../images/181_102v_part_1006252.tif) and [at Yale](https://collections.library.yale.edu/download/tiff/1006252).

## Remove f102v2 from both sides

| Set | Candidate pairs | Both forms available, even separately | Together on any panel | Together on correct panel | Together on any single line |
|---|---:|---:|---:|---:|---:|
| [Mapped passages](summary.tsv#L8) | 135 | 25 | 3 | 0 | 0 |
| [Only adjacent blocks as on f102v2](summary.tsv#L9) | 36 | 2 | 0 | 0 | 0 |
| [Also include f101 and other captions without assigned blocks](wide-summary.tsv#L6) | 164 | 25 | 3 | 0 | 0 |
| [Same wider coverage, retaining variant tags](wide-summary.tsv#L30) | 164 | 21 | 2 | 0 | 0 |
| [Same wider coverage, requiring firm edges](wide-summary.tsv#L18) | 164 | 14 | 0 | 0 | 0 |

Rows overlap. These are counts of comparisons, not independent samples. The wider search has **only 25 opportunities**, and no pair recurs on a single line even on the wrong panel. Three pairs predict a specific wrong panel if both forms can be anywhere. [F069 and F074](wide-pairs.tsv#L446) are on f99r and lead to f88r. [F117 and F118](wide-pairs.tsv#L490) go from f100r to f99v. [F132 and F143](wide-pairs.tsv#L519) go from f100v to f99r. Of the 67 projected forms outside f102v2, just [F143](hits.tsv#L35) returns on its own panel. Its three retained positions already constitute a run before a possible space in the [index](../../../dictionary/10-review/visual/symbols/current/words.tsv#L29079), so the return need not abbreviate the remainder. Excluding all of f102 or allowing a longer distinctive beginning does not recover another paired success.

There is also a rival to the original panel. On [f102r2](../../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), the same two short forms occur on **successive lines** of V40, [180031013–016 and 180032037–040](hits.tsv#L38). A possible left boundary before the first keeps this comparison tentative. It is the same leaf, so local writing habits still fit.

## How much does the line pairing add?

[An exploratory check](local.tsv) based on the original index, before discounting line 7. Reassign the two and four instances among [16 four-position runs ending in G75](sites.tsv) on f102v2. Exact enumeration gives shared lines in both blocks in 3,432 of 120,120 assignments. Keeping counts per block, line-edge status and boundary confidence gives 153 of 1,008. Holding instead the opening position fixed leaves just five assignments, of which three succeed. The local supply of eligible shapes matters. These comparisons depend on the disputed reading and cannot validate the original discovery.

## Reproduce

From the repository root run `python3 -B analysis/reference-plan/third/transfer/local.py` and `python3 -B analysis/reference-plan/third/transfer/predict.py --wide`. The first includes the main [prediction script](predict.py). It uses the [current book export](../../../translation/corpus.py) with G13 whole, keeps split positions and joins, rejects tentative or unassigned positions, and excludes candidate inscriptions from prose. The [label set](labels.tsv) was regenerated from the [register](../../../translation/labels/register.tsv) and [drawing bands](../../../recipe-parallels/formulas/slots.tsv) and checked against the initial study. The shortest distinctive base opening on a band must preserve at least three positions, stop before the end and avoid G75 immediately before and after the cut. For this test use exactly three unless marked flexible. Variants are pooled except in strict comparisons, which retain named tips, slant counts and returns. Untagged shafts are still unclassified. Firm edges exclude possible spaces on either side.

For every pair the [panel comparison](pairs.tsv) retains all the same line lengths, frequencies, occurrences and co-occurrences while testing every wrong destination panel, flagging those from the same scan. Distinct counts collapse duplicate predicted pairs within each source panel. The [wider version](wide-panels.tsv) adds f101r as a continuous field on scan 178 rows 10–19 and f101v2 and f101v1 on scans 179 and 180 rows 1–10. Its target block codes 30, 33 and 34 denote these fields only, with no new shelf assignment. The label-side panel follows the recorded drawing panel. [Provenance and checksums](../../../dictionary/10-review/corpus/sources.csv).
