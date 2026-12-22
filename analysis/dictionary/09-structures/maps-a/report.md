# Corrections to the first 106 development scans

The [page review](review.tsv) covers 1–36, 43–82 and 89–118. The [edits](edits.tsv) make previously missed runs visible for comparison and remove repeated slices of the same ink. They do not establish characters, spaces, reading direction or a translation. The earlier map and both readings of scan 3 remain unchanged.

## What changes for a reader

* On [2r, scan 5](../../../../images/005_2r_1006078.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006078)), inspect (2325,1405)–(2487,1489). A hooked stroke, two tall shafts and low curves extend across the pointed leaf and onto blank skin. A leaf outline alone would not explain the separate chain beyond the point. Compare this isolated run with writing in rows before treating it as a plant name.
* On [13v, scan 26](../../../../images/026_13v_1006099.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006099)), the bottom left row continues after G19.2 across a clear gap. Three dark forms at (1494,2645)–(1609,2706) change which group a reader would compare as the row ending.
* On [65v, scan 118](../../../../images/118_65v_1006191.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006191)), follow the shaft between the upper curl and the dark foot in (2087,2306)–(2216,2426). Previously G1.2 and G2.3 separated that path. Contrast the little arch above the low row at (1951,2568)–(2144,2666). It has no equally clear connection. Its inclusion preserves context and leaves its affiliation open.
* [57v, scan 114](../../../../images/114_57v_1006187.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006187)) and the left edge of [58r, scan 115](../../../../images/115_58r_1006188.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006188)) show the same outer arc. Turn both 270° clockwise. Compare 114 (2749,1066)–(2892,1697) with 115 (0,1033)–(75,1679). Two dark double bends followed by an oval and pale kink recur before the paired high heads. Count this once. The repeated edge view is useful for checking the match.
* Three small marks align in a root gap on [4r, scan 9](../../../../images/009_4r_1006082.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006082)), (1665,2956)–(1707,3098). A dark ring falls between two bends. Drawing details remain plausible. Look for repetitions away from plant outlines before interpreting these as writing. The zero turn preserves the scan orientation.

## Scope and reconciliation

Ten fresh readers divided scans 4–36 and 43–82 and 89–116 between them. The lead reviewed 1–3 and 117–118, independently checked turned passages on 114 and revisited selected margins and examples. See the [separate observations](raw/), including [the ring reader](raw/r10-edits.tsv), [second ring inspection](raw/second114.tsv) and [supplementary edge views](raw/margins.tsv). The readers used the same [final boxes](../../08-concordance/mapping/groups.csv) on Yale originals. Full overlays and close continuous views can expose missing strokes but share the earlier map's starting assumptions. No transcription was used. The reserved blocks were omitted.

On 114, G1.21 and G1.22 at (1819,2513)–(2017,2623), turn 180°, one inspection proposed a combined span. The other kept the crossing separate. The bare crop shows a narrow clear space below the projecting head, so the revision keeps two selectable regions and includes the whole dark lobe with the crossed shaft. The rectangles overlap. This remains a possible single run. On 114 the hook at (2085,1836)–(2144,1897) gets its own view along the inner ring although the corner of radial M13 already included it.

The review checks all pages at overview scale and selected passages in detail. It leaves some pale strokes, fine tips, illustration contacts and internal gaps unresolved. Facing-page fragments, foliation, binding marks and possible ornament are retained with cautions where useful. They should be separated from manuscript text before counting. Some edges show too little to group.

## Applying the proposal

The 1,790 edits on 104 scans comprise 1,511 replacement drawings, 120 additions and 159 exclusions. Remove each of the 2,618 distinct referenced old boxes once by scan and ID, then insert every draw row. This gives 9,731 views from 10,718 in the assigned range. Splits reuse IDs and some rows also absorb adjacent pieces. Box totals measure selectable regions only.

The merge checked scan coverage, source paths, IDs, image bounds, turns and exact exclusion rectangles. Coordinates are original pixels with right and bottom excluded. [Sources](sources.tsv) gives local TIFF paths, Yale links and SHA-256 values from the [project index](../../../../index.csv). No new downloads. The [overlay helper](look.py) recreates the views from the originals. The [merge script](checks/collect.py) runs from this directory.
