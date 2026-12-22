# Cups on two lines

**I count three, two, one and two on f76v, then probably three, two and one on f85r.** I excluded the turned foot of the second tall shaft and the lower pocket attached to the following high loop. I see no independent short down-right slants between them. The series varies in both number of visible cup openings and horizontal extent.

| Photograph and ink | Original box in pixels | Extra cups | Span | Left tip on the tall form |
| --- | --- | ---: | ---: | --- |
| [138019017–022](first.png) | (1413,1110)–(1577,1197) | 3 | 62 | Short, free |
| [138019025–029](first.png) | (1648,1106)–(1791,1181) | 2 | 42 | Triangular eye |
| [138019036–039](centre.png) | (2041,1062)–(2161,1154) | 1 | 25 | Triangular eye |
| [138019049–053](end.png) | (2460,1044)–(2597,1121) | 2 | 40 | Round eye |
| [155005001–006](opening.png) | (321,678)–(487,751) | 3? | 72 | Possible pale eye |
| [155005018–022](later.png) | (973,721)–(1092,812) | 2 | 42 | Probably free |
| [155005040–043](last.png) | (1897,732)–(2022,832) | 1 | 22 | Faint triangular trace |

[Spans](widths.tsv) use the initial estimates of the left edge of the first extra cup and the left edge of the stacked form's low lobe. These measurements depend on the proposed edges. The separation into written units remains open.

## [Scan 138, f76v](../../../images/138_76v_1006211.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006211))

The [line](row138.png) rises beside a [figure holding a branched object](138-sheet.jpg). The three openings at 138019018–020 are distinct at the top even though the bottoms almost run together. The next low crescent at 138019021 appears continuous with a raised loop. Its lower pocket is open enough to leave an alternative of a fourth cup plus hook. A shaft from above touches 138019022. At 138019025 and 036 the high right loops are filled, whereas at 049 the centre is light. The four stretches begin close after a ring. The gap after 053 is the smallest, roughly 10 pixels at body height.

## [Scan 155, f85r](../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006228))

The [line](row155.png) falls slightly rightward with a [blank below its end](155-sheet.jpg). The weakest count is at 155005003, an upright angular mark bending right at the base. I favour a cup because it has a distinct foot, with a gap on each side and no convincing overhead link to 002. In 155005018–022 a thin trace above the second cup comes down from the preceding line. At 155005040–043 the only cup touches the next lower lobe at the base. All three final right descents are faint. G57 remains possible where the long right edge of G75 cannot be followed. The 65-pixel interval after 022 is much clearer than the gaps either side of 040–043.

## Check against the book

The [alignment](alignment.tsv) agrees with these preferred base groups at all 35 positions, with less certainty here at the points described above. The book records G3b at 138019025, 036 and 049. It leaves the other four tips unspecified. Every target position is unflagged for tentativeness in the book. These photographic observations leave the recorded assignments unchanged.

I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) first. [region.py](region.py) exposed only enclosing coordinates for each requested stretch from the earlier index. I saved [observations by ink](initial.tsv), [gaps and context](clusters.tsv) and [initial judgment](initial.md) before consulting current assignments. From this directory use `bash photos.sh` for context and details, `bash photos.sh --large` for additional enlargements, and `python3 compare.py` for the [initial hashes](initial.sha256), [Yale provenance](sources.tsv), alignment and widths.
