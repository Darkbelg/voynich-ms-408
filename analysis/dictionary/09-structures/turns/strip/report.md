# A single exposed row on f86v

The narrow vertical strip at the far left of Yale orders 168, 170 and 172 shows the same physical surface as the row nearest the central crease on the right panel of 157, identified by Yale as part of f86v. Count this as one passage. Only 157 shows the adjacent rows unobstructed. The other views give a second look at some strokes under different light. They add no independent textual parallel or reading.

## Visual evidence

[Raw notes](observations.md) · [Continuous clockwise comparison](whole.png) · [Detail with adjacent marks](near.png). Within each block the order is 157, 170, 168, 172. All coordinates here are original (x,y) pixels from the top left. In these clockwise views the original bottom is at left.

The paired tall strokes in [the detail with crosshairs](cross.png) match down to the widening and turn at the foot of one stroke. The small closed shape beside them and the low adjoining curves are visible together in the first two photographs. Across the next two, the covering leaf cuts farther into them. Crosshairs from left to right mark (2470,1280), (513,1253), (305,1199), (284,1182). In the last view this is a projected position at the occluding edge, not an intact mark. Each panel is a 150 × 235 px original crop beginning 75 px left and 118 px above its crosshair, doubled without smoothing. A patch at (2457,1277) in 157 peaks at (501,1251) in 170, so the two supplied positions are in the same cluster, offset slightly within it.

A scribe might repeat a group. That would not account for the two unequal dark specks, diffuse stain, green fleck and tiny dots preserved in relation to that group, much less the drawings at both ends. [Unrotated ends](ends.png) show the nested curves with blue touches and the double bend beyond the tall pair. Columns in the same order start at x2220,280,70,50 respectively, each 375 px wide. Upper panel starts at y100,90,50,35 and lower at y2800,2790,2750,2735, each 620 px high.

| Landmark or vicinity | 157 | 170 | 168 | 172 |
|---|---|---|---|---|
| Blue and nested curves | 2420,508 | 477,490 | 270,444 | 252,428 |
| Unequal specks | 2386,1137 | 437,1114 | 229,1061 | 207,1044 |
| Upper part of paired strokes | 2441,1292 | 486,1266 | 278,1211 | 256,1194 |
| Middle stretch | 2426,1845 | 480,1815 | 266,1755 | 241,1737 |
| Green spot at fold | 2360,2552 | 428,2512 | 213,2444 | 185,2424 |
| Tall pair at end of row | 2433,3023 | 509,2975 | 287,2904 | 256,2884 |
| Double bend vicinity | 2395,3258 | 481,3203 | 254,3130 | 223,3109 |
| Faint diagonal hatching | 2425,3500 | 516,3438 | 286,3364 | 253,3344 |

## Checks and limits

[Measurements](matches.csv) and [script](measure.py) use the local TIFFs. The table gives patch centers, not stroke endpoints. Every 100 px from y300 to y3500 on x2425 in 157, plus selected details and controls, I matched 48 × 64 px patches after subtracting an 11 × 11 local mean from grayscale values. The script searches ±55 px horizontally and ±78 px vertically around rough scale and shift estimates. It records the highest normalized correlation r and the next highest outside a ±10 px square around the peak. These are local comparisons, not probabilities. Windows overlap at selected details.

- For (2470,1280) against 170, r is 0.845 versus 0.306 elsewhere in the search. For the upper part at (2441,1292), r is 0.784, 0.755 and 0.701 respectively against 170, 168 and 172. Near the end at (2433,3023), the corresponding values are 0.817, 0.809 and 0.729. The drift is real. At x2425, y700 maps to (469,681) on 170 while y3500 maps to (516,3438). A single translation will misalign the ends.
- The match extends through the writing and both illustrated regions. Scores are weak on the nearly blank upper tip at y300–400. At y600 on 170 a local maximum at (496,642) breaks the trend and almost ties another (0.200 versus 0.194). The margins, seam shadows and frayed fibers change with position. I cannot register every pixel to either extreme.
- Across the strip the match stops. The adjacent row around (2525,1280) on 157 has no convincing counterpart in the later views. Its best score on 170 is 0.218 at an inconsistent offset. Likewise (2460,2910) matches strongly on 170, but the best scores in 168 and 172 jump to the wrong part of the row. The occluding edges explain those failures. The separate green stain on the overlying sheet near (598,2792) in 170 is not the green spot in the table. These images do not establish the identity of every overlying leaf or the boundaries of individual written signs.

## Existing sources

Yale labels, original URLs and checksums from [index.csv](../../../../../index.csv), data rows 157, 168, 170, 172. No new external sources.

- Order 157, 86v (part) (part of 85-86 foldout) [offline TIFF](../../../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) · [Yale 1006230](https://collections.library.yale.edu/download/tiff/1006230)
- Order 168, 93v [offline TIFF](../../../../../images/168_93v_1006239.tif) · [Yale 1006239](https://collections.library.yale.edu/download/tiff/1006239)
- Order 170, 94v and 95r [offline TIFF](../../../../../images/170_94v_and_95r_1006241.tif) · [Yale 1006241](https://collections.library.yale.edu/download/tiff/1006241)
- Order 172, 95v [offline TIFF](../../../../../images/172_95v_1006243.tif) · [Yale 1006243](https://collections.library.yale.edu/download/tiff/1006243)
