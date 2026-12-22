# How the observations were made

## What the sample contains

On 17 December 2026 I fixed the two new passages and the search area in [selection.md](selection.md) before inspecting the images. I used the five earlier [card rectangles](../cards.csv) without reading the earlier judgments. Two were fixed windows, the others labelled near, wide and stack. My choices within those windows were purposive. The earlier cards are a challenge set. The two new pages also come from the densely written late part of the book. “Fresh” means selected without using the earlier readings or any transcription for this study. It does not imply these pages have never been studied.

The book is Beinecke MS 408, Yale University Library. [Image index](../../../index.csv), [local manifest](../../../manifest.json), [Yale manifest](https://collections.library.yale.edu/manifests/2002046). The [source ledger](sources.csv) gives each full TIFF path, Yale image ID and download URL, local archive date and SHA-256, with the corresponding field origin, size, path and SHA-256. The archive files and index are dated 17 December 2026. I used those existing copies on that date. No later download or separate image revision was needed. No new outside material or transcription was used. The [local multispectral coverage list](../../../multispectral/README.md) contains none of the seven faces.

All coordinates are original pixels from the top left, zero based, right and bottom bounds excluded. [Site sheet](sites.csv) uses field coordinates, with target reasons recorded before dispatch. [Location key](locations.csv) gives the TIFF centres, rectangles and checksums for both views. [Extra views](extra-views.csv) records each survey window and enlargement. The 110 × 96 detail windows are magnified threefold by copying pixels. The 488 × 312 wide windows are at native scale and centred on the same ink. Both come from the TIFF, so even at an edge of an older field the surroundings remain available. Full fields A–E are the supplied PNGs. F and G span the full width from the top to y = 1200. No contrast change, trace, label or grid is drawn on any source window. [prepare.py](prepare.py) confirmed all seven TIFF hashes and that the seven fields equal the corresponding TIFF pixels.

## Continuous sample

Rows are indexed from the top of the main writing, using the runs of small bodies. On F the decorated bar high above the first run was kept in view. It was not counted as another body row. Approximate body levels in the selected x range are 520, 593, 660, 720, 780, 890 on [F](context/F.png) and 250, 310, 370, 438, 498, 550 on [G](context/G.png). They vary across each line. These are row positions, with no assumption about reading order. Both pages retain the seventh row and further neighbours.

| Interval | f105r F, nearest | Same interval open comparison | f112v G, nearest |
|---|---|---|---|
| 1 to 2 | [10](wide/10.png) | — | No tall upright or loop in this interval in the chosen strip |
| 2 to 3 | [23](wide/23.png) | [02](wide/02.png) | [04](wide/04.png) |
| 3 to 4 | [14](wide/14.png) | [25](wide/25.png) | [12](wide/12.png) |
| 4 to 5 | [07](wide/07.png) | [17](wide/17.png) | [21](wide/21.png) |
| 5 to 6 | [19](wide/19.png) | — | Only low or curved ends, no qualifying tall upright or loop |

These are visual choices of close approaches, not a computed minimum. I used the leftmost apparent meeting in a tie, including 10 rather than the meeting further right at about (995, 550). I took the faint side branch at 10 as a possible second participant, leaving open whether there was a lower form. This inclusion is consequential. Without it there is no disagreement about row grouping. At 21 the left edge of the taper reaches the x = 1199 boundary. The adjacent darker core runs just outside it. Dropping this boundary case removes one agreed gap. On G the main writing starts around x = 1000 in the top rows. I kept x = 200–1199 fixed and did not move right to fill empty intervals. The search strip did not limit either reader's context.

The three deliberately open comparisons are a single set, not one matched control per target. In F the next suitable open tall loop to the right of 10 is in the next interval at 02. Sites 25 and 17 lie to the right of 14 and 07 respectively. There is no separate added control for every site. In G the selected examples already have space between parts. They remain in the nearest group. Even with the three open controls removed, the readers found four meetings and four gaps at the eight fresh approaches. They placed seven on separate rows and split on 10.

## Reading protocol and limits

Two fresh, task-only Codex sessions requested at low reasoning effort received the same [sheet](instructions.md) and images, with opposite viewing orders. Each was instructed to save the complete first pass and recognition note before seeing the second view and to use both for its second decision. They were given no earlier conclusions, external readings or transcription, and had no communication with each other. The project identity was apparent. Both recognized the script, neither reported recognizing a specific example from prior exposure. Both noted the visible number 105 once they saw F and recognized overlapping neighbourhoods. These are independent assignments to the same model family. The many repeated shapes, common rubric, and overlapping windows preclude treating decisions as independent human trials. The initial scores also compare different fields of view and scales. There is one reader per order and the second look cannot erase the first.

| Order | First calls | Recognition | After both views | Recognition |
|---|---|---|---|---|
| Detail then context | [TSV](detail-first/first.tsv) | [Note](detail-first/recognition-first.txt) | [TSV](detail-first/second.tsv) | [Note](detail-first/recognition-second.txt) |
| Context then detail | [TSV](context-first/first.tsv) | [Note](context-first/recognition-first.txt) | [TSV](context-first/second.tsv) | [Note](context-first/recognition-second.txt) |

The two assignments ended before the earlier readings were opened. There was no adjudication that replaced a response. [compare.py](compare.py) produces the [literal paired decisions](comparison.csv) and [cross-tabulations](counts.txt). A common question mark is exact agreement to defer. A definite shared call excludes both ? and X. Site 15 was designated a layout check in advance and is reported separately from the other 24. No threshold or earlier opinion labels a correct answer.

## A check on faint ink

After collecting decisions I asked whether a continuous dark path survived a change of contrast rule. This is exploratory. The [hand-placed probes](probes.csv) are pairs of points in the magnified details, one on each relevant part, excluding 15. [probe.py](probe.py) maps each to the darkest green-channel pixel within two native pixels in x and y. It searches only the bounding rectangle of those two endpoints, expanded by 8 px horizontally and 4 vertically. The green channel is one brightness proxy for this brown writing. It cannot identify pigment, reconstruct a pen lift or distinguish surface loss from a gap.

Take the local 90th percentile green intensity as light and the lighter of the two dark seeds as dark. Count a pixel as dark at a quarter of that range below light, then at half the range below light, rounding cutoffs down. At each setting find the least number of brighter pixels that must be traversed between the seeds, with and without diagonal steps. [Results](pale-steps.csv) include both native seed positions, intensities and cutoffs. A zero means at least one path remains. Positive values measure the cost of the best path under that rule, not literal physical widths or counts of pen lifts. A fade anywhere along the selected path can break it.

* All 11 jointly seen gaps cost at least one pale step even under the looser rule with diagonals allowed. The least clear is [23](detail/23.png), with 1 then 4. The open comparison [17](detail/17.png) costs 2 then 5.
* All 12 jointly seen contacts have a path at the loose setting. Nine retain it at both settings with either neighbourhood. [13](detail/13.png), [14](detail/14.png) and [16](detail/16.png) lose it at the stricter setting, costing 2, 10 and 11 pale steps with diagonals. In particular this can reflect a faint shaft above a dark junction. At [05](detail/05.png) the readers split between gap and unclear. The measure changes from 0 to 1.
* Restricting attention to the nine most stable contacts leaves eight shared two-row groupings and the unresolved 10. Thus even a robust dark connection cannot decide the grouping.

## Earlier card notes

I compared the older [first](../readings/one.md), [second](../readings/two.md) and [third](../readings/three.md) notes only after the two passes were saved. Their coordinates refer to the supplied PNGs. These were open comments, without the new scoring sheet or fresh pages. Their agreement is useful context. They are not three extra scored trials.

| Field | What the older readers picked out | Implication for this test |
|---|---|---|
| A | All keep the oval near (295,450) above the bars and the small double loop near (305,665) with the lower run. One describes apparent contact. | 18 has a gap. At 05 row placement survives a disagreement about a pale break. |
| B | All keep the cross and oval near (200,205) above the small double loop near (200,260). All mention a second diagonal trace from around (365,205) to (335,260). | The vertical is 13. Site 03 samples a different, higher junction near (365,196). The whole diagonal was not independently scored. |
| C | All place the long frame in the principal row. The small bodies between its feet and the coloured tips complicate any internal division. | 15 checks height in a single row. It cannot validate a cross-row sign. |
| D | All leave the small loops above and associate each barred shaft with the following low run. The second explicitly considers a spanning construction at both. | 01 and 22 repeat. The earlier hesitation about a deliberate link remains material. |
| E | All place the curl above the barred stem near (380,520), and the stem with the lower run near y = 590. A shared flourish was suggested. | 11 can bridge two row positions even away from a new star. The margin alone cannot settle it. |

No novelty or decipherment is claimed. This is a local repeatability check. For offline use open [the report](report.md) or [the illustrated comparison](chart.html) directly. The recorded images, calls and tables need no software beyond a local viewer. The scripts use Python 3 and Pillow 11.3.0 and resolve paths relative to this folder.
