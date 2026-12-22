# f67r, right wheel · Which rows stand apart?

[Clockwise map](map.jpg) · [Twelve upright views](index.html) · [First observations](first.tsv) · [Measurements and TIFF boxes](layout.tsv)

Seven rows may be separate captions on the **outer** side of the faces. S3, S4, S6 and S11 give the clearest examples. I would test these four first, then S1, S5 and S9 separately. Five other sectors have an ordinary paragraph ending in the nearest visible position. On the **inner** side of each face there is also writing in all twelve sectors, recorded [separately](inside.tsv). Pooling the two sets would obscure this difference.

In each upright view I measured the row nearest the face from the outside. “Step” is the distance from the preceding row, compared with the median step between the earlier rows of this sector. “Face” is the remaining distance to the centre of the face. Both are approximate radial distances in photo pixels, using the middle of the low forms, ignoring tall stems and descending tails. The ink range abbreviates only the repeated prefix.

| View | Ink | Step / usual | Face | Judgment and main uncertainty |
|---|---|---:|---:|---|
| [1](index.html#s1) | 121084001–004 | 105 / 77.5 | 104 | Possible caption. Short, dark cluster near the face, 32 px left of centre. Only slightly larger step, so an indented ending is plausible. |
| [2](index.html#s2) | 121088001–004 | 82 / 94 | 188 | Likely ending. Short like S1, but flush with the previous left edge. Midpoint 76 px left of face. |
| [3](index.html#s3) | 121092001–006 | 220 / 71 | 91 | Likely separate. Two clusters nearly centred, isolated by three steps. A tail approaches the face. |
| [4](index.html#s4) | 121096001–007 | 228 / 69 | 101 | Likely separate. More than three steps. The wedge is narrow here, so centring carries less weight. |
| [5](index.html#s5) | 121100001–010 | 156 / 75 | 124 | Possible caption. Twice the prior step. Broad 313 px line shifted right in an unusually wide wedge, compatible with a final phrase. |
| [6](index.html#s6) | 121104001–004 | 188 / 77 | 126 | Likely separate. Two close rows then an isolated group slightly left of centre, still some room before the face. |
| [7](index.html#s7) | 121108001–008 | 82 / 74 | 231 | Likely ending. Almost perfectly centred but follows the narrowing margins and ordinary spacing. |
| [8](index.html#s8) | 121112001–007 | 83 / 67 | 243 | Likely ending. Three pale clusters across almost all the available width, broad empty area below. |
| [9](index.html#s9) | 121117001–003 | 141 / 77.5 | 84 | Possible caption. Short group above left edge of face. Tall arm and hanging tail partly occupy the break. |
| [10](index.html#s10) | 121122001–004 | 63 / 61.5 | 216 | Probable ending. Fourth line keeps its margin and rhythm. Stain could conceal more ink. |
| [11](index.html#s11) | 121126001–007 | 210 / 83 | 97 | Likely separate. Centred after a large interval. Tone changes within one row. |
| [12](index.html#s12) | 121130001–010 | 85 / 101 | 208 | Likely ending. Centred, yet broad and close to preceding row with a large blank below. |

Low forms broadly overlap in height, roughly 15–22 px. Brown ink varies within rows. The most useful distinction is proximity to the face in combination with the break from preceding lines. The seven candidates sit 84–126 px from the centre, the others 188–243 px away. These figures describe the judgments made from the same photographs. The best competing explanation is that some concluding phrases were deliberately set close to the drawing. A repeated construction connecting such a phrase to the line above would favour that explanation. This gives testable boundaries, without establishing any word meaning or any specific astronomical identification.

## Checks against the book

I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. I inspected the whole image and adjacent sectors with enlargements, then [froze](first.sha256) my [notes](first.tsv) before consulting book positions or any proposed readings. In S9 my description counted three earlier rows but the numeric field omitted the third. I restored y ≈ 477 on reinspection in the derived measurements only. View rulers are in original-scale rotated pixels. [Code](views.py) maps the wheel centre at TIFF (3674,1483) to (360,1240) in each rotated frame, excluding white margins.

[Book locations by sector](positions.tsv) retain the original boxes, slants, variants, aliases and uncertainties. The 73 locations count the joined 121092005 and 121092006 once. I saw two conspicuous clusters in S5. The book allows a third after 121100008. In S4 the possible division after 121096005 looked less distinct than the S3 gap. The book keeps G13 whole. My counts agree at 121092003 (one), 121100010 (zero), 121104004 (two), 121117003 (one) and 121130007 (two). The right leg of the initial low pocket makes the counts at 121108006 and 121112002 less clear to me. The book gives two and one respectively, then two at 121112003.

* At 121108007 the pale centre survives but a separate projecting right leg is doubtful, leaving G57 or G87 possible. A thin tail belongs to the preceding row. The next hook, 121108008, fades below its shoulder before a possible G75 descent.
* At 121112007 a broad return, eye and curved tail may include G799. The left descent is already part of 121112006. I cannot resolve the join. At 121122003–004 two taller strokes over a low pocket merge into the stain. I cannot count further slants or divide the marks. All five locations remain open.
* [Six details at five times scale](checks.png), in reading order, show 121084004, 121096005, 121100004, 121100008, 121126003 and 121130010. The book has G64 except for G54 at 121100004. I would recheck 121096005 and 121100008 first. A narrow upper loop crosses into a diagonal extending down left, closer to the guide's G54 than the two distinct lobes of adjacent 121100009. At 121084004 the diagonal is interrupted, and 121126003 and 121130010 are faint. Conversely 121100004 looks like a rising hook with a rightward angled foot, possibly G63. I have left the book unchanged.

## Source and reproduction

Yale University Library, Beinecke MS 408, f67r, scan 121, ordinary colour image 1006194, 4972 × 3738. [Local TIFF](../../../images/121_67r_1006194.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006194) · [Index](../../../index.csv#L122) · [Provenance](../../dictionary/10-review/corpus/sources.csv#L122). Retrieved 2026-12-18, archive-01 ms408-032.tar.zst. Verified SHA-256 `a4388bedf4a8466b8d7c62130caa93a7ba7ec6b86b021cb3182a8fd8fc8e220b`.

Run `python3 -B positions.py` here to rebuild the gallery and measurements from the photograph, frozen observations and the book's [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [open cases](../../dictionary/10-review/visual/symbols/current/held.tsv). [Mapping script](positions.py) uses Pillow and DejaVu Sans. Running `python3 -B views.py` separately recreates the initial inspection sheets.
