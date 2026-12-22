# Independent recount of the triangle before the ring

The preceding location helps predict the triangle inside a continuous segment. That advantage almost disappears at ordinary wraps. The test therefore gives us little reason to infer a sentence break from the loss of this association. A line opening might have conventions of its own. The result does not tell us how to translate the signs or whether the triangle belongs to a word.

Run `python3 recount.py` here. [The script](../../../../../analysis/reading-book/evidence/carry/audit/recount.py) reads only the [live book data](../../../../../analysis/reading-book/readings.js), with the scan sets from [the general definitions](../../../../../analysis/reading-book/evidence/model.py) copied into the script. It excludes PARTS and retains RESERVE. Book SHA-256 at recount was `3783376a14c3133771c5dd517d966e16c6bd257875d3adfeabcce4ee3303700d`. This checks the working assignments without a new photographic reading.

## Counts

[Events](../../../../../analysis/reading-book/evidence/carry/audit/events.tsv) give locations and boxes. [Rates](../../../../../analysis/reading-book/evidence/carry/audit/rates.tsv) give all eligible observations, plus differences in percentage points averaged within scans, weighting each scan by the product of its two sample sizes divided by their sum. Scans with only one predecessor class contribute to raw rates alone.

| Position | After G75 | After G9, G54 or G63 | Paired scans | Difference in points |
|---|---:|---:|---:|---:|
| Inside segment | 2662/4042 | 742/2620 | 171 | +34.29 |
| Across ordinary wrap | 152/224 | 156/231 | 69 | −0.06 |
| Across fragments | 3/39 | 5/46 | 13 | +5.71 |
| Across entry end | 10/18 | 7/10 | 3 | 0.00 |

In [the 66 scans with both comparisons](../../../../../analysis/reading-book/evidence/carry/audit/paired.tsv), using each scan’s wrap weight for both, the differences are +33.08 points inside and +0.27 across wraps. Allowing any firm follower gives +43.49 and +1.60 in 100 shared scans. Fragment and entry samples are too small to establish equal rates. The fragment order even runs backwards in x on [f33v row 5](../../../../../analysis/reading-book/index.html#66/66005020/0), from right edge 1727 to left edge 1471 at ink 66014001. This accounts for one of the eight fragment triangles.

The [plan](../../../../../analysis/reading-book/evidence/carry/plan.md) ignores word marks. The script groups physical locations by ink ID, expands G13 and checks the final part of the predecessor. Any unknown or tentative part disqualifies that location. The ring, following G3 and optional intervening G1 each occupy one entire location on the same segment. The two sensitivity tests require any firm same-segment follower or release the follower condition altogether. Only straight rows without internal stops enter. A wrap or entry transition requires consecutive row numbers on the same scan with the preceding row classified. First rows are row 1 and rows immediately after known ends. Rows after uncertain transitions remain unclassified.

## Geometry

[Box measurements](../../../../../analysis/reading-book/evidence/carry/audit/widths.tsv) use the previous right edge and either the first opening’s left edge or the ring’s left edge. With the triangle present, the median gap to the first box is 26 px and the median distance to the ring is 64 px. Without it both are 32 px. The median triangle width is 44 px, with a median horizontal overlap of 5 px with the ring. Boxes can overlap without touching strokes.

For 60–150 px to the first box there are 11 triangles in 70 examples. For the same distance to the ring there are 2228 in 2287. The latter measurement includes the space occupied by the triangle. The first measurement also depends on which shape comes next. Neither is an independent measure of separation between words. The apparent decline with wider gaps to the first box cannot by itself establish a pen movement or a sentence end.

[Reserve f80v row 30](../../../../../analysis/reading-book/index.html#146/146030014/0) illustrates the distinction. After ink 146030014 the gap to the triangle is 66 px and the ring is 102 px away. After ink 146030021 the ring is 61 px away without a triangle. At [the earlier wrap into row 5](../../../../../analysis/reading-book/index.html#146/146004033/0) G75 is followed by the ring without a triangle, while [the wrap into row 4](../../../../../analysis/reading-book/index.html#146/146003032/0) has a triangle after G54.
