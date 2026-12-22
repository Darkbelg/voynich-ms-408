# Gap handoff

The requested convention was **following** the recorded portion, in local inspection order. This means toward the next observed span in the same run. All scan orders are in [assignment.csv](assignment.csv). The reversed scan sequence does not reverse local coordinates. No gap crosses run IDs in the combined table. Empty fields mean unmeasured. Widths are projected in original pixels and are visual estimates, not arc lengths, inferred spaces or clean columns through all adjacent ink. See each reader’s own notes for errors and what ink they ignored. There is no harmonization or reassignment.

Reader | Convention and traversal
---|---
01 | Following toward increasing x, near baseline, all passes
02 | Following toward increasing x, all passes
03 | Following toward increasing x, including top and bottom curves. Increasing y down left and right sides on later passes. Oblique samples preserve the stated path. Three approximate exceptions below.
04 | Following toward increasing x. Downward inspections of the side bands do not by themselves imply a measured gap.
05 | Following toward increasing x or down the vertical strip P. R measures framing ink. Batches 2 and 3 left gaps blank. Batch 4 uses increasing x.
06 | Following toward increasing x. Downward samples in 1–2 have no separate vertical measurements. Batch 3 unmeasured. Batch 4 measures increasing x in the red row.
07 | Following toward increasing x or increasing y down a bend or radial strip. In batch 1, 123 A includes a neighbouring rise from below. The reported 49 px goes to this rise.
08 | Following toward increasing x, or increasing y on vertical strips and descending arcs. The phrase “bottom to top” in pass 1 describes the bottom edge to the next top edge. Order and projections can be checked against the stored rectangles.
09 | Following toward increasing x in 1–2, increasing y down the side in 3–4. Body-level estimates.
10 | Following toward increasing x in 1–2. Following toward increasing y in passes 3–4.
lead | Separate supplement, following toward increasing y of the original on the right bend.

The [audit](gap-audit.tsv) reports for every numeric field whether it coincides exactly with the distance to the next rectangle, without changing a value. Even an exact coincidence cannot establish separation of the ink. For reader 03 in batch 1 compare [notes](03/notes.md) and [raw spans](03/spans.tsv). At 114 third order 3 the estimate is 50 px against x1781–1829 (48). At 115 top order 2 it is 62 against x953–1014 (61). At 116 top order 1 it is 24 against x1116–1139 (23), with x1140 in the notes. These are small relative to uncertainty from faint endpoints.

The fourth unresolved flag is an axis tie. At 130, 72r3, reader 10, [b4p4-inner 2](10/spans4.tsv), the reported 13 px matches both x7431–7444 and y1137–1150. [The observer specifies increasing y](10/notes4.md). Keep the vertical interpretation. Overall, 332 measurements match only increasing x, 58 only increasing y, one matches both and three are approximate. These counts describe the 394 filled fields. No values were filled from box arithmetic.
