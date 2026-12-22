# Scan 126, left panel of f69v and 70r

**The writing supports four separate labels.** In the [whole panel](panel.png) and [inner ring](ring.png) I count 28 green oval ends, one on each of 14 long blue and 14 short pale shafts in alternation. A short inscription follows each axis from outside inward. The longer lines beyond them run round the circle. No visible bracket unites either pair. The labels can be compared individually, but I would keep three potential repetitions distinct.

## The four readings

Coordinates are original pixels from the top left. The rectangles below are book extents. Each linked detail turns the label upright. The [first observations](first.tsv) include the estimated gaps and the green ends. The [comparison](book.tsv) gives each ink rectangle, variant and status.

| Area | Ink | Rectangle | What distinguishes this label |
|---|---|---|---|
| [E1](e1.png), long blue | 126053001–005 | 2028 1022 2127 1162 | Free left tip on the paired stems, short foot toward the oval. Low curl and pale right descent at the end. |
| [E2](e2.png), short pale | 126054001–005 | 2127 1100 2271 1264 | A distinct triangular left eye at 002. Same five broad groups as E1. The final right edge drops below the pocket. |
| [W1](w1.png), long blue | 126071001–006 | 1184 1943 1387 2052 | Free tip on 002. Separate open cup at 003 before the next oval. A long descending right edge bends left at 006. |
| [W2](w2.png), short pale | 126070001–005 | 1370 2032 1551 2168 | Thick left tip at 002 without a clear light centre. The oval follows the paired stems directly. I cannot verify a single descending sign at 005. |

The [east detail](east-detail.png) and [unrotated endings](e-end.png) support the book's coarse match. Its G3 entries leave the left tip unspecified. The [west detail](west-detail.png) shows why the other proposed match needs checking. In [W2's ending](w2-end.png) a crescent near 1509,2065 precedes a curl near 1535,2045 and faint further ink by the cap. A single broad G75 as in the book is possible if its right side is mostly lost. I lean toward an extra cup because the first crescent has its own dark bottom and another curl remains beyond it. I cannot trace a long right edge here as in W1. A clear connection and descent would favour the single sign. The blue wash and uneven surface make the count uncertain.

## Neighbours and count

[East](east.png) runs clockwise from [E0](e0.png) through E1, E2 to [E3](e3.png). [West](west.png) runs counterclockwise from [W0](w0.png) through W1, W2 to [W3](w3.png). Both start with a short pale neighbour and end on a long blue neighbour. Thus the two long to short pairs run in opposite directions around the ring. They are not diametrically opposed. Counting 14 ends clockwise from E1 and E2 reaches segments 67 and 68, immediately before W3, W2 and W1 in clockwise order. The book indexes the 28 radial positions as segments 51–78. Segment 73 has two runs.

The [hub](hub.png) has about eight pale arms dividing broader fields. I see roughly six star shapes in the field touching W1 through W3 and at least eight in the one touching E1 through E3. Paint obscures some edges. Neither dividing arm passes between the two labels in either pair. I cannot assign individual stars to single labels. See the [direct count and uncertainties](objects.tsv). A next test would compare the left tip on other repeated labels at long and short shafts. E2 has a clear left eye but W2 is a weak fit for the same distinction. These observations give no translation.

Neighbour disagreements remain open. On E0, 126052004–005, I saw two lobes and a descending curl where the book has G57 and G63. On E3, 126055004, and W0, 126072006, the short leg I saw may close an oval as in the book. On W3, 126069004, the book sees a second open cup where I saw a short leg. The shared bar in W0 is counted once, retaining alias 126072004. No G13 occurs in the eight labels.

## Evidence and checks

I had no previous reading of this panel. I used the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png) and [comparisons](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. I saved [the initial records and their hashes](FIRST.sha256) before checking [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [held cases](../../dictionary/10-review/visual/symbols/current/held.tsv). No book data changed.

Yale University Library, MS 408, [local ordinary colour TIFF 1006199](../../../images/126_69v_and_70r_1006199.tif) and [Yale original](https://collections.library.yale.edu/download/tiff/1006199). [Source record](source.tsv) from [index row 126](../../../index.csv) includes its SHA-256. The existing copy has no retrieval date in the index. [Input hashes](inputs.sha256) identify the local guide and book versions. From this directory run [views.py](views.py) with Python 3 and Pillow for exact windows and rotations, then [compare.py](compare.py) with Python 3 and `sha256sum -c SHA256SUMS`. The rotated enlargements use bicubic interpolation. The unrotated close views replicate original pixels.
