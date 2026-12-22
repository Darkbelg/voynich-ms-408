# What lies beyond the regional boxes?

I wanted to know where a survey could lose writing. A large rectangle around a paragraph includes its gaps, while a clipped strip of another leaf can fall outside every rectangle. Treating every unidentified trace as a missing sign would give a misleading answer.

[The automatic list](outside_regions.csv) groups 107,481 eligible components with bounding-box centres outside all reader regions into 11,423 occupied cells. The [algorithm](gaps.py) uses a grid of 400 × 320 original pixels anchored at the TIFF origin, clipped at panel boundaries. These are isolated image components or clusters including picture details, lettering and dirt. Their positions remain available in the original trace tables. All cells retain the automatic status of the underlying pass. The visual check below is a separate layer.

## Selection and direct review

I took the densest cell on each of the 24 highest scoring scans. Then I ranked cells by the count of components assigned to a shape centre used by any decimal example in F01–F24. I again took one cell per scan for 24 scans, excluding already selected cells. Ties follow file order. The [selected cells](gap_selection.csv) run in plate order, left to right then down. The selection favours large and legible groups. It cannot test recovery of faint isolated marks, handwriting at a different angle, or missed signs inside an existing region. Each selected cell was seen at original pixel scale. A cell can also include strokes within an existing box.

- [1–12](audit1.jpg) show scallops, hatching, circles on a plant, leaf margins, flower edges and diagram textures. The close rings at 4 and curved feet at 1 are good false matches for simple written shapes.
- [13–24](audit2.jpg) show roots, branches, clusters, serrations and interior hatching. At 18 on f7r I expanded the view. Short diagonals recur along several blades radiating from a common centre. I see no separate text run in this group.
- [25–36](audit3.jpg) include three gutter views with writing at 28, 29 and 32. The remaining nine look like parts of drawings. The two rows of short strokes in 25 follow coloured contours.
- [37–48](audit4.jpg) include three gutter views with writing at 39, 43 and 44. The other cells are dominated by drawings, including the outlined tubes in 38. The loops on the painted form at 37 are a useful check against taking repeated lobes alone as writing.

## Six gutter views

| Cell | Scan and side | Reading |
|---|---|---|
| 28 | 193 · 108r | Narrow ends of rows at far left, across binding from the star. On 107v the same pair of barred tall stems, then a short row ending with paired posts and two lower rows with stacked loops, occur in order. |
| 29 | 195 · 111r | The paired high forms, small falling curves and line endings match the right of 194, f108v, around x2200–2480, y620–1020. The number jump does not separate the two visible faces. |
| 32 | 205 · 116r | At left, short ends of rows match 115v. The gap, isolated hook above a ruled stroke and hole with a loop above it occur in sequence. At right, holes break through the main text. |
| 39 | 187 · 105r | 104v matches the two short slanted endings, the broad blank interval, a mark at the edge and the next four trailing curves. |
| 43 | 197 · 112r | 111v matches the paired shafts with cap and double loop, then a row with two similar tall pairs and a detached arch between. A star and row beginnings on the main surface. |
| 44 | 199 · 113r | Compare the leftmost strip of [199](examples/stack.png) with the right ends of rows on [198](examples/facing.png), f112v. The stacked loops, long trailing turn and tall paired forms recur in order. A star from the opposite side also shows on the right of 198. |

After expanding the four less clear passages, I regard all six as probable partial repeats. The [comparison boxes](overlaps.csv) use x, y, width and height in original pixels. These judgements apply to the strips, never to the entire scan. Reader 10 already identified these strips as excluded from the main blocks. Do not assign their writing automatically to the folio named in the scan heading. I found no clear new independent inscription in these 48 cells. This says little about the other 11,375 cells. For the crossing strokes in and near 44 see [the report](report.md) and F55 in [the viewer](index.html).
