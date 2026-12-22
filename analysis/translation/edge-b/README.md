# Do these three rows repeat their first group at the end?

**The base groups match in all three pairs. Only f111v gives a clear match of both the left tip and the count of free slants.** The f36v pair differs at the left tip. On f104v the second example has a small inward hook. Whether that counts as a loop remains open. This comparison helps distinguish genuine visual matches from agreements caused by grouping all G3 together. It supplies no translation or evidence of deliberate repetition by itself.

[First observations with photographs](first.md) were saved before looking at assignments. The assignment supplied the six group starts. I used the ink and box columns to find them. I recall previous exposure elsewhere on f111v. The [28 original location records](locations.tsv) preserve IDs and boxes. G13 counts once, with its parts given below.

| Row and continuous context | First group | Last group | Comparison with the book |
|---|---|---|---|
| [f36v, 15](c72.png) | [72015001–003](l72d.png) | [72015009–011](r72d.png) | Each oval G87 precedes G3 and a pale G75. Both G3 entries lack a tip assignment. The free left tip of 002 supports G3a and the triangular eye of 010 supports G3b. The preceding row also shows the latter combination at 72014008–010. |
| [f104v, 4](c186.png) | [186004001–007](l186.png) | [186004048–054](r186.png) | Both have G1 linked to G87, then G3, two separate G296, G64 and G75. Neither G3 has an assigned tip. The left 003 has a small triangular left loop, G3b, and dark elongated right eye. At [050](r186d.png) the left projection curls inward around x2370–2377 y343–351, ending a few pixels short of the bar. I lean free hooked tip, with a broken small loop still plausible. Its right eye is clearly open inside. |
| [f111v, 19](c196.png) | [196019001–004](l196.png) | [196019036–039](r196.png) | Both have G1, a linked G87, G3a and G13. The book records two free slants at each end and leaves both return variants blank. Each has a probable G57, two G8 and an open G9a. The [left slants](l196d.png) near x748 and x762 are pale, the [right slants](r196d.png) near x2386 and x2399 clearer. The right return ends only about 3–4 pixels above its lip. |

The weakest join is at 196019004, between the first low curl and its leg. Calling that curl G296 would leave three strokes before the bowl. The faint upper link and the clearer corresponding arch at 039 favour two. Compare the single free slant at both 196018041 and 196020002. At the end of row 20, my description of a high side hook at 196020044 needs qualification. The book reads G54. The upper return is interrupted, and I cannot trace a long lower-left diagonal below its heavy foot. I would keep G63 in consideration there.

For all six groups the book places the outer edge at the line boundary. It calls the inner space possible on f36v and f104v and clear on f111v. Nearest box separations at those inner spaces are 22 and 22 pixels, 24 and 22 pixels, and 22 and 27 pixels respectively. They differ a little from clear paper at body height described in the first observations. No target is held or split. The book remains unchanged.

## Sources and replication

Yale University Library, Beinecke MS 408, ordinary colour TIFFs. [Source register](../../dictionary/10-review/corpus/sources.csv) records retrieval on 2026-12-18. All digests verified against the [Yale image index](../../../index.csv). [Rebuild the 16 offline details](crops.py) with Python 3 and Pillow. Pixel boxes refer to the unrotated original, measured from upper left. The enlarged detail views ending in d retain individual pixels. Other enlargements use bicubic interpolation.

| Original TIFF and Yale ID | SHA-256 |
|---|---|
| [f36v local](../../../images/072_36v_1006145.tif) · [Yale 1006145](https://collections.library.yale.edu/download/tiff/1006145) | `706a44bd9eaa023fd50a03db180fe393d51a87588239d8ccc95e61aa2166b7f8` |
| [f104v local](../../../images/186_104v_1006257.tif) · [Yale 1006257](https://collections.library.yale.edu/download/tiff/1006257) | `f91dd53f16bdf1880814daf29dc09442477b5ed8d744d5566d970c19de95482b` |
| [f111v local](../../../images/196_111v_1006267.tif) · [Yale 1006267](https://collections.library.yale.edu/download/tiff/1006267) | `539b274522af671d01d8b230756c2407f6421a0526eb5451afe0d4c403579ea4` |

First reading used [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png) and the [late guide](../../parallel/review/late-guide/key.png) with [late definitions](../../parallel/review/late-guide/definitions.tsv). Comparison used the [visual book](../../parallel/index.html), [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv), [held entries](../../dictionary/10-review/visual/symbols/current/held.tsv) and [G3 catalogue](../../dictionary/10-review/visual/g3/catalogue.tsv).
