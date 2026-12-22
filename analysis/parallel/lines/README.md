# Blocks and lines before words

[Inspect f114v](../index.html#202/0/block/3) · [Inspect f115r](../index.html#203/0/block/6) · [Full width](overview.png) · [Close view](example.png)

The green line numbers identify **proposed beginnings of physical blocks**. The next green number ends the preceding selection. We can now compare what recurs at the beginning, inside and at the end of a block without first deciding which spaces separate words. A block might be an entry, part of a list or several sentences. The layout alone leaves that open.

## Why these divisions?

The two consecutive pages already have line editions with positions beside stars. We chose them for that reason. Two fresh readers inspected the ordinary Yale photographs without those editions or earlier hypotheses. Their [first](reader-east.md) and [second](reader-west.md) reports give the opening coordinates, nearby margins and preceding endpoints. Both chose the same starts as the existing editions. The assessments use the same photographs and the same model. Their agreement supports a reproducible layout reading. It cannot establish the grammatical role of a star.

| Leaf and source | Body rows | Proposed starts |
|---|---:|---|
| [f114v](../../../images/202_114v_1006273.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006273) · [line edition](../114v/index.html) | 41 | 1, 6, 8, 11, 14, 18, 20, 23, 26, 29, 33, 36 |
| [f115r](../../../images/203_115r_1006274.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006274) · [line edition](../115r/index.html) | 45 | 1, 4, 8, 10, 13, 19, 22, 26, 29, 35, 37, 40, 42 |

[Source files, provenance and SHA-256](../../grounding/sources.tsv#L201) · [f114v overview](check-202.jpg) · [f115r overview](check-203.jpg)

- **Nearest star.** On [f115r](../index.html#203/0/block/6) the red star near x215 y1280 is closer to the low writing of line 18. The tall loops of 19 reach up beside it. Line 17 continues to x2246, 18 ends by x1244, and 19 reaches x2290. The return to full width favours 19. Compare [the area around the star](end-18.png) with the [original crop](junction.png), x103–2323 y1070–1515. The straightened view changes vertical distances. Use the right pane to judge placement.
- **Short endings.** On [f114v](../index.html#202/0/block/3) line 7 extends almost to the margin. A pale star and the opening beside it near x560 y745 still favour a break at 8. Shortening alone misses this one.
- **Tall openings.** On [f114v](../index.html#202/0/block/9) near x615 y2060, two conspicuous uprights at the beginning of 28 follow a full row without a corresponding star. Both readers keep 28 inside the block beginning at 26. The partial stars farther left lie across a leaf edge.

The starting points are stronger evidence for grouping these rows than for any sentence division. The [earlier line comparisons](../../line-context/report.md) found an apparent ending recurring inside continuing writing. To test a sentence boundary, first hide the stars and the line breaks and ask whether a recurrent ending and the following opening predict a division on fresh pages. Check for the same pair inside blocks and at ordinary line wraps. Retain competing word divisions throughout.

## What the view changes

Press **L** to switch between ink positions and straight rows. Selecting a block centres the two panes on its writing. Each pop-up keeps the original coordinates and shows the physical line, plus the proposed block where available. Line numbers start again on each page. Adjacent figures and the fold can split a line into several segments.

[The build](../build.py) maps the recorded segments to [physical rows](../../dictionary/10-review/visual/batches.json). Run identifiers carry this correspondence to the [display map](map.js). The layout adds no word or sentence boundaries. Of 4,564 numbered rows, 396 intersect a recorded ring or contain rotated writing and three on f116v consist entirely of [material set aside](../review/scope/README.md). The straight view therefore covers 4,165 physical rows across 194 scans. A detached label with no physical row number stays in place. The block menu currently covers these two leaves only.

[The layout](layout.js) uses the median height of the symbol centres on each row, adjusting neighbouring levels to keep them distinct and to avoid isolated marks. Across the complete scans with separate slants, 156,102 symbols have a level position. Of those, 512 move horizontally to prevent overlap on a common line. The largest adjustment is under 10 original pixels. These are display positions. Measure the parchment and any overhang on the original. The indexed runs, signs, angles, uncertainty flags and image rectangles are unchanged.

Run `python3 build.py` and `python3 check.py` from analysis/parallel. Run `node lines/audit.cjs` there to check all three G13 settings, page edges, symbol clearance and totals. Run `python3 lines/verify.py` with local Chrome for the screenshots, block links, controls, hover and pin tests. The two overview images use vips resize at 0.235 of the full size. The detail uses vips crop at 103 1070 with size 2220 by 445, then vips resize at 0.53.
