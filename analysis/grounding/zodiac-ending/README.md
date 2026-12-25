# A repeated inscription in the Voynich zodiac

23 December 2026 · [Photographs and page guide](index.html) · [Plan](plan.md) · [Yale sources, dates and checksums](sources.tsv)

**The numerals belong to a different book.** In the [earlier comparison](../../sign-analogues/index.html#vienna) only the first photograph shows the Voynich manuscript. It comes from [Yale f37v](https://collections.library.yale.edu/download/tiff/1006147) ([offline](../../../images/074_37v_1006147.tif), [first line](../../sign-analogues/details/row1.png), inks 74001014–016, x1425–1554 y607–684). The middle photograph gives 48 minutes in the [Vienna calendar, f2v](https://api.onb.ac.at/iiif/image/v3/131D8789/uk4nGb4kQndmPCFB/full/max/0/default.jpg) ([offline](../../sign-analogues/numbers/originals/c013.jpg)). The red 9 is a separate January date on [Vienna f2r](https://api.onb.ac.at/iiif/image/v3/131D8789/uk4nGb4kQnXDrN6u/full/max/0/default.jpg) ([offline](../../sign-analogues/numbers/originals/c012.jpg)). See [the table headings and coordinates](../../sign-analogues/numbers/README.md#what-the-48-measures). My earlier explanation left room to misread those values as Voynich text. I have no numerical reading for any of the three Voynich shapes.

## What repeats in MS 408?

![Three details from Yale, with folios](compare.png)

The [earlier survey of 90 positions](../zodiac130/README.md#are-the-labels-unique) identified the first two intervals. These are cards 02 and 09 in [its packet](../zodiac130/packet.tsv). I used this lead to check whether the three forms on the plant page could recur within a longer expression on the wheels. This reuses a known pair. It is separate from the red bull inner 3 and Gemini middle 4 comparison discussed in the earlier report’s attribution to Bouchard.

| Passage | Original pixels from upper left | Ink numbers and details |
|---|---|---|
| [Red bull, outer 5](../zodiac130/index.html#p2-10) | x3749–3912 y1761–1919 | [130051001–008](bull.png) · turn 124° counterclockwise |
| [Gemini, middle 15](../zodiac130/index.html#p3-24) | x4540–4703 y831–982 | [130109001–008](gemini.png) · turn 48° clockwise |
| [f58r, line 10](../../reading-book/index.html#115/115010017/0) | x1220–1476 y886–966 | [115010017–024](context58.png) · upright |

[Original spread at Yale](https://collections.library.yale.edu/download/tiff/1006203) ([local TIFF](../../../images/130_71v_and_72r_1006203.tif)) · [Original paragraph page at Yale](https://collections.library.yale.edu/download/tiff/1006188) ([local TIFF](../../../images/115_58r_1006188.tif)).

On both wheels I see a ring, two linked tall shafts, a low arch, a hook at a projecting foot, another arch, a crossed loop with a diagonal tail, two offset lobes and a pocket with a descending curl. No separate short slant intervenes before the hook. The wider return of the bull’s fourth mark could make it a bowl (G9a). The projecting foot favours G63. The first ring on Gemini is less securely closed and its diagonal near the end is shorter. [Reader A](yale-a.md) and [reader B](yale-b.md) independently compared the two supplied positions with the illustrated guide. Agreement concerns the same ink. A continuous lower rim on the bull would weaken Z9.

The [f58r detail](text.png) comes from an index search. [A separate reading](read58.md) records the tall form touching a stroke from above and the final curl meeting a loop below. The gap after the fourth foot spans about 35 original pixels at body height, about 18 including its raised hook. Another gap of about 13 pixels separates the crossing and lobes. The current book divides the line at both **possible** spaces. It also distinguishes a variant of the tall pair here. The following group at x1515–1619 repeats the opening but changes the fourth shape. Several common parts could therefore give the same order. I would test whether the parts vary independently elsewhere before using the paragraph as an example of a single expression (Z10).

## Where the last three shapes occur

[Counts](counts.tsv) · [Positions and gaps](positions.tsv) · [Search](check.py) · [Photograph preparation](photos.py). The shared [visual book inventory](../../parallel/inventory.cjs) is checked against the current tables by [collect](../../handmer/book.py). For matching I keep G13 whole, pool variants under their groups and count joined locations once. A comparable run is a stretch of fully assigned writing between working divisions. Unresolved runs block matches. A divided hit can cross recorded gaps within a segment, never a segment boundary. The positions table preserves the kind of gap and ink IDs. The photographs decide whether a match is credible.

The full pattern uses guide groups G87, G3, G57, G63, G57, G54, G64 and G75 in that order. The pair is G54 followed by G64. The trio adds G75. These are visual assignments. A word boundary or letter value requires other evidence.

| Working sample | Comparable runs | Trio within one run | Of those, at the end of a longer run | Trio across divisions | Full sequence within one run / across divisions |
|---|---:|---:|---:|---:|---:|
| Zodiac scans 127–134 | 1,173 | 16 | 16 | 3 | 2 / 0 |
| Diagram scans 114, 121–126 | 1,837 | 8 | 8 | 4 | 0 / 0 |
| Remaining scans | 34,248 | 200 | 176 | 99 | 0 / 1 |

All three divided zodiac hits cross a possible gap after the first form. The 16 uninterrupted hits give us an ending to test (Z11). The pair by itself also occurs inside longer groups. A fixed numerical formula is still possible. Independent units or a sequence of known varying values would favour that explanation. These are index results, with direct photographic review of the three full matches. The selections differ from the [horizontal study](../../sign-analogues/README.md#the-calendar-test) and can overlap it. Do not add the two counts. Circular seams, alternative divisions and finer distinctions can all change the results.

## What this lets us test

A translation assigning every interval a unique name must account for the two similar inscriptions on different wheels. A shared title or description, or even a reused name, is possible. The position alone cannot tell us whether the writing refers to a person, a star or the interval. We have no translation yet.

The [figure count](../zodiac130/README.md#what-to-count) gives 15 + 15 for the two bulls together, 9 + 16 + 5 for Gemini and 7 + 11 + 12 for Cancer. Counting requires the five figures above Gemini. Z1 counts bodies. Neither a fixed starting point nor a change of month is established by the repeated inscription. An anchored angular progression could distinguish degrees (Z2) from schematic days (Z3). A specific instruction varying with position could support medical astrology (Z4). A calculation linking two identifiable reproductive events would be stronger evidence for T1 than a general timing rule. The [earlier timing check](../../reproductive-tests/04-astronomy/timing/report.md) left the proposed duration readings unsupported.

[Current judgments and decision history](../../../HYPOTHESES.md#ranked-assumptions) · [Zodiac questions](../../section-questions/zodiac.md) · [Starred passages](../../section-questions/stars.md)
