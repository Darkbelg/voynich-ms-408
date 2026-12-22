# The narrow band on f69r

**I see six sets of short strokes.** From the narrow inner tip toward the dark blue rim patch, my count is **4, 4, 4, 5, likely 5, probably 4**. Five isolated points occupy the spaces between sets. Three more traces lie across the broad end. The faint marks there leave the totals of 26 strokes and eight dots uncertain. I would keep the band as a feature of the drawing.

[Yale 1006198](https://collections.library.yale.edu/download/tiff/1006198) · [Local colour TIFF](../../../images/125_69r_1006198.tif) · [Index](../../../index.csv#L126) · [Page](page.png) · [Surrounding wedges](context-small.png) · [Original crop](target.png) · [Enlargement](detail.png)

![Narrow end at left, outer edge at right](enlarged.png)

This view turns scan 125 clockwise by 30° and enlarges the band 3×. The [reverse view](reverse.png) leaves the same divisions visible. Coordinates below are approximate original pixels from top left. The [initial record](initial.tsv) gives a sample position for every perceived stroke and spot.

| Set | Approximate first and last stroke positions | Point after the set | What is visible |
| --- | --- | --- | --- |
| 1 | (1549,1611) to (1582,1592) | (1598,1583) | Four short bars. The darkening near (1538,1608) at the [tip](tip.png) appears to touch an edge. I do not count it as a leading dot. |
| 2 | (1615,1575) to (1646,1557) | (1659,1548) | Four through an area of grey-green discolouration. This point is the smallest of the five. |
| 3 | (1676,1536) to (1708,1518) | (1735,1504) | Four. A fine oblique meets the upper border near the second. The broad point is irregular. |
| 4 | (1751,1488) to (1793,1464) | (1819,1446) | Five. The first stops short at the top. The last two have separate tips despite interruptions. |
| 5 | (1839,1424) to (1879,1401) | (1896,1384) | Five likely. The first pair fade midway. The outer pair converge near the bottom. The point is dark and distinct. |
| 6 | (1915,1366) to (1941,1351) | Three traces near the rim | Four probable alignments. Only fragments survive across the width. |

At the [outer end](outer-detail.png) the four lower stubs are near (1923,1385), (1930,1380), (1938,1376) and (1950,1369). Farther out, (1943,1320) is a short hook-like spot, (1953,1337) a faint smudge and (1965,1358) a clearer round dot. The heavier crossing near (1983,1364) belongs to the border. A count based on full uninterrupted strokes would lose several of these alignments.

## Boundaries and direction

The cross strokes lengthen with the widening band. Many meet one or both long edges. The wider spaces with points between sets measure about 37–60 px between stroke centres, against roughly 9–14 px within sets. The variation in count and deliberate spacing make the divisions worth recording. Repetition as decoration remains plausible. I cannot tell whether the points divide sets or form part of them.

The [adjacent inscriptions](rotated.png) have recognizable loops, descents and tall stems independent of the outlines. They look upright with the narrow end at left. The band itself has no clear direction cue. I see too little resemblance to independent G8 slants to count these as writing. The comparison does not establish a reading.

## Checks

I saved [observations](initial.tsv) and [assessment](independent.md) before consulting the [book](../../parallel/index.html#125). It records a single open diagram feature, ink **125025001**, region x1475–2001 y1288–1668. The neighbouring inscriptions are 125024001–012 and 125026001–013. The separate open location 125026004 belongs to the latter. No G13 reading is involved.

From this directory run `sh evidence.sh` to verify the existing Yale TIFF against its indexed SHA-256 and reproduce the crops with libvips. Run `python3 check.py` to verify the frozen observations, [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled key](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png), links and open location. No book data changed.
