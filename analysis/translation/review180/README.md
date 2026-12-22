# A disputed cup in the 102r label and a repeated passage on 77r–78v

## Scan 180

I read the tall form, a single low ring and then a loop with a diagonal tail. **I would withhold the extra cup and the projecting leg** when testing an exact match for this label. Keep the book reading as an alternative. This changes which repeats to test, without identifying a plant or giving the writing a meaning.

See [Yale 1006251](https://collections.library.yale.edu/download/tiff/1006251), [offline TIFF](../../../images/180_101v_part_and_102r_1006251.tif), [surroundings](context.png) and the [frozen reading](first-pass.md). Scan 180 covers 101v (part) and 102r. The label is in the right-hand panel at x5890–6127 y2643–2748. All coordinates refer to the unrotated original.

![Inscription at fivefold scale](detail.png)

| Ink | Book | Evidence and assessment |
| --- | --- | --- |
| 180121001 | G3 | Two full stems, no lower crossing. I see a free left tip as in G3a. The book leaves the subtype blank. |
| 180121002 | G296 | The rectangle x5914–5930 y2699–2724 includes the short spur of the right stem and the next ring's left edge. Between them I see specks and roughly 3–5 px of pale ground near y2711. A tiny worn cup remains possible. I cannot trace its own curve. |
| 180121003 | G57 | At x5924–5950 y2698–2722 I favour G87. The low angular body has two sides returning to one base. A little dark trace beyond its right edge near (5946,2712) could be the start of a leg. I cannot follow a heavy projecting stroke. The shared x5924–5930 strip cannot supply an independent edge twice. |
| 180121004–007 | G54, G64, G57, G63 respectively | I agree, with the upper loop of 004 and the junction in 006 faint. The short slant of 007 belongs to the high hook. No extra free slant. |
| 180121008–009 | G87 then G64 | I lean towards the book. A faint upper-left edge of 008 leaves a returning G9 bowl possible. The last two lobes are distinct. |

### Three checks in the paragraph immediately above

These positions came from the image. I looked up their IDs and compared the book assignments after freezing my note. The body spans below are approximate distances from the centre of the right tall stem to the crossing at the base of the upright loop. They help judge the room for an extra cup in this hand. A small sample and variable handwriting preclude a spacing rule.

| Detail at original scale | Ink | What lies between stem and crossing | Span |
| --- | --- | --- | --- |
| ![Label](target.png) | 180121001–004 | I see a ring | x5912–5959, 47 px |
| ![Ring](direct.png) | 180036002–004 | Short spur then ring, with a preceding ring outside the comparison | x5592–5648, 56 px |
| ![Cup and leg](cup-leg.png) | 180037008–011 | Cup, then pocket with a distinct projecting leg | x5827–5907, 80 px |
| ![Cup and ring](cup.png) | 180037013–016 | Cup, then ring | x6015–6109, 94 px |

The strongest alternative is 180037008–011. That passage gives the exact arrangement proposed in the book for the start of the label. Its cup has a curve and upper tip of its own near x5838–5858. The next form has a separate hanging leg near x5882. Neither feature is comparably clear here. The [crossing at 180036010](crossing.png) and the weakly closed ring [180037007 at left](cup-leg.png) provide further checks. For a fresh test I would first ask a reader to locate an independent cup of similar size in this hand and then to trace its upper and lower edges in the label without reusing the adjacent rims. The book is unchanged.

## Three passages on 77r, 77v and 78v

The [independent comparison](comparison.md) supplies local and original image links, locations, spacing and competing readings. The 49 preferred assignments for 139023005–021, 140003008–022 and 142007015–031 agree with the current groups and the applicable G3a variants. The agreement concerns shapes. The image leaves some uncertainty at the raised point of 139023005, the high bar of 140003014 and the second cup at 140003016.

The order of three clusters recurs on 77r and 78v. On 77v the first two recur, and the third has the two-lobed form immediately after its ring. I would test the third as a **prefix**. The book marks the break after 140003022 as clear. In the [photograph](continuation.png) the gap from the descending pocket to the tall form 140003023 is about 11–12 px near y1025, much less than the preceding gaps of about 44 and 29 px. A continuation into 140003023–025 remains plausible. The other internal breaks in the three passages are marked possible except for the first on 77v.

These passages were selected for inspection. Agreement does not demonstrate a prediction on unseen writing. The next check is to find another example of the first two clusters, hide its continuation and predict the following cup count and two terminal shapes.

## Evidence and checks

The [snapshot](book.tsv) preserves IDs, original boxes, aliases, split parts, variants, uncertainty and neighbouring break labels from [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv) and [runs](../../dictionary/10-review/visual/symbols/current/words.tsv). None of these locations is joined, split, tentative, held or G13. Coordinates for the comparisons are in the snapshot. The frozen notes have separate checksums. No transcription was used to read the images.

From this directory, run `sh evidence.sh` and `sh comparison.sh` to verify the four [indexed Yale originals](../../../index.csv) by SHA-256 and reproduce the crops with libvips. Run `python3 check.py` to check the notes, links and book snapshot against current data. The optional `--snapshot` argument replaces the local comparison snapshot and is only for a new review.
