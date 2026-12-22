# The six forms near stars and in running text

**I would use f95v as a running-text parallel to the three short wheel inscriptions. I would keep f22r separate.** On f95v there is room on both sides of the complete sequence. On f22r a triangular head is joined on the left, the widest internal interval comes after the crossed loop, and the final low descent is followed closely by two high shafts. Even the third body in the proposed match is doubtful.

[Compare the five strips at one scale](comparison.png). From top to bottom the scans are 127, 130, 131, 172 and 43. [Initial observations](first.md) with their [checksum](first.sha256) preceded the location lookup. The coordinator supplied all five windows together. I had seen another wheel farther right on scan 130. Earlier programmatic work included these scans. I recall no prior targeted reading of these sites.

## What repeats

The book assigns all six positions alike in the first four strips. I see a low oval, two high shafts, a small arch with a right leg, an upright loop with a crossed base, two offset lobes and a pocket with a long right descent. The tips and the visibility of the returns differ. The book leaves the G3 variants unspecified in all five central examples.

| Window and book ink | Photograph and position | Important differences |
|---|---|---|
| f70v2 [127047001–006](../../parallel/index.html#127/0/127047001) | [Lower left of the outer ring of people](strip127.png), x1460–1638 y2744–2888 | [The left eye](read127.png) has a pale centre, probably G3b. The right turn is dark and the bar faint. The [last descent](end127.png) almost meets the crease. G75 is plausible and least secure here. |
| f72r2 [130128001–006](../../parallel/index.html#130/3/130128001) | [Lower right of the inner ring of people](strip130.png), x5411–5526 y1563–1695 | [Short free left tip](read130.png), probably G3a. Long right loop. The crossed eye may open above left. The [paired lobes and final descent](end130.png) are especially clear. |
| f72v3 [131038001–006](../../parallel/index.html#131/1/131038001) | [Left of the fold in the outer ring of people](strip131.png), x1258–1382 y1549–1718 | [Left tip](read131.png) probably free, right loop faint above. The fourth form's [down-left diagonal](end131.png) is less secure than on 130. A second double lobe is possible. |
| f95v1 [172004020–025](../../parallel/index.html#172/0/172004020) | [Fourth line](wide172.png), x1316–1502 y658–756 | [Triangular left eye](mid172.png) G3b with partly open right return. The diagonal from the fourth form and the long broken tail of the sixth are distinct. About 40–45 px before and after the group against about 10–12 after the crossing. The book flags both outside gaps as possible. |
| f22r [43003002–007](../../parallel/index.html#43/0/43003002) | [Third line](wide43.png), x382–555 y553–626, within [4300301](../../parallel/index.html#43/0/43003001) and [4300302](../../parallel/index.html#43/0/43003006) | [Free left tip and right loop](mid43.png) G3a. A 24–26 px break after 43003005 and about 7–10 px after 43003007 support the book's possible break between the runs. |

Gap estimates refer to visible ink at body height. The box coordinates include margins around individual strokes. On the wheels each cluster sits in the space under a raised star and hand when turned upright. The repeated group occurs on [different](wheel127.png) [central](wheel130.png) [drawings](wheel131.png) and in both inner and outer bands. No stroke connects any group to a particular ray or person. A repeated expression in this setting is credible. The evidence does not pick out a specific star, person, title or instruction.

## Where the reading could change

On f22r the book reproduces the six positions only if one starts *after* 43003001, joins across the possible break, and stops *before* 43003008 and 43003009. [Four same-scale details](pockets.png) show 43002001, the start of 43002003, 43003004 and the start of 43003009. The book calls the first G87 and all three others G57, two as parts of G13. In the third detail I see a closed floor, a possibly thickened right edge, and no convincing projection comparable to the fourth detail. I favour G87 at [43003004](../../parallel/index.html#43/0/43003004). A very short leg merging into the floor remains possible. An independent comparison of these low forms would test that distinction. Even accepting G57, the spacing still weighs against an isolated six-form group here.

The [G13 breakdown](g13.tsv) keeps the whole ink ID, component boxes and slant count. [43003009](mid43.png) has a right leg, two further slants and a bowl rising to an open tip. On the line [above](upper43.png), 43002003 has two free slants but a less convincing leg on the first body. I prefer a low ring there, with the two slants retained. On the [lower line](lower43.png) 43004003 and the adjoining 43004009 have two free slants under the book's division. The former depends on treating the short mark next to the curled pocket as its leg. The [f95v group above the target](upper172.png), 172003016, has one independent slant before its open return.

## Verification and sources

The [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled sheet](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png) and [alternate sheet](../../parallel/review/late-guide/key.png) with [late examples](../../parallel/review/late-guide/examples.tsv) were consulted before reading. Run `python3 -B crops.py` and `python3 -B compare.py` here. [Crops](crops.py) keep original colour. The [comparison](compare.py) checks hashes and links, then uses the book [inventory](../../parallel/inventory.cjs) in forms and parts modes, current [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [open readings](../../dictionary/10-review/visual/symbols/current/held.tsv).

Seventy book rectangles intersect the windows. The [mapping](locations.tsv) retains all 113 positions in the [28 complete runs](runs.tsv) these touch, or 127 with five G13 expanded. No aliases occur here. The six open positions all belong to a separate fold-obscured line on f72v3. Only a corner of [131055004](../../parallel/index.html#131/1/131055004) intersects the window. No resolution is proposed. Book files unchanged.

Yale University Library, Beinecke MS 408, ordinary colour TIFFs retrieved 18 December 2026. [Source files, archive versions and SHA-256](sources.tsv) follow the [project register](../../grounding/sources.tsv), [image index](../../../index.csv) and [panel register](../../../inventory/panels.csv).

| Selected window in original pixels | Local original | Yale |
|---|---|---|
| [43 x300–725 y505–705](site43.png) | [f22r](../../../images/043_22r_1006116.tif) | [1006116](https://collections.library.yale.edu/download/tiff/1006116) |
| [127 x1430–1685 y2680–2950](site127.png) | [f70v2](../../../images/127_70v_part_1006200.tif) | [1006200](https://collections.library.yale.edu/download/tiff/1006200) |
| [130 x5370–5580 y1500–1735](site130.png) | [f72r2](../../../images/130_71v_and_72r_1006203.tif) | [1006203](https://collections.library.yale.edu/download/tiff/1006203) |
| [131 x1210–1450 y1510–1770](site131.png) | [f72v3](../../../images/131_72v_part_1006204.tif) | [1006204](https://collections.library.yale.edu/download/tiff/1006204) |
| [172 x1250–1600 y610–800](site172.png) | [f95v1](../../../images/172_95v_1006243.tif) | [1006243](https://collections.library.yale.edu/download/tiff/1006243) |
