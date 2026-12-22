# Can the proposed cut help us read an unresolved opening?

**Try G1 with the following ring on f41r line 3.** A preceding G75, the space after it and the surviving wedge all favour this reading. The long descent is uncertain. On line 7 compare both G1 and G54. Keep the four question marks in the book. This is a more specific comparison to try in a damaged passage. It provides no translation.

## What we hid

This follow-up used the pattern selected by the [earlier tests](../../../../analysis/reading-book/evidence/frames/README.md). It is exploratory. The 28 reserve scans were excluded from earlier fits and have since been scored. None of the three target scans enters the comparison counts. All three had earlier visual review. The proposed G1 readings on f41r were possibilities already in the [held register](../../../../analysis/dictionary/10-review/visual/symbols/current/held.tsv#L854).

Look for a descending pocket (G75), one unknown location, a ring (G87) and paired shafts (G3) within one continuous straight fragment. The [four targets](../../../../analysis/reading-book/evidence/completion/targets.tsv) are all the matches with a single unresolved site in that position. At assigned sites, hide the second location. In other development scans it is G1 in 2,137/2,283 cases. Among reserve scans it is G1 in 424/457 cases. Keeping the same right pair but allowing any left sign gives only 586/1,279. After signs other than G75 the proportion is 162/822. See the [independent counts](../../../../analysis/reading-book/evidence/replicate/missing.tsv).

The difficult assumption is that one question mark stands for one sign. Measure from the right edge of G75 to the left edge of the ring. Allow zero through three intervening physical locations and compare other occurrences within eight pixels of this span. The tolerance was chosen for this exploratory comparison. The [full results](../../../../analysis/reading-book/evidence/completion/widths.tsv) use absolute widths and overlapping ranges. Differences in writing scale, damage, and the original segmentation could all change the result. Empty means there is no intervening indexed sign. A visible mark could still belong to a neighbour.

| Ink | Span | Reserve empty | G1 alone | Other single | Several |
|---|---:|---:|---:|---:|---:|
| 131813 | 42 px | 100 | 26 | 2 | 0 |
| 81006005 | 79 px | 0 | 123 | 11 | 1 |
| 81015022 | 61 px | 7 | 229 | 3 | 0 |
| 183009052 | 28 px | 91 | 0 | 0 | 0 |

## Which readings survive the photograph?

* [f41r, line 3](../../../../analysis/reading-book/index.html#81/81006005/0), 81006005, x1633–1669 y453–483. A dark diagonal rises right from a fine left point. A much fainter upright approaches a dark loop on the next line. I cannot trace its descent through the loop. Both readers proposed G1 tentatively. There are 41 px before the box and 2 px after. Start a group here and keep the following ring with it. [Local TIFF](../../../../images/081_41r_1006154.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006154)
* [Same folio, line 7](../../../../analysis/reading-book/index.html#81/81015022/0), 81015022, x2209–2230 y2763–2798. A broken upright and right spur precede the ring. The spur is high and the descent nearly upright. A wider triangular head would favour G1, a narrow loop with a diagonal tail G54. The short top is too worn to distinguish them. Spacing favours starting here in either case. [Local TIFF](../../../../images/081_41r_1006154.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006154)
* [f18v, line 2](../../../../analysis/reading-book/index.html#36/131813/0), 131813, x1936–1972 y542–581. A curve opens left high above the feet. Both readers tentatively saw G9a. The bottom sits level with the tops of its neighbours. I see no triangular head or vertical drop. The short span could accommodate a raised mark associated with the previous pocket. Keep the tentative cut before the ring. [Local TIFF](../../../../images/036_18v_1006109.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006109)
* [f103r, line 9](../../../../analysis/reading-book/index.html#183/183009052/0), 183009052, x2058–2076 y629–651. A pale bent trace and flecks cross the margin of a stain. Both readers left this open. The room is consistent with the ring following the pocket directly. Preserve the trace in any comparison. [Local TIFF](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254)

## Independent review and reproduction

On 21 December 2026 two fresh readers received only the [mixed list](../../../../analysis/reading-book/evidence/completion/locations.tsv), ordinary colour originals and the illustrated dictionary including alternate examples for scan 183. The list includes up to two assigned neighbours per target from the same runs, sampled without replacement with seed 408 plus scan. No example in the guide was a target or control. See [guide checksums](../../../../analysis/reading-book/evidence/completion/guide.sha256) and [original records](../../../../analysis/dictionary/10-review/corpus/sources.csv) at scans 36, 81 and 183.

[Reader 1 observations](../../../../analysis/reading-book/evidence/completion/1-raw.tsv) · [Classifications](../../../../analysis/reading-book/evidence/completion/1-read.tsv) · [Reader 2 observations](../../../../analysis/reading-book/evidence/completion/2-raw.tsv) · [Classifications](../../../../analysis/reading-book/evidence/completion/2-read.tsv) · [Comparison](../../../../analysis/reading-book/evidence/completion/compare.tsv)

Both readers matched all eight controls at the base level, six firmly and two with reservations. G13 stays expanded and shared parts count once. Aliases do not add a location. Variant tags are pooled. The comparison excludes overlapping views as in the main fit. No new outline is published.

From the reading book directory run the following commands.

```sh
python3 -m evidence.completion.packet
python3 -m evidence.completion.widths
python3 evidence/replicate/missing.py
python3 ../parallel/review/compare.py evidence/completion
```
