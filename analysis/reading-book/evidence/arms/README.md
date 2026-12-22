# Read at the feet of the shafts

[Compare the arms](../../../../analysis/reading-book/index.html#compare/arms) · [Test the openings](../../../../analysis/reading-book/index.html#compare/openings)

**Read the two low ovals on f113r line 37 before their shafts.** In both cases the tall arm reaches farther left than the oval. Ordering by the left edge of the entire outline reverses the two bodies. The immediate result is a run that can be sought elsewhere, with several possible beginnings. It tells us nothing about pen order.

## Follow one line

On [f113r](../../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)), read left to right at y2367–2372. At x1519 the oval 199037032 comes before the shaft 199037031 at x1536. At x1720 the oval 199037038 precedes 199037037 at x1742. No assigned sign was removed. The two original observations came from a [label comparison](../../../../analysis/reading-book/evidence/isolation/latestars/1.tsv) and its [second reader](../../../../analysis/reading-book/evidence/isolation/latestars/2.tsv). There is a [precedent on f88r](../../../../analysis/parallel/review/f88r-order.md).

The second corrected group ends in a descending pocket. The next group starts with a crossed loop about 37–38 px beyond that pocket. From the shaft onward both indexed groups have five positions in common. Both readers question the bridge over the first two cups in **both** groups. The left tip of the second shaft also looks free. Treat this as a possible parallel. The two reports preserve the alternatives at [199037039 and 045](../../../../analysis/reading-book/evidence/isolation/long/1.tsv) and [the same locations](../../../../analysis/reading-book/evidence/isolation/long/2.tsv).

The hooked foot before the second oval gives a way to control the left neighbour. Follow that foot in three passages.

| Prior foot | What comes next | Gap at the feet |
|---|---|---:|
| [f103v 184012035](../../../../images/184_103v_1006255.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006255)), x1840–2048 y805–929 | Shaft, barred pair and one extra cup, two lobes, possible descending pocket | 25 px |
| [f113r 199037036](../../../../analysis/reading-book/index.html#199/199037036/0), x1623–1870 y2311–2425 | Oval then a similar group | 54 px |
| [f85r 155027013](../../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006228)), x743–1009 y2076–2172 | Triangle, oval then a similar group | 58–59 px |

The oval sits just 8 px from the shaft on f113r and 5–6 px away on f85r, where the triangle reaches the oval. On f85r the last descent meets the row below. [First reading](../../../../analysis/reading-book/evidence/isolation/short/1.tsv) · [Second reading](../../../../analysis/reading-book/evidence/isolation/short/2.tsv)

**Keep the openings attached for now, and search with and without them.** Across other folios, 48 of 106 eligible G7 sites have a match with the opposite choice of oval when the preceding final group, shaft variant and next three locations are fixed. Randomly reassigning the oval within comparable contexts gave 48–56. The [full test](../../../../analysis/reading-book/evidence/arms/language/README.md) also finds no excess for the triangle. A regular prefix is possible. Distinct groups that often share a continuation suffice. A prefix analysis should predict a change elsewhere in the phrase on new pages.

## How the order was checked

The [screen](../../../../analysis/reading-book/evidence/arms/prepare.py) uses the [prior edition](../../../../analysis/reading-book/evidence/arms/before.js.gz), uncompressed SHA-256 `87a079f54c10efcd0dd80f9c777924f6a84040bf00dbb552d5ceee053b8bdea4`. G13 is expanded at one ink location. We screened firm G7 followed by G87 within a single run in straight text, with the tall box extending at least to the right edge of the low box. Two readers per batch used the illustrated guide and ordinary colour scans. They received [shuffled box pairs](../../../../analysis/reading-book/evidence/arms/task.md) without the proposed order. In each batch the reports are 1.tsv and 2.tsv beside locations.tsv. [Locations, original URLs, checksums and packet paths for all 112 photographs in both investigations](../../../../analysis/reading-book/evidence/arms/sources.tsv)

* Both readers kept 209 of 240 flagged pairs and all 48 comparisons in the existing order. On [f3r](../../../../images/007_3r_1006080.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006080)), just right of the stem at y2028, there is an oval on **each** side of the shaft. Moving the first oval leaves the second in place. Never reverse the sequence mechanically.
* In 31 pairs both put the low form first. We adopted the 24 with two firm identifications of both bodies after checking the photographs. The [seven held pairs](../../../../analysis/reading-book/evidence/arms/results.tsv) retain their catalogue order because at least one identification is uncertain. This is a conservative publication choice. There was no disagreement about which body lay to the left.
* The [source changes](../../../../analysis/parallel/review/order.tsv) move intact records and give mean writing-height anchors rounded down. The first row is the earlier f88r decision. The [comparison](../../../../analysis/reading-book/evidence/arms/compare.py) reproduces the other rows. Check both editions with the [independent audit](../../../../analysis/reading-book/evidence/audit/README.md).

The spacing rule was fitted again. Two fresh readers per batch inspected all 22 new challenges to recorded dots plus 12 comparisons, using the [same gap scale](../../../../analysis/reading-book/evidence/inspection/task.md) on the original pages. Both called 16 of 22 wide. Those keep tentative dots. The remaining six stay open. The [two intervals crossed by leaves](../../../../analysis/reading-book/evidence/arms/leaf.py) use the separate label study reports, with clear transcribed as wide. The original 700 comparisons retain their roles. [Outcomes](../../../../analysis/reading-book/evidence/carry/before/outcomes.tsv)

From the reading book directory run the modules `evidence.arms.prepare`, `evidence.arms.compare`, `evidence.arms.gaps`, `evidence.arms.leaf` and `evidence.arms.sources` with `python3 -m`. The reader records are separate inputs. No earlier study or layout anchor was used as a substitute for a physical reading.
