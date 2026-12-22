# Eight radial labels on the left of scan 126

[Photographs, independent readings and current book](index.html) · [Left panel](map.png) · [All 43 indexed positions with exact boxes](comparison.tsv)

**The strongest distinction is between a fine tail, two lobes, and a further low stroke beyond two lobes.** At [8](08-in.png) the thin tail runs down-left from a crossing. At [19](19-in.png) two loops meet at a neck. At [25](25-in.png) a low turn and right leg follow the two lobes. The last case has more ink even if the exact shape of that leg is uncertain. I would test these three endings separately and leave [6](06-in.png) out of a strict comparison. No meaning follows from these differences alone.

## How I looked

I used only the left-hand drawing, starting with the long blue spoke just counterclockwise of noon as 1, then the short spoke as 2. With the green tip at the right of each enlargement, two tall shafts rise from separate feet and the fine tails in 5 and 8 fall below the line. I list the ink inward from the rim on that evidence. It does not show pen order. The surrounding ring of writing and both adjacent spokes are visible in the unturned photographs.

The eight numbers were supplied to me. I had no previous visual reading of these labels or access to suggested readings in the assignment. An earlier unrelated search of mine included entries from the circular writing on this scan. I found no overlap with these eight labels in those saved search results. I used the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. Only file names and geometry from the [crop register](../../sky/scan-126/crops/coordinates.csv) were needed before saving the [first observations](initial.tsv) and [digest](initial.sha256). I generated the photographs from the original TIFF. I did not consult sky reports or captions.

## The ink and disagreements

In all eight I see two full stems with separate feet and a low bend beyond the right foot. That low bend is particularly small at 14 and 19. I do not see a secure common bar over two further feet. The left tip projects freely at 5, 6, 10, 14, 19 and 25. At 8 it forms a triangle around a light centre. At 18 the spur is thick and unresolved. The book leaves all eight tip variants unspecified.

| Spoke and unturned view | Book ink | What survives a closer look |
|---|---|---|
| [5](spoke-05.png) | 126055001–005 | The [last rise and spur](05-detail.png) carry a pale down-left diagonal. At 004 I prefer a low arch with a right leg, G57, over the book's G87. The lower right edge appears open. A lost lower rim could produce that effect. |
| [6](spoke-06.png) | 126056001–006 | A blue-green streak passes beneath several marks. I count five positions. After the two tall feet I see one open cup, a round enclosure and a heavy curled ending. The book counts six. See below. |
| [8](spoke-08.png) | 126058001–005 | Two low bodies after the shafts, first open then closed, linked below. The [diagonal](08-detail.png) leaves the low crossing beneath a narrow eye. A clear G54, stronger than at 5. |
| [10](spoke-10.png) | 126060001–005 | One open foot, then one ring. The final [lower oval](10-detail.png) has a little raised return with a weak right edge. I favour G64 as in the book, less secure than 19. No additional descending stroke. |
| [14](spoke-14.png) | 126064001–006 | At 001 I initially preferred G75 over the book's G87. There is a faint descending edge, but the join to the little left body is uncertain. The [last two lobes](14-detail.png) are followed by an extra arch with a right stroke curving left below it. I favour G75 there. |
| [18](spoke-18.png) | 126068001–005 | At 004 the [left pocket and descending right leg](18-detail.png) favour G75 over the book's G87. A displaced edge or stain remains possible. The last low bend and raised mass could be G64, but their interiors are weak. |
| [19](spoke-19.png) | 126069001–005 | The tiny bend beyond the tall foot might still belong to that foot. At 004 I initially chose G87 over the book's G296. The [upper and right edges](19-large.png) suggest a ring but the bottom is broken. I leave this open. The final double lobe is clear. |
| [25](spoke-25.png) | 126075001–006 | The opening ring has a weak upper outline. After the shafts, a cup and an oval precede a modest gap. The [double lobe and additional low turn](25-detail.png) are distinct. The final right edge drops, but its top link to the curl is uncertain. A cup and independent short oblique could account for it. |

**The count at 6** matters because it changes the proposed comparison. The [book](../../parallel/index.html#126/1/126056003) records two cups, an arch with a short leg and a form with a long right descent after the paired shafts. On the [sixfold view](06-detail.png) I see just one clear open cup near x 220, a low body around x 380 enclosing light, then a heavy lower bend at x 485–625 with an upper mass at x 550–660. These x values are local to the detail. The terminal lower edge stays close to the line of the cups. I cannot isolate a separate long descent. A smeared join could conceal another foot, and the final low curve may be open on the left. I prefer five positions, with the last identification tentative. The [threefold view](06-in.png) and [native grid enlarged](06-large.png) preserve the whole label. I have left the final three book boxes unmatched in the comparison table.

The book gives one run per label, all 43 positions assigned, none tentative or held, no splits, aliases or G13 composites here. My tip distinctions and question marks remain visible in the comparison. They are disregarded only for the base agreement field. On the 40 positions aligned one to one, four first choices differ at base level. This does not resolve the doubtful outlines. The reading book proposes no internal divisions. My approximate small gaps are measurements by eye, not established word boundaries.

## Source and reproduction

Yale University Library, Beinecke MS 408, f69v and 70r, left drawing only. Scan 126, image 1006199, ordinary colour TIFF retrieved 2026-12-18. [Local original](../../../images/126_69v_and_70r_1006199.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006199) · [Hashes and geometry of every view](sources.tsv). No new external sources.

[Current locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv), [held locations](../../dictionary/10-review/visual/symbols/current/held.tsv) and [reading book](../../reading-book/index.html#126/126055001/0) were checked after the first readings. Native boxes give left, top, right, bottom in the full scan. The table also projects their centres into the threefold view for easier inspection. A projected centre can fall between strokes. No boxes were used to decide the first readings.

Reproduce from the repository root with Python 3 and libvips, tested with 8.18.0. Check the [input digests](reference.sha256) before regenerating derived files. No book sources changed.

```sh
sha256sum --check analysis/translation/ends-a/initial.sha256
sha256sum --check analysis/translation/ends-a/reference.sha256
python3 analysis/translation/ends-a/crops.py
python3 analysis/translation/ends-a/compare.py
```
