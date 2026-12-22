# Do any plants fall outside the comparison?

18 December 2026

**I would keep the 238 small-drawing entries and 134 herbal views for comparison.** I found no clear extra independent plant. One illustrated object was intentionally excluded and a small set of tips by a fold needs a second scan to inspect. This supports a search for counterparts. It cannot tell us whether two forms name the same thing.

I screened Yale scans 3–206 in sequence at overview scale, checked all twelve vessel scans against the plotted boxes and enlarged disputed regions from the TIFFs. I knew the atlas divisions. I did not count every painted motif in other sections. Coordinates below are original pixels from the top left. The [source index](../../../index.csv) identifies the files. [Supplementary regions](additions.csv) do not enter the count.

## What was counted

Both the [original](../../../Plant%20matches.csv) and [historical](../../../Historical%20plant%20matches.csv) atlases give 373 distinct combinations of folio, position and box after removing repeated ranks. All 372 entries from [fragment.csv](../../plant-label-index/fragment.csv) and [herbal.csv](../../plant-label-index/herbal.csv) are present. Only [#217](../../../Historical%20plant%20matches.csv#L848) remains. Both catalogues use the same positions, so agreement cannot establish the drawing boundaries.

| Scan and source | Small drawings | Where to check |
|---|---:|---|
| [161](../../../images/161_88r_1037112.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1037112)) | 12 | f88r, #1–12 |
| [162](../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)) | 36 | f88v 10, f89r1 10, f89r2 16 |
| [163](../../../images/163_89v_part_1006234.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006234)) | 12 | f89v2, #50–61 |
| [164](../../../images/164_89v_part_and_90r_1006235.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006235)) | 6 | f89v1, #62–67 at left, then herbal views H121–122 |
| [175](../../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)) | 27 | f99r, #68–94 |
| [176](../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)) | 20 | f99v, #95–114 |
| [177](../../../images/177_100r_1006248.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006248)) | 16 | f100r, #115–130 |
| [178](../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)) | 42 | f100v 13, f101r 14 + 15 across the fold near x5130 |
| [179](../../../images/179_101v_part_1006250.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006250)) | 13 | f101v, #173–185 |
| [180](../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)) | 28 | f101v 15, f102r1 4, f102r2 9 |
| [181](../../../images/181_102v_part_1006252.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006252)) | 18 | f102v2, #214–216, #218–227 and #229–233 |
| [182](../../../images/182_102v_part_1006253.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006253)) | 8 | f102v1, #234–241 |

The six scans 161, 162 and 175–178 contribute 153. The 12 scans carry 16 distinct folio labels. Both sides of the fold at f101r use one label, as do the two photographs of f101v. The term “small” refers to the series beside vessels. Some of these drawings have substantial leaves and roots together, notably #94, #114 and #201–204. Counting those again as new drawings would duplicate evidence.

## The three gaps

* **#39** is skipped in [the numbering code](../../build.py#L44). On 162, f89r2 x5510–9040 y1150–2580, two broad drawings #37–38 lie above writing and the row #40–45. The long tan strand to their right descends from #36. Its crop ends at y2145, but the strand continues beside the reddish fingers of #45. Inspect x8490–9020 y900–3330 before assigning the lower tip. No third drawing is apparent in the middle row.
* **#217** on 181, f102v2 x1265–1499 y537–750 is a tilted block with a blue face under a short run of writing. Unlike the lobed outlines around it, it has no visible stalk. The [earlier list](../../details.txt#L150) kept it without a proposed plant. It may still matter for interpreting the writing.
* **#228** is skipped in [the list](../../details.txt#L160). The strongest candidate is the little brown block at the right edge of 181, x2580–2710 y1160–1250. Two thin lines descend into it from the green part of #227. I treat it as the base of #227. Below the divider, x500–1250 y1400–2380, the small brown tuft beside the vessel and larger red swelling have separate stems (#229 and #230). The stain above #227 prevents a complete count of what was originally there.

## Boundaries that can affect a match

* On 175, f99r x940–1650 y1690–2150, #89 and #90 have separate upright necks. Curves from the pale swelling enter or pass across the striped one. Retain the two views but do not use their common strands as two independent clues.
* On 179, f101v x2089–2363 y1288–1789, narrow green blades #185 converge into the fold. On 180, x468–581 y1530–1790, several pale pointed tips appear between #191 and #196, angled back toward that fold. I suspect they continue #185. The join is hidden. An unfolded image could reveal another stem.
* On 180, f102r2 x6970–7200 y770–1000, a small hooked outline sits below the blue head in #206. No clear stem joins it, and I cannot tell whether it is part of the drawing. On 182, f102v1 x550–1580 y120–1210, a blot obscures the tops of #234–235. Distinct masses of long, red strands and pale, stepped strips remain visible below.
* On 161, f88r x1040–1470 y1220–1730, the two open collars below the green blade of #7 align with its tip. The stalk above bends back into the brown mass. Keep this detail within #7.

## Full plants and repeated edges

The 134 views occupy 129 page or panel addresses in 126 scans. Scans 4–113, 117–118, 120, 159–160 and 164–174 are represented. Five addresses have two views each, f27r ([53](../../../images/053_27r_1006126.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006126))), f40v ([80](../../../images/080_40v_1006153.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006153))), f42r ([83](../../../images/083_42r_1006156.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006156))), f43v ([86](../../../images/086_43v_1006159.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006159))) and f87v ([160](../../../images/160_87v_1043429.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1043429))). At f42r x1410–2559 y2690–3700 one fine strand reaches the neighbouring root. At f87v x480–2570 y2500–3680 the red roots cross. The two stems on each page can still be followed separately. By contrast, on f52r [103](../../../images/103_52r_1006176.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006176)) x330–2170 y2300–3550 the small shoot and large crown share a continuous red bar. I kept one view H104.

Scan 164 has two herbal panels beginning around x2962 and x5348. Scan [170](../../../images/170_94v_and_95r_1006241.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006241)) has three at x459, x2957 and x5349. The two leftmost blue hanging heads of H129, f95r1 x2950–3530 y1430–2450, reappear on the exposed strip of [171](../../../images/171_95v_part_1006242.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006242)) x155–460 y1680–2370. Their red and white tips and the green curl above agree. They provide no additional comparator. The Yale index calls [165](../../../images/165_90r_1006236.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006236)) “90r” while the [atlas assigns f90v2](../../build.py#L33). The leaf sprays and brown hanging root mass there are distinct from both herbal panels on 164. Use scan numbers to retrieve these images.
