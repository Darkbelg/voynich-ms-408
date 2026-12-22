# Does label order let us find a passage?

**It does not yet let us locate an entry or read a plant name.** Four reserved pairs looked promising. All four recur in reverse as well. The one pair that survives both proposed boundary rules has a particularly clear counterexample.

## Control from a numbered herbal

In Oxford Canon. Misc. 408 I compared five consecutive plant views with the final page. The names beside numbers 22–26 recur as marginal names, down the left column then down the right. I can verify the numbers on the plant pages only. The middle two matches include the distinctive pair beginning Antoll…, the latter followed by lupa… in both places. The first and last names and endings are less clear. No identification of species is needed. See the [aligned crops](concordance.png), [originals and metadata](canon.tsv) and the links below. The coordinates are original pixels, left, top, right, bottom. The control demonstrates a physical ordering in a different book. It does not calibrate recognition of the Yale signs.

| Plant view | Caption box | Number | [085r, view 166](../../manuscript-shelf/originals/canon408/0166.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/e87aaefb-5901-483e-a5e8-dbb576a044b6/full/1200,/0/default.jpg) |
|---|---|---|---|
| [23](../../manuscript-shelf/originals/canon408/0023.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/5b5e70a6-02b5-4297-a233-eb9f61e064b8/full/1200,/0/default.jpg) | 355,890,1000,1010 | 22 | 0,565,210,637 |
| [24](../../manuscript-shelf/originals/canon408/0024.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/9cf2526b-e661-432e-94f3-9f3a02efdb61/full/1200,/0/default.jpg) | 355,888,1000,1008 | 23 | 0,980,210,1052 |
| [25](../../manuscript-shelf/originals/canon408/0025.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/011b9919-ac14-4f3f-913f-3de42cf64c19/full/1200,/0/default.jpg) | 355,990,1000,1110 | 24 | 918,240,1128,312 |
| [26](../../manuscript-shelf/originals/canon408/0026.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/21d60910-5fef-4ae9-aab8-7c88e6132597/full/1200,/0/default.jpg) | 355,917,1000,1037 | 25 | 916,640,1126,712 |
| [27](../../manuscript-shelf/originals/canon408/0027.jpg) · [Oxford](https://iiif.bodleian.ox.ac.uk/iiif/image/f9e4bcaa-3f69-4086-813d-97b158e8fd76/full/1200,/0/default.jpg) | 355,1010,1000,1130 | 26 | 915,1020,1125,1092 |

## Test on MS 408

The [design](design.md), [program](order.py) and training fixtures were [hashed](frozen.sha256) before reserve release. G13 is expanded. Whole label rows came from the visual book, with no guesses about their object. Geometric bands can join captions from opposite sides of a drawing. A consecutive herbal scan is only a proxy for the next entry. The label and reading divisions themselves predate the split.

| Test | Pairs found | Shuffled mean | One-sided p |
|---|---:|---:|---:|
| [Training](fit-stats.tsv), base identities | 19/106 | 17.88 | .4066 |
| [Reserved labels](new-stats.tsv), primary test | 4/19 | 1.75 | .0367 |
| Reserved, variants retained where assigned | 4/19 | 1.59 | .0219 |
| Reserved, exact original run, also exact trial unit in separate test | 1/19 | 0.30 | .2997 |
| Reserved, up to one known substitution per label | 15/19 | 13.61 | .2429 |
| Reserved, one uncertain position allowed instead | 6/25 | 4.74 | .2794 |
| [Training labels against reserved herbal and star text](transfer-stats.tsv) | 10/106 | 9.58 | .5063 |

Of 39 eligible detached rows, 17 returned somewhere in herbal prose, 17 in marked star blocks and 8 in their own panel. For the primary test all four pairs appeared on successive herbal scans, two also in successive star blocks and one also in local prose. Exact triples scored 0/10. No allowed shuffle produced a triple either. The training excess of star pairs alone (10 vs 5.74) failed on new star passages (6 vs 5.62).

**The threshold was met numerically. The matches fail to establish direction.** In [post-release checks](audit.py), enumerating the original shuffle gives p = 97/2700. Preserving label lengths at each position gives p = 2/9. Reversing the eligible slots in each band gives two matches, but that moves pairs across holes left by unreadable labels. Reversing each actual pair in place gives [all four matches](reverse.tsv) in successive herbal scans. Three of the four include one common four-position form (179 label 104 and 181 label 105) with [148 herbal and 43 star occurrences](frequency.tsv) as a substring. A cluster of short, common forms is a stronger explanation than a sequence of names copied in one direction.

## Check the ink

The [label sheet](captions.png) and [forward matches](forward.png) are in the same row order. Compare [other destinations](other.png) and [reverse examples](back.png). Red ticks mark horizontal limits only. [New hits](new-hits.tsv) and [reverse hits](reverse.tsv) identify scan, line type, row, zero-based offset, length, first and last ink numbers with parts, and original box. [Yale photographs](yale.tsv) gives local files from the repository root, original links and hashes for every crop.

* [f102v](context-181.jpg), scan 181, label 104 (ink 181104001–005, 1314,461,1460,550) and label 105 (181105001–004, 1780,465,1911,575) sit in gaps between leaf drawings. In the first, an oval precedes two shafts, a small open cup, a second oval and an upturned hook returning left. The high left tip is faint. In the second, the shafts show an apparent left return around a pale centre and there is no intervening cup before the second oval. The last small eye trails far down-left. The neighbouring label 106 shares the tall form but has a different ending. The adjacent pairs lead to different passages. No three-entry chain joins them.
* Labels 104 and 105 recur as entire book runs at f15v line 3 and f16r line 8. They also fall in consecutive [f106r star passages](context-189.jpg), lines 14 and 16, well inside the entries. See [detail](detail.png), first two rows. Both tall forms on f106r show short free left tips, and the final tail in the second is shorter. Base agreement hides that difference. Variant fields are incomplete, so even strict book agreement does not certify identical ink. The reverse order also gives complete runs on f17v line 10 and f18r line 4 (bottom row of detail). The first has a very short final tail. In the second, a descending stroke from above runs through the right of the high loop and toward the low cup. Its exact contour is uncertain.
* On [scan 179](context-179.jpg) the two short captions lie between two tiers of plants. On f8r the first return follows a linked low pair, with just 3 px between boxes. On f8v the second follows a crossing, with boxes overlapping by 9 px. Both extend longer groups. On [scan 180](context-180.jpg), the first caption is close to a painted leaf and the upper page edge. The local prose match across line 1 contains a 55 px internal gap. The line 8 match sits between a linked descending form and another descending stroke. None of these yields a second independent pair of bounded names.

A useful next test would require independently identified objects and a predicted third entry before looking at prose. These data alone supply no such reading. No book decisions were changed.

## Reproduce

From this directory run the following with the study reserve released. All data are local. The first two commands reproduce the frozen and reserved tables. The others reproduce the exploratory checks and comparison sheets.

```sh
python3 -B order.py
sha256sum -c frozen.sha256
python3 -B order.py --release
python3 -B audit.py > checks.txt
python3 -B crops.py
```
