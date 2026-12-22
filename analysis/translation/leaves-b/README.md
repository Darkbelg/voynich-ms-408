# Blade counts in the ingredient drawings

[Illustrated review](index.html) · [All 238 drawings in F order](counts.tsv) · [Twelve Yale sources and checksums](sources.tsv)

A count can test a proposed reading only if we can decide which parts to count from the drawing itself. I found 16 clear junctions in 16 different drawings, 21 possibilities and 201 exclusions. I recorded one focal junction per drawing, giving priority to a terminal cluster. Repeated pairs lower down appear in the notes. These are counts of shapes, with no inference about the botanical identity of a leaf, leaflet or head.

| Blades at a junction | Clear | Possible |
|---|---|---|
| 2 | 11, including 8 pairs along continuing stems | 12 |
| 3 | 4 | 6 |
| 4 | 0 | 1 |
| 5 | 1 | 2 |
| 6 or more | 0 | 0 |

- **Two**. F065, F129 and [F193](index.html#F193) form terminal forks. F193 has two teardrops above a short brown stump at f101v, x1596 y1497 ([TIFF](../../../images/180_101v_part_and_102r_1006251.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006251)). Compare the three pairs on successive levels of [F117](index.html#F117).
- **Three**. [F178](index.html#F178) has three toothed blades at the end of one bent stem, f101v, x1110 y1126 ([TIFF](../../../images/179_101v_part_1006250.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006250)). F190, F192 and F199 are particularly useful checks. Their terminal groups each have three blades, while the stems carry seven, four and seven in total. See [F192](index.html#F192), x1167 y1358 on [scan 180](../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)).
- **Four**. [F195](index.html#F195) has four distinct blades sweeping right above a short ochre root, f101v, x2318 y1373 ([TIFF](../../../images/180_101v_part_and_102r_1006251.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006251)). The lowest stalk leaves the wedge a little below the others. The count of blades is clear, the single origin less so.
- **Five**. [F150](index.html#F150) has five separate toothed blades narrowing to the summit of a single shaft over a red horizontal root, f101r, x3439 y1425 ([TIFF](../../../images/178_100v_and_101r_1006249.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006249)). Compare F040 with a possible lower pair, and F197 with two fans of five on different branches, some bases merging.
- **Six or more**. [F124](index.html#F124) shows six curved blades emerging successively on a short shaft, f100r, x1740 y832 ([TIFF](../../../images/177_100r_1006248.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006248)). F222 has six tips on one continuous green strip. F183 has at least seven fingers with a broad uninterrupted green base. F205 illustrates a division that follows a neighbouring root. I found no secure group of six or more at one point.

## What was counted

I followed each outline toward its root. Separate narrowing stalks meeting in one tight fork or opposite on a single level qualify as clear. The width of the fork matters more than exact symmetry. I marked an offset or partly hidden attachment possible. Repeated forks, separate stalks on a broad crown, continuous lobes, apparent cuts or splits without independent stems, and descending root fingers do not establish this count. No tear is assumed from a pale streak alone.

In [counts.tsv](counts.tsv) terminal denotes an end fork, node a lateral pair, and fan an uncertain spread at one short base. Rejected counts describe tempting totals or projections only. Empty count fields carry no inferred value. The box is left, top, right, bottom on the ordinary TIFF. Approximate x and y locate a sampled junction or problem area from its upper left image origin. Unmarked rejections use the full box. No text was transcribed or used for selection. A follow-up test could compare F190, F192 and F199 using the same fixed choice of terminal count versus whole-stem count. This survey alone establishes no reading.

## Evidence and reproduction

I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) at the start. I used the F entries in the [drawing index](../../herbal-index/voynich.tsv) in order, from F001 through F241 with F039, F217 and F228 absent. Sampling the file header and tail initially exposed descriptive fields for F001–006 and F236–241. I also recognized some drawings from earlier work. This was an independent image judgment, with no claim of complete blinding. The scripts take only identifiers, folios, scans and boxes from that index.

The [first visual pass](visual.txt) used [existing F views](../../herbal-index/views/). I inspected 98 distinct boxes directly from the [ordinary scans](../../../index.csv), including 17 at native resolution. [Sheet observations](checks.txt) use sheet coordinates. [Detailed observations](details.txt) use coordinates relative to the original F box and take precedence. For instance, the closer image of F131 corrects my initial seven to eight spiny heads overall, three at the central tip. The [source register](../../dictionary/10-review/corpus/sources.csv) provides retrieval dates and institution. The build verifies every TIFF against its recorded SHA-256.

Run `python3 -B build.py` from this folder to rebuild the table, sources and gallery. To recreate the temporary survey sheets and native crops run `python3 -B photos.py` and `python3 -B verify.py`. The latter produces the 90 primary checks, nine extra views including a repeat of F094, and the 17 details.
