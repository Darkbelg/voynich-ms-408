# Review pilot · f1v, f2r and f2v

19 December 2026 · [Procedure](../README.md) · [Results by ink number](compare.tsv) · [Book on f1v](../../index.html#4) · [Published decisions](../decisions.tsv)

The question was whether revisiting the unknowns with a photographic key would recover usable outlines without routinely overturning established ones. We chose three consecutive early illustrated pages following a count of the question marks. They include short runs, multiple gaps and isolated marks. This is a transfer test after the work on f114v and f115r. It cannot estimate a recovery rate for the whole manuscript.

## What changed

Four locations on f1v now show **G296 ●**, a low cup open on the right. Each change removes the last visible question mark from one indexed run. Two of those runs have a possible gap on the left. Even a complete sequence of outlines leaves its boundaries and meaning open.

![Four single cups, an uncertain top bar and a detached arch](comparison.png)

The orange rule spans the selected width. Check the neighbouring ink in the full colour TIFFs below.

| Ink on f1v | Run | Original pixels, x then y | Reason |
| --- | --- | --- | --- |
| 793 | 400402 | 792–815, 2135–2156 | The pale curve ends before the oval to its right. There is no closing side. |
| 923 | 401204 | 1046–1065, 2597–2620 | Its upper tip stops short of the bar spanning the next pair at 924. |
| 957 | 401402 | 987–1013, 2742–2764 | The low arm touches 958. A shared top bar would favour G2, but the upper tip is free and 958 has its own pocket and tail. |
| 1043 | 401902 | 1822–1852, 2694–2719 | The upper tip bends in. The separate fleck leaves a gap on the right. A closing edge would favour G87. |

**The most useful control was 790**, on f1v at x669–724 y2130–2153. Both original descriptions mention the pale interval between the upper ends. One reader provisionally saw two cups and the other provisionally kept G2. We left the prior G2 in place with the disagreement recorded here. Compare the stronger bar at 924. A repeated pattern of weak bars in controls would justify examining more existing G2 assignments.

**A visible mark can still lack a reading.** On f2r, 5029003 at x505–522 y2615–2646 is a small raised arch. Its lower ends stop above a single round body. The two low cups expected for G5 are missing. Compare 5030011 at x2269–2292 y2566–2599 above a different base. Look for comparable bases with and without this raised arch on other pages before assigning the arch to a group.

## What the two readers per passage reported

| Result | Previously open | Previously labelled controls |
| --- | ---: | ---: |
| Same reading without reservations | 4 | 16 |
| Same group sequence, at least one tentative | 10 | 3 |
| Different groups or divisions | 3 | 1 |
| Both left open | 12 | 0 |
| Total | 29 | 20 |

Both readers recovered the prior group on 19 of 20 controls when comparing codes without square brackets. Only 16 of those were unqualified. The 20 controls came from runs already selected for review and both readers used the same reference sheets. Agreement measures consistency with the key. It is not a measured accuracy rate.

Keep the following 25 targets open. The [full comparison](compare.tsv) has the original coordinates and both readings.

- **Ten tentative matches** · 759, 950 and 6014004 need a clearer closing edge. For 766 and 767 check the weak upper links and neighbouring feet. At 821 a faint line might close the cup or extend downwards. At 5024005 test whether the short slant is independent of 5024006. For 931, 6003015 and 6005009 check the low bar and whether the raised stroke belongs to the row above.
- **Three disagreements** · At 788 the alternatives are G57 and G87. At 1067 both descriptions record a short slant. They disagree whether it stands free after a cup or completes G57 before the high hook. At 5024006 the faint edge near the margin leaves G54 and G63 open.
- **Twelve left open by both** · The two arches above are visible. At 875, 876 and 5024007 too little contour survives to assign the ink confidently. The seven isolated entries 4901001, 4901002, 4902001, 4903001, 4904001, 6901001 and 6902001 include marks away from the writing and traces amid pigment. First establish whether they belong to the writing.

## Reproduce the comparison

Packet A covered all 19 visible questions on scan 004. Packet B covered all five each on 005 and 006. Controls came from the same runs, excluding features and raw question tokens. In the original page data order, sample without replacement using Python’s `random.Random(408 + scan).sample` with sizes 12, 4 and 4 respectively. Sort the mixed lists by run and ink. The saved lists take precedence if a sampling implementation changes.

Each of the four fresh readers examined one packet using the ordinary colour originals, saved descriptions, then used the same definitions and both small photographic sheets. The assignments omitted previous labels and the control split. None of the three scans supplied a guide panel. The existing rectangles and guide still influence how readers divide the ink.

| Mixed locations | First reader | Second reader |
| --- | --- | --- |
| [A](a.tsv) | [Observations](a1-raw.tsv) · [Readings](a1-read.tsv) | [Observations](a2-raw.tsv) · [Readings](a2-read.tsv) |
| [B](b.tsv) | [Observations](b1-raw.tsv) · [Readings](b1-read.tsv) | [Observations](b2-raw.tsv) · [Readings](b2-read.tsv) |

Run `python3 check.py` in this directory to verify the three TIFF checksums, selection, files, counts and published decisions. Add `--guide` to check the [guide hashes](guide.sha256) for this edition, `--plate` to rebuild the local image with libvips and `--write` to regenerate the comparison. The script compares saved labels. It does not choose a reading.

## Sources

The records give Yale University Library, Beinecke MS 408, retrieval dates, original image IDs and SHA-256 checksums. Coordinates are in the unturned photographs with the origin at top left.

- [f1v local TIFF](../../../../images/004_1v_1006077.tif) · [Yale 1006077](https://collections.library.yale.edu/download/tiff/1006077) · [source record](../../../dictionary/10-review/corpus/sources.csv#L5)
- [f2r local TIFF](../../../../images/005_2r_1006078.tif) · [Yale 1006078](https://collections.library.yale.edu/download/tiff/1006078) · [source record](../../../dictionary/10-review/corpus/sources.csv#L6)
- [f2v local TIFF](../../../../images/006_2v_1006079.tif) · [Yale 1006079](https://collections.library.yale.edu/download/tiff/1006079) · [source record](../../../dictionary/10-review/corpus/sources.csv#L7)
