# f67r clockwise from the bottom · Four rows just inside the faces

[Wheel](map.png) · [Continuous photograph](continuous.png) · [First readings](first.tsv) · [Setting and gaps](context.txt) · [Ink positions](positions.tsv)

**All four rows appear to end with G63.** The book gives A that reading and B, C and D G54. I would test the four endings together while preserving uncertainty about C. There is also a likely G54 *within* C. Its fine lower tail provides a useful comparison. This changes which repetitions can be tested. The marks themselves do not establish a word meaning.

## Photographs

The sector views turn the outside of the wheel to the top. Each short row sits on the centre side of a face. The sectors preceding A and following D remain visible. Original rectangles give x then y in TIFF pixels. The detail rulers use local pixels. [Stroke notes](first.tsv) include the nearest visible gaps, alternatives and local rectangles for each position. [Mapped rectangles](positions.tsv) give their TIFF equivalents alongside the book's boxes.

| Sector and detail | Original rectangle | Book ink | What distinguishes this row |
|---|---|---|---|
| [A](A-sector.jpg) · [upright](A.png) · [raw](A-raw.png) | 3601–3767, 1914–1990 | [121109001–004](../../parallel/index.html#121/2/121109001) | Two stems appear to cross the low bar in 121109002. Both outer cups belong to this crossing. The high tips are hard to trace against the red crescent. At 003 the thin right descent seems to turn left. |
| [B](B-sector.jpg) · [upright](B.png) · [raw](B-raw.png) | 3386–3610, 1839–1974 | [121113001–006](../../parallel/index.html#121/2/121113001) | The first pair of shafts at 002 has a pale left loop, G3b. The markedly darker second pair at 004 has a pointed, filled left spur, G3u, possibly G3a. Both right loops are visible. |
| [C](C-sector.jpg) · [upright](C.png) · [raw](C-raw.png) | 3229–3378, 1680–1853 | [121118001–006](../../parallel/index.html#121/2/121118001) | Opening ring has a small break. At 002 a left loop around a light centre has a slight interruption at its top, G3b likely. The right loop is broader. A loop with a diagonal tail intervenes between two rings. |
| [D](D-sector.jpg) · [upright](D.png) · [raw](D-raw.png) | 3176–3254, 1446–1603 | [121123001–006](../../parallel/index.html#121/2/121123001) | At 002 the left tip is free, G3a, and the small right eye reaches the ochre outline. The low form at 005 has a projecting leg, unlike the rounder form at C 005. |

## Comparing the ink with the book

[Four endings above two internal forms](checks.png) · [Tall tips](compare.png) · [A and D in quarter turns](orthogonal.png)

- **Endings.** At 121113006 the foot extends down from the junction, and a curve goes right and up, then back left to a free tip. At 121123006 the foot is more upright and the curve reaches farther left. Neither shows a convincing crossing or down-left tail. At 121118006 the upper arc is short and interrupted. Lost ink could conceal a loop. A clear return to the base and a separate diagonal below would favour G54. The ruling crossing 121109004 complicates its upper curve.
- **Internal comparison.** Both 121118004 and 121123004 are G64 in the book. At 121118004 I see an upper eye, a short right spur and a diagonal continuing down left past the low forms, favouring G54. The putative lower pocket would have to be open. At 121123004 the lower pocket is visible with its own rim, supporting G64. The difference in the tall left tips earlier in these two rows should also be retained. The book has no variant tags for those tips.
- **Divisions.** The book gives one run to each window. The change in ink and roughly 9 px between low bodies at 121113003–004 make a division possible, though the gaps on either side of the next pocket are similar. The 10–12 px gaps before the last hooks of A and C are also inconclusive. The next sector after D begins only about 20 px away but with a step down and another face. No independent short slants are evident. G13 was kept whole and no G13 occurs. No held cases, aliases or split positions occur among these 22 locations.

## Record

I had previously seen this wheel, including the inner rows and their indexed positions, during a review of the layout outside the faces. This is a new close reading with possible prior exposure. I did not consult earlier results for the targets. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. I [froze](first.sha256) the first observations before checking [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [held cases](../../dictionary/10-review/visual/symbols/current/held.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [original positions](../../parallel/data/121.js). The book remains unchanged.

Yale University Library, Beinecke MS 408, f67r, scan 121, ordinary colour TIFF 1006194, retrieved 2026-12-18, archive-01 ms408-032.tar.zst. [Local copy](../../../images/121_67r_1006194.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006194) · [Source record](source.csv) · [Register](../../dictionary/10-review/corpus/sources.csv#L122) · [Index](../../../index.csv#L122). Verified SHA-256 `a4388bedf4a8466b8d7c62130caa93a7ba7ec6b86b021cb3182a8fd8fc8e220b`.

Run [views.py](views.py) then [compare.py](compare.py) with Python 3 and Pillow. The four rotations are 179°, 202°, 233° and 265° about the window centres. Upright views use bicubic interpolation, the comparison of endings uses nearest-neighbour sampling, and raw views retain the original orientation with 18 px of surroundings. These renderings show the same ink.
