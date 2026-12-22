# Nine rings on f85v and f86r

[Full spread](../index.html#158/0) · [Selection map](ring-picker.png) · [Nine original-size PNG files in a ZIP](85v-86r.zip) · [Coordinates](regions.tsv)

Select **Rings** in the [visual book](../index.html#158/1) to choose a ring on the photograph. The arrow keys step through the nine views. Keys **1–9** jump directly to a ring. **Full spread** shows the painted connections that continue beyond each crop. The numbers describe positions in the photograph. The order in which the inscriptions should be read remains open.

| Left | Centre | Right |
| --- | --- | --- |
| [1 · Top left](../index.html#158/1) · [PNG](85v-86r-1-top-left.png) | [2 · Top centre](../index.html#158/2) · [PNG](85v-86r-2-top-centre.png) | [3 · Top right](../index.html#158/3) · [PNG](85v-86r-3-top-right.png) |
| [4 · Middle left](../index.html#158/4) · [PNG](85v-86r-4-middle-left.png) | [5 · Centre](../index.html#158/5) · [PNG](85v-86r-5-centre.png) | [6 · Middle right](../index.html#158/6) · [PNG](85v-86r-6-middle-right.png) |
| [7 · Bottom left](../index.html#158/7) · [PNG](85v-86r-7-bottom-left.png) | [8 · Bottom centre](../index.html#158/8) · [PNG](85v-86r-8-bottom-centre.png) | [9 · Bottom right](../index.html#158/9) · [PNG](85v-86r-9-bottom-right.png) |

Two readers independently checked the layout on the ordinary Yale colour scan. One traced the extent of the circular inscriptions. The other checked the cuts against the projecting tubes, surrounding labels and links. The [view boundaries](../pages/157-184.json) follow the spaces between inscriptions. The middle ring projects farther up and down than its neighbours, so the horizontal cuts differ by column. The four short groups around the diamond stay together in view 4.

The centre and bottom-right photographs overlap at x5440–5650, y4700–4990. The slanting note at x5485–5614, y4799–4954 is visible in both. The viewer assigns its three numbered marks 158239001–158239003 to ring 9 alone. All 2,331 ink numbers appear once across the nine views. All 503 indexed runs fit within single views. Neither count assumes a number of letters or words. The symbol counts can be higher because one ink number can contain several displayed parts.

## Following an inscription

On [ring 1](../index.html#158/1), press **G** and enter `ink 158009002`. The two main views and the small boxed detail keep the photograph's orientation. The wider strip turns the writing 56° clockwise and centres the selected box between two pointers. Use **Turn 180°** to compare the opposite orientation. Selecting another mark restores its initial angle. The strip normally follows the estimated angle in the earlier index. Its direction is a visual aid. It leaves reading order open.

On [ring 6](../index.html#158/6), enter `ink 158144003`. The two copy buttons refer to the same G63. The neighbouring G8 is 158144004. For this short label alone the strip follows the baseline toward the top of the original photograph, estimated at −97° from the right, instead of the earlier 124°. The index, placement and two main images retain the earlier orientation. The [view settings](../pages/157-184.json) store this adjustment separately. On [ring 9](../index.html#158/9), try both orientations for `ink 158239001`. The nearby fold obscures the smaller strokes.

## Review results

The original review lists below contain 365 question marks and 73 comparison locations. Each ink number appears in just one list. The 211 classified locations add 210 displayed outlines and clear 141 runs of question marks. All 154 remaining questions have notes. See the [review log](../review/progress.md#the-nine-rings-on-f85v-and-f86r) for the evidence and disagreements.

| Ring | Indexed runs | Ink numbers | Questions before | Classified | Still open | Comparisons |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [1 · Top left](../review/ring-1/locations.tsv) | 53 | 218 | 47 | 19 | 28 | 9 |
| [2 · Top centre](../review/ring-2/locations.tsv) | 53 | 223 | 40 | 16 | 24 | 8 |
| [3 · Top right](../review/ring-3/locations.tsv) | 59 | 313 | 63 | 30 | 33 | 13 |
| [4 · Middle left](../review/ring-4/locations.tsv) | 48 | 226 | 33 | 19 | 14 | 7 |
| [5 · Centre](../review/ring-5/locations.tsv) | 69 | 300 | 50 | 28 | 22 | 10 |
| [6 · Middle right](../review/ring-6/locations.tsv) | 41 | 203 | 30 | 23 | 7 | 6 |
| [7 · Bottom left](../review/ring-7/locations.tsv) | 61 | 295 | 33 | 28 | 5 | 7 |
| [8 · Bottom centre](../review/ring-8/locations.tsv) | 43 | 197 | 22 | 20 | 2 | 4 |
| [9 · Bottom right](../review/ring-9/locations.tsv) | 76 | 356 | 47 | 28 | 19 | 9 |
| **Total** | **503** | **2,331** | **365** | **211** | **154** | **73** |

## Reproduction

The [local original](../../../images/158_85v_and_86r_foldout_1006231.tif) is [Yale University Library, Beinecke MS 408, image 1006231](https://collections.library.yale.edu/download/tiff/1006231), 7,925 × 7,268 pixels, retrieved 18 December 2026. The [source record](../../dictionary/10-review/corpus/sources.csv#L159) and [crop table](regions.tsv) include the original checksum. Coordinates start at the upper left and exclude the right and bottom limits. The PNG files retain original pixels, orientation and colour profile, including any surrounding background. The visual book also clips the outer edges to the traced parchment.

Run `python3 rings/export.py` from `analysis/parallel` with libvips installed to check the source hash and regenerate the crops, coordinate table and archive. The visual book uses its existing local photograph and works independently of these exports.

Run `python3 review/ring_views.py` there to verify the nine lists against the book, the scan checksum and the original selection. Add `--sheets /tmp/inspection --rings 1 2` for temporary rotated detail sheets of the first two rings. The angle printed on those sheets is the indexed direction before rotation. The viewer gives the rotation applied to the strip.
