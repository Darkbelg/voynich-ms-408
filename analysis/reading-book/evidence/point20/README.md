# The dot on f116r, line 20

**Keep the space open to testing. Give the dot no independent weight as punctuation.** On [f116r](../../../../images/205_116r_1006276.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006276)), inspect x1200–1540, y1200–1450. A small dark point at (1380,1310) falls between the loop with a diagonal tail (205021033) and a small enclosure (205021034). Its position near the middle of the 23 px box gap and at body height makes a divider plausible. The [reading book](../../../../analysis/reading-book/index.html#205) already proposes a space there. No word or sentence becomes readable from the point.

The darkest pixel is RGB (34,19,1). At green ≤120 the spot occupies 11 pixels in a 3 × 4 box. The nearest dark pixels in the left and right boxes are 22.8 and 10.2 px away from that centre. **The right loop of the two shafts below is closer**, 7 px to (1380,1317) in 205022032. This order holds at 95 and 145. Five pale rows separate point and loop. No connecting stroke, visible path of droplets or spreading stain identifies its origin. A stray drop, a small surface defect or a deliberate mark by the lower loop remain possible. Colour and proximity cannot settle this.

## Comparisons

- On f116r see (475,886) between 205013007 and 205013008, almost centred in a 33 px gap. At (1754,2977) a flatter spot falls between two rings, 205047037 and 205047038, again with a tall loop below. On [f115v](../../../../images/204_115v_1006275.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006275)) compare (1183,1294) between 204018013 and 204018014.
- On f116r compare (624,1713) beside the shaft inside 205028008, (1070,627) above 205009024, (1814,1446) above 205024043 and (2101,1908) on blank parchment. Of ten positive gaps between runs ending in G54 and starting in G87, only the target has a qualifying spot. See the unmarked interval at (680,1047) between 205016012 and 205016013.
- A recurring dot at a specific boundary in fresh passages, with a clear excess over nearby vacant areas and without dependence on a loop below, would support a reading.

## Repeat the count

Run [dots.py](../../../../analysis/reading-book/evidence/point20/dots.py) with Python 3 and Pillow. It checks the TIFFs and writes [all 98 candidates](../../../../analysis/reading-book/evidence/point20/spots.tsv). Include [f115r](../../../../images/203_115r_1006274.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006274)) for a third dense page. [Source records](../../../../analysis/reading-book/evidence/point20/sources.tsv) give Yale University Library IDs, archived retrieval dates, versions and SHA-256 hashes. Coordinates are original pixels from top left.

The screen excludes the outer 160 px by centre. Eight-connected patches with green ≤120 must include green ≤70, contain 5–28 pixels, span 2–7 px on each axis, fill at least half the rectangle and have four clear pixels around its box. These exploratory limits use the target's scale. They can miss faint marks or include broken ink. Use the darkest pixel as centre.

Use the [book’s run boxes](../../../../analysis/reading-book/readings.js), retaining split parts and aliases as supplied, G13 expanded. Test positive horizontal intervals between consecutive runs on each line. Take ±12 px around the median vertical midpoint of the three nearest boxes at most 30 px tall, selected by horizontal distance. Shift those windows up and down 30 px to check accidental alignment. Count a point once per setting.

| Scan | Spots | Gaps tested | Above | At body height | Below |
|---|---:|---:|---:|---:|---:|
| 203 | 10 | 383 | 0 | 0 | 0 |
| 204 | 37 | 355 | 2 | 1 | 1 |
| 205 | 51 | 474 | 2 | 3 | 4 |

There is no obvious concentration at body height. The shifts can encounter other writing and overlap across settings. They compare equal window sizes with unequal amounts of free parchment. Four hits including the selected example cannot rule out occasional intentional marks.
