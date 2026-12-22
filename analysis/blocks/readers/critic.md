# Audit of the boundary experiment

I checked the [plan](../design/plan.md), [nominations](../design/choices.json), [row assignments](../tests/lines.tsv), [scores](../tests/results.tsv) and [transfer](../tests/transfer.tsv). The association with physical restarts holds. It gives us places to compare passages. It leaves the writing's meaning open. The extra contrasts below are exploratory.

## What survives

- Both selectors chose the same G7. The six faces on ff. 111–113 give 36/87 versus 11/200. They are a subset of the nine held faces and cover three leaves. All share the same visual inventory. The [colour control](../tests/blind.tsv) reproduces the classifications of all 128 later stars. All 119 within-face pairs switch. The [shuffle](../score.py#L80-L114) correctly conditions on page totals and fixes disputed cores. Alternating content would give the same result. Equal median distances of three rows do little to distinguish uses.
- A star can be closer to the end of one row than to the small writing of the next. On [f111v](../../../images/196_111v_1006267.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006267)), x424–1024 y1450–2320, the pale centre at y1658.5 falls beside row 28. Row 28 ends at x1327. The high return of row 29 reaches up to y1656. Both alignments are plausible. The [whole-page readers](../tests/context.tsv) used initial shape and gaps in their decisions. The score counts 27 uncertain proposals among controls and includes two unstarred breaks, 199 row 25 and 205 row 31. Its 42/60 versus 1/234 cannot independently validate G7.

## Where layout matters

- On [f112r](../../../images/197_112r_1006268.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006268)), compare x1000–2260 y250–1510 and y1550–3000. The upper right margin is farther in. The page-wide rule calls every row from 2 through 21 short. This face supplies 20 of the 37 apparent false alarms. Here the contrast reverses, 4/11 versus 20/33. See [face scores](../tests/pages.tsv) and [uncertain joins](../../dictionary/10-review/visual/coverage/197.txt#L32-L40).
- After short rows, G7 occurs at 40/62 assigned stars versus 12/37 other starts on held faces, but 55/101 versus 16/30 in development. Elsewhere on held faces it occurs at 7/57 versus 5/266. Star specificity is uncertain.
- Height and overhead clearance leave width uncontrolled. Among 652 [earlier transitions](../tests/transfer-rows.tsv), 17/24 restart G7s exceed the widest other initial group (112 pixels). None has a non-G7 counterpart on that face within 10 pixels in both first-box dimensions. [Group definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv#L8) allow considerable variation. Compare the long span on [f116r](../../../images/205_116r_1006276.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006276)), x270–523 y1910–2037, with x294–399 y2326–2390 after a nearly full row. Neither has a star.
- Interior recurrence also tracks space. Among held G7 boxes after position six, 70/92 on star rows and 22/54 elsewhere start at or beyond the previous right endpoint. Inspect these against equally open spaces before inferring a formula.

## Follow-up on the early pages

The [width comparison](../tests/width.tsv) counts interior positions with five guides on both sides. One row of [f41v](../../../images/082_41v_1006155.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006155)), x580–2630 y2180–2605, contributes seven G7s beside a plant. Giving each [eligible row](../tests/all-rows.tsv) at most one hit still gives 24/65 versus 30/839 on early faces. Compare [f46r](../../../images/091_46r_1006164.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006164)), x180–2380 y560–1280. Rows 6 and 9 open with paired shafts, 11 with one. All three show repeated high returns farther along, including under previous writing. This is worth testing across the row. The [first-position result](../tests/replication.tsv) covers six early leaves, falling to two on unbroken pairs and three on clearance-matched pairs.

## Implementation

The [inside search](../study.py#L102) admits a two-sign suffix on short rows, e.g. 201 row 3. Only controls are affected in either mode and no suffix can match the chosen triple. Uncertain sequences count as non-hits. The held transition is fully observed on 114/119 versus 267/303 rows. Even granting all five missing positives cannot rescue the chosen transition.

[Yale source index and SHA-256](../../../index.csv) · [Local retrieval records](../../grounding/sources.tsv)
