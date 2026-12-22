# Eight radial openings on f67v

[Photographs, first judgments and current readings](index.html) · [Unturned overview](orientation.png) · [Western lines at original resolution](west.png)

The **eastern opening differs at the first ink**. Its two offset lobes meet at a neck. Each of the seven other openings starts with one low ring, sometimes almost filled. Five of those seven have two tall shafts immediately afterwards. The ring with the pair does not identify a fixed six-form unit. Only the eastern and 309° stretches have their first recorded gap after position six. Even those gaps remain tentative as divisions into words.

## Direction and selection

I received the eastern box and seven angles, without proposed readings. An earlier unrelated search had shown me a location list including 122025015 farther south, not these openings. I used the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](../../dictionary/10-review/visual/reader-guide/variants.png) from the outset. I saved [observations](initial.tsv) and [their digest](initial.sha256) before consulting the book. The IDs below are the later alignment.

Turning the radius to point right places the paired shafts above the low forms, the linked head after the eastern gap pointing toward a ring, and the long descents below. This supports listing ink from centre to rim. It does not establish pen order or linguistic direction. There is a gap from the tips of the inner drawing to the openings. I see no continuous ruling tied into them. The 246° star contact is farther out. Angles are approximate clockwise bearings from noon about pixel (3690, 1520). East uses an unturned crop, indexed as 90 in the files. The first six there occupy (4122, 1437) to (4275, 1503).

| Photo | Six ink IDs on scan 122 | First recorded gap after | Distinguishing evidence |
|---|---|---|---|
| [East](090-focus.png) | 122022001–006 | 6, clear | Pale upper rim on the first double lobe. The common bar covers two feet. Two more cups follow. The oval before the high hook has a weak upper left edge. |
| [210°](210-focus.png) | 122028001–006 | 5, clear | Three short bends lack a convincing upper link. First two too faint to exclude slants. A new ring begins across the space. |
| [228°](228-focus.png) | 122029001–006 | 5, possible | Fleck near the first ring appears isolated. Left tip projects freely. The small space before the double lobe is weak. After it I see a low arch, two free obliques and a bowl. |
| [246°](246-focus.png) | 122030001–006 | 8, possible | Unclear left tip, bent mark above a shared bar. No secure attachment to the bar. It could belong to the tall pair. Only two further open cups. |
| [261°](261-focus.png) | 122031001–006 | 4, clear | Short pocket with high hook on each side of the gap, second upper stroke fainter. Two base assignments disputed below. |
| [285°](285-focus.png) | 122032001–006 | 8, clear | The first pair has a triangular left eye. The next pair has a projecting tip. The tiny cup may continue the foot. |
| [309°](309-focus.png) | 122033001–006 | 6, clear | Free left tip. One wedge before a lightly bridged pair, one open foot afterwards. Uncertain bridge, no raised curl. Last descent bends below the line. |
| [332°](332-focus.png) | 122034001–006 | 9, clear | Left loop with a light centre. The first small dash might belong to the foot. No clear single bar across the three low strokes. |

## Where I disagree

I prefer a loop with a low spur and possible left tail at [122031002](../../parallel/index.html#122/2/122031002), box (3168, 1574, 3205, 1621). The book assigns G64. I initially chose G54. The lower edge comes to a point and I cannot trace an enclosed second pocket as I can on [122029006](228-focus.png). A faint or damaged lower rim remains possible.

At [122031006](../../parallel/index.html#122/2/122031006), box (3014, 1608, 3054, 1665), I still lean toward G63 over the book's G54. In the [half-turn enlargement](crossing-large.png) the fine rise bends left above a projecting foot much as at 122031004, but its left edge is weak. A line returning to the foot and descending down-left would favour G54. I cannot follow one securely. The reading book also leaves a possible division after 122031006 open.

One position beyond the six at 246°, I initially saw a possible extra upper lobe. In [the unturned context](crossing.png) a star point runs directly to the top of 122030007. I agree a low ring is the safer count here. The exact junction is unclear.

Of 48 first choices, 46 agree at base level when retaining the proposed base of doubtful readings and collapsing my left-tip distinctions to G3. This is a comparison with the book, not an accuracy estimate. No variant is specified for the six tall pairs among those 48. No opening position is marked open or tentative there. The weak cups, tips and bar still matter. The narrow gap at 228° is the strongest reason to test a longer continuous sequence across a recorded cut. This comparison constrains what to test together. It supplies no translation.

## Sources and reproduction

Yale University Library, Beinecke MS 408, f67v, scan 122, ordinary colour image 1006195, retrieved 2026-12-18. [Local TIFF](../../../images/122_67v_1006195.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006195) · [Source and crop hashes, geometry](sources.tsv). No new external sources.

[Comparison table](comparison.tsv) contains all positions on the eight indexed rows, with [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [held readings](../../dictionary/10-review/visual/symbols/current/held.tsv), and division judgments from the [reading book](../../reading-book/index.html#122/122022001/0). Native boxes are left, top, right, bottom. The initial visible gap estimates are approximate along each line. Book box distances can differ substantially on an oblique line. All recorded spaces here are tentative in the reading book. G13 stays whole at 122029007 with two intervening slants. The trial division follows the final expanded part. Neither its expansion nor the two parts of 122022010 add another ink location. Six later open sites are retained.

Run these from the repository root with Python 3 and libvips (tested with 8.18.0). The first two commands check the saved judgments and [reference files](reference.sha256) before regenerating derived files. No book sources changed.

```sh
sha256sum --check analysis/translation/spokes-a/initial.sha256
sha256sum --check analysis/translation/spokes-a/reference.sha256
python3 analysis/translation/spokes-a/crops.py
python3 analysis/translation/spokes-a/compare.py
```
