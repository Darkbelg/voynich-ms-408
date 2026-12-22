# Following the same shapes through a change in spacing

[Find by stroke](../index.html#profiles/---K--/0/0) · [Continuous readings A](rows-a.md) · [Continuous readings B](rows-b.md) · [Predictions](performance.csv) · [Results by scan](by-scan.csv) · [Outstanding by scan](remaining.csv)

## Read three rows

Start in the [sixth row of the upper block on f83v](152-423.png), by the spotted tube ([local TIFF](../../../../images/152_83v_1006225.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006225)). Compare the [fourth row](157-476.png) and the [fifth from the foot](157-2380.png) in the left column on the f86v foldout ([local TIFF](../../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006230)). Coordinates use the original top left origin. The rows rise to the right. Follow increasing x only as a way to align the photographs.

**The best match crosses a change in spacing.** Both fresh readers singled it out away from the points they were given.

1. At [f83v x1166–1398](../index.html#entry/outlines-bars/0) follow a small round, two tall shafts joined high with loops on both sides, a low arch and crossed eye. About 10 pixels beyond the eye a little raised hook lies above two low curves with a common top. There is a further open bend, a stack of loops and a falling eye. A fine oblique stroke runs down towards the line below.
2. On [f86v x1232–1493](../index.html#entry/outlines-bars/1) near y2580 the same order runs through the raised hook and the two linked curves. The interval before them is nearer 30 pixels. Now a small round replaces the open bend and there is no drop after the stack. Compare one window [G7.3](../index.html#map/152/G7.3) with two windows [G43.6](../index.html#map/157/G43.6) and [G43.7](../index.html#map/157/G43.7). A search requiring one box on each page would miss the longer resemblance.
3. On [that same lower row](../index.html#entry/outlines-bars/5) a pointed loop with a long descent and thin arm to an oval occurs twice, near x1528 and x1719. The first leaves about 15 pixels before the tall pair, low bends and fall. The second has another round, stacked lobes and a fall instead. At [x882 and x1050](../index.html#entry/outlines-bars/6) the tall pair follows a falling eye. The first continuation turns up and the second forks and trails down. One can vary either flank without losing the high pair.
4. Return to [the upper row on the foldout](../index.html#entry/outlines-bars/3). After a hooked bar, crowded bends and falling loop, two pointed starts at x896 and x1061 each lead to an oval and high pair. One takes a falling eye, the other an open bend, three short slants and a broad return. On [the right of the f83v row](../index.html#entry/outlines-bars/7), the starts near x2148 and x2476 have a round and an arch respectively before a crossed eye. Between them the low span, bend, stack and drop recur without a clear hook.

See all three continuous selections on [83v](../index.html#entry/outlines-bars/9), [86v above](../index.html#entry/outlines-bars/10) and [86v below](../index.html#entry/outlines-bars/11). The forecast suggested inspecting the starts of these rows, where [the apparent match](../index.html#entry/outlines-bars/2) is imperfect. A stack on 83v gives way to crowded bends on the foldout. [One row higher](../index.html#entry/outlines-bars/8) than the lower comparison is a better counterpart, with an extra initial fall. Readers worked without the forecast, after scoring. Both saw the same scans. Their descriptions support a resemblance, without providing a new independent test.

The common stretch could be made of two recurring smaller stretches often placed next to each other. We cannot yet tell whether the different gaps affect its function. The [arms and crossings](contact/report.md) supply a separate reason to retain overlapping cuts. The [hidden shaft](return/report.md) gives a more reliable prediction within an outline.

## What could be predicted?

The [preselected comparison](lock.md) uses surveyed pages outside all original reserves. Every fifth eligible scan was left out of fitting. Of 5,414 training pairs, 4,354 had two usable, resolved readings. In evaluation **1,286 of 1,645** were usable on 31 of 33 scans. Scan 7 lost all 29 pairs under the cut rule. Scan 114 had none eligible. We kept both in the [per-scan table](by-scan.csv). Each pair uses consecutive ordinary proposals and a gap of 0–60 pixels on a local guide. No window is used twice for the same forecast. Layout means a coarse block of scans. The gap model adds three width ranges. See [exact rules](scoring.md), [location pairs](pairs.csv) and [every guess](guesses.csv). Open either box in the map for the four comparisons.

| Target | Pooled | Layout | Other edge | High pair | Both features |
|---|---:|---:|---:|---:|---:|
| Right edge within first window | 544 | 556 | 579 | 583 | **629** |
| Left edge within first window | 326 | 364 | 375 | **445** | 441 |

| Target | Pooled | Layout | With gap | Facing edge | All three source features |
|---|---:|---:|---:|---:|---:|
| Left edge in next window | 389 | 393 | 400 | **451** | 408 |
| Right edge in previous window | 544 | 556 | 553 | 587 | **595** |

These are correct first guesses on the same 1,286 pairs. Within a window, using both features helps predict the right edge. For the left it loses four to the high pair alone. Mean loss in bits, which penalizes confident errors, favours the combination in both cases. Across a gap, using the facing edge lowers that loss in both directions, from 2.706 to 2.637 and 2.172 to 2.098. Supplying the full profile makes loss worse than the facing edge alone in both. Allowing possibly clipped cuts adds 180 pairs. The facing edge then scores 504 against 446 going right and 682 against 596 going left. These comparisons do not determine direction.

There were [15 scans with a gain](transfer.csv), 6 with a loss and 10 ties for the next left edge. On [83v](../index.html#map/152/G7.1) the facing edge scored 36/69 against 21/69 for layout and gap. On the [upper foldout row](../index.html#map/157/G6.3) it got two of five and on the [lower one](../index.html#map/157/G43.1) zero of five. These rows were selected after scoring because several guesses changed there. Neither the sampling nor the observations conceal the neighbouring windows from the readers. The targets are coarse visual judgments, not restorations of covered writing.

### Which endings matter?

After scoring I compared a loop with a long fall against a rising return. The [next angular descent](../index.html#profiles/--DK-A/0/0) appeared in 113/544 after falls against [10/354 after returns](../index.html#profiles/--UK-A/0/0). The links show wider search results, including the training scans. On f83v the difference is 21/35 against 0/10. On scan 157 it is 5/55 against 1/32. A bar still follows the fall more often overall than the angle does, 129 against 113.

A [follow-up](check-angle.py) compared both endings within the same scan and gap range. Across 52 such strata the fall led more often to the angle in 21, equally in 29 and less often in two. Giving each stratum equal weight gives 11.9% versus 1.4%. In the separate second readings wherever both judgments were usable, including fitting scans, the corresponding averages are 21.5% and 9.9% in 62 strata. See [counts](angle.csv). The effect survives that check but its size changes. It may reflect selection by spacing or writers’ layout habits. This specific contrast was chosen after seeing outcomes.

### Could this just be what the row contains?

In the [smaller flank study](../flanks/report.md), all five left edges on one row were falls. Every arrangement gives the same number of falls facing angles on that row. The same objection applies here. I [calculated the average over all rearrangements](within.py) of the facing sides within each guide. In each row multiply the number of falls by the fraction of angles. Sum over rows. The comparison asks whether it matters which opening an angle faces.

Across 1,286 evaluation pairs the [observed 113](within.csv) compares with 90.17 expected given the rows, or 95.83 if we also keep each opening in the same gap range. In the latter comparison only 55 row and width combinations permit a change, covering 143 pairs. Of these combinations 46 have more matches than expected and nine fewer. Restricting the competing endings to rising returns leaves 27 combinations, 25 above and two below. For second readers across both partitions the equivalent count is thirteen above, one tied and one below. See [the intervals that can change](within-rows.csv).

The difference is concentrated in a small part of the material. The [f83v row](../index.html#map/152/G7.1) has three falls and two angles in five trials. They coincide twice, against 1.2 expected by rearrangement within the row. The lower foldout row has only one angle as a target in the five trials and no coincidence with its three falls. A guide can pass through several stretches of ink, and a single observer saw both sides. These selected contrasts need a check without map boxes. See [independently marked openings](light/report.md).

### Does immediate copying explain repetition?

Of [1,930 overlapping triples](triples.csv) on evaluation scans, 1,441 had three clear profiles. The first and middle agreed in all three features 63 times, the middle and last 56 times, and the two outside windows 70 times. [Including clipped cuts](repeats.csv) gave 69, 59 and 74 in 1,645 triples. There is no excess next door here. This coarse comparison can miss changed interiors and repeats spanning a different number of cuts. It neither explains why the rows repeat nor excludes copying with changes.

## How to use the stroke index

The [reader guide](read.md) distinguishes the two visible edges, projections at a high pair, and the condition of a cut. Try changing one filter or [compare disagreements](../index.html#profiles/----c-/0/0). Each result links to its original location, reading sheet and reader notes. The next-edge filter follows adjacent map numbers only. The predictions use a narrower list. Edge names refer to the displayed ink, irrespective of writing direction. Several pairs in a window, a tail entering from above and a raised hook can defeat this shorthand.

* [All 21,102 windows](observations.csv) on 167 scans received a reading. The 704 sheets use original TIFF pixels with surrounding ink, reduced where needed to fit. First readers marked 17,674 cuts usable, 1,988 possibly clipped, 844 possibly combined, 219 possible drawing and 377 doubtful. Pink dashes flag the last four conditions on the map. A usable view can still have an unclear edge. Several reader sessions disconnected and replacements read only missing sheets. Reader identities stay attached to each window.
* [Second readings](agreement.csv) cover 2,100 windows. They agree on the left in 1,936/2,077 clear pairs of judgments, the high pair in 2,027/2,056, the right in 1,846/2,075 and the cut in 1,843/2,043. All four agree in 1,491 of 1,998 fully resolved cases. Counting all cases including matching uncertainties gives 1,509 exact matches and 591 differences. See the [confusion table](confusion.csv). Readers differed on standalone curls, clipped tails and how to reduce several tall forms to one observation. Reader batches follow scans and may imitate differences between sections.
* [Per-scan readings](scans.csv) describe the frozen sample. The [current open ledger](remaining.csv) separately accounts for 29,019 windows without a named overlap. Of these 16,431 have a usable first cut, 3,260 have a flagged cut and 1,604 have a turned review. There are also 6,995 in original blocks, 47 control views and 682 cautions outside the original blocks, including 14 profile and 26 turned views. No additional unclassified remainder. These categories allocate work, not signs. No proposal is accepted by default.
* Fourteen manual views gained warnings after sampling. They are M1 on 11, 25 and 48, M2 on 21 and 23, R7–13 on 75 and R17–18 on 157. They remain visible as cautions. None enters the automatic pair test. Only search and review presentations are counted. The underlying leaf and a second exposure cannot supply two witnesses. For rotated and circular comparisons use the [separate turned study](../turns/report.md).
