# Tips and short slants on four leaves

**The two f22r groups differ in two visible ways.** Compare [the upper row](Bnear.png) with [the lower ending](Cnear.png). At 43002020 the left tip returns around a triangular space. At 43020018 it bends right to a free point. I count two independent short slants at 43002021, **one at 43020019**. The [book](../../parallel/index.html?lines#43/0/43020019) gives two at both. I would exclude 43020019 from tests requiring the same ending until reviewed. A contrast in these two groups cannot be attributed to the tip alone.

[First observations with stroke coordinates](first.tsv) · [Frozen digest](first.sha256) · [Six pairs of tips](tips.png) · [Positions and book decisions](book.tsv)

## The six groups

The [tip sheet](tips.png) follows the table in pairs from left to right. In each group I see a low ring G87, then two shafts joined high, then an arch, free slants and returning bowl. D has an extra unmarked low pair G2 before the ring. G13 stays whole in the records and the free slants are counted separately from the arch's leg and the bowl's start. The bowls appear open at the left tip, least clear in D and E2. G numbers identify guide entries. The table gives pixel clearances between the **book's run boxes** to left and right. Estimates between visible strokes are in the first observations. Neither fixes word divisions.

| Window and row | Ink in order | Tall form and right tip | Free slants | L / R px |
|---|---|---|---:|---|
| [A](A.png) · [near](Anear.png) · [row](Arow.png) | f2v 6001014–016 | G3b, angular open-centred right loop | 2 | 49 / 12 |
| [B](B.png) · [near](Bnear.png) · [row](Brow.png) | f22r 43002019–021 | G3b, clear right oval | 2 | 50 / 29 |
| [C](C.png) · [near](Cnear.png) · [row](Crow.png) | f22r 43020017–019 | G3a, thinner right oval | 1 | 8 / end |
| [D](D.png) · [near](Dnear.png) · [row](Drow.png) | f25r 49006005–008 | G3b, pale right loop. High left point close under foot in preceding row | 2 | 38 / end |
| [E1](E.png) · [near](Enear.png) · [row](Erow.png) | f101r 178016016–018 | G3b, left eye light inside, right oval filled | 2 | 32 / 55 |
| [E2](E.png) · [near](Enear.png) · [row](Erow.png) | f101r 178016019–021 | G3u leaning G3b, pale right oval | 2 | 55 / 21 |

**Disputed slant.** See [f22r at 12×](ends.png). The middle example at 43020019 has a continuous arch into the projecting leg, ending about x1186. The dark short downstroke near x1193–1208 has its own angled foot. The next downstroke around x1210–1213 feeds directly into the heavy bottom of the bowl, which rises at x1244. Counting it separately would leave the return without its left side. Another possibility is to detach the arch's leg. I see a top join, as in the two-slant examples above and below. Those are 43002021 and 43018019, the latter selected after lookup in the row above C under the same grey-green wash. Both have a second independent stroke before the bowl. The hairline near the high tip of C descends from 43018017 above. It cannot supply a missing low stroke.

**Consecutive groups.** At [E1 and E2](Enear.png) the gap is conspicuous. Both have two free slants. Their right tips are distinctly different in fill. At 178016020 a projection curls up to the left of the shaft, with a tiny interior speck and an interruption near the top. A loop with lost ink seems likelier than a bare tip on a projecting arm. I keep this less certain than the book's G3b. At 178016017 the left loop is clear despite the dark right oval. Even this immediate repetition leaves the identity of the written units open.

## Record and sources

I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png) and the alternate [key](../../parallel/review/late-guide/key.png) and [definitions](../../parallel/review/late-guide/definitions.tsv) for 178 before looking at the photographs. I examined each leaf, neighbouring rows, enlarged windows and tips, then saved the first readings before consulting [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [open readings](../../dictionary/10-review/visual/symbols/current/held.tsv). The [mapping](map.py) preserves book choices. No edits to those choices.

I had seen f22r including its upper and lower writing and working transcriptions during [earlier work](../doses/positions.tsv). I had also studied [nearby ink](../herbs-b/windows.tsv) and [plant illustrations on scan 178](../leaves-b/README.md). These are new observations of specified windows with potential prior exposure. I recall no previous focused reading of the writing in A, D or E. I checked my earlier files for overlap only after recording these observations.

All originals are ordinary Yale University Library colour TIFFs, Beinecke MS 408, retrieved 18 December 2026. [Source records and verified SHA-256](sources.csv) from [the register](../../dictionary/10-review/corpus/sources.csv) and [index](../../../index.csv). [Window script](views.py), [tip script](tips.py) and [comparison script](ends.py) use original pixel coordinates. Enlargements use nearest-neighbour scaling. Locator boxes appear only on the reduced leaf views.

| Locator | TIFF window x y X Y | Original |
|---|---|---|
| [A · 6](6.jpg) | 1292 660 1493 749 | [f2v](../../../images/006_2v_1006079.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006079) |
| [B and C · 43](43.jpg) | 1232 519 1389 579 and 1091 1982 1248 2054 | [f22r](../../../images/043_22r_1006116.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006116) |
| [D · 49](49.jpg) | 576 749 799 829 | [f25r](../../../images/049_25r_1006122.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006122) |
| [E · 178](178.jpg) | 4011 2265 4415 2379 | [f100v and f101r](../../../images/178_100v_and_101r_1006249.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006249) |
