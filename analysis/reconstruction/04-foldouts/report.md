# Figures and foldouts · Development freeze 1 · 17 December 2026

Ten readers inspected all **20 eligible scans and 28 mapped panels** in three batches. The [merged table](spans.tsv) contains 3,190 short observations in 547 reader-specific line groups, with 650 recorded widths. All 28 panels have writing and all remain **partial**. No scheduled batch was interrupted. The [Yale image list](sources/links.md) links the offline originals and their public counterparts in [Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046).

The strongest local result is the arrangement on [75v, scan 136](lead/136_290_970_2390_1980.png). Each of ten spaces above the figures has two short rows. Their height changes with the drawing. A horizontal cut across the whole band would mix rows. The [twenty-row supplement](lead/series.tsv) and [comparison notes](reconciliation.md) preserve alternative divisions and examples from every pair. No identification of what the rows mean follows.

## Scope and limits

- The [public split](../10-checks/split.csv), [notice](../10-checks/READY.md) and [protocol](../10-checks/protocol.md) were applied before opening images. Scans 139–140 and 147–148 were excluded without inspection. The first eligible scans for readers 02 and 05 were therefore 138 and 149. No pair required reassignment. No transcript, old reading, sign list or external interpretation was used.
- [Assignment order](assignment.csv) has one entry per reader and eligible scan. [Ledger](ledger.csv) lists 30 actual batch assignments and separate returns. The lead used High. The ten readers used the inherited model with explicit low effort and fresh contexts. Follow-ups continued those original contexts. Readers worked separately. The shared photographs and model limit the independence of their observations.
- Batch one yielded 761 records from upper writing and nearby isolated groups. Batch two added 1,068 from two positional anchors per panel, including lower and rotated writing. Batch three added 1,361 from matched rectangles around short rows, figures, paths, margins, continuous blocks and folds. The target coordinates and inspection orders are in the individual assignment files. The [survey](lead/survey.png) and views of [155](lead/155.png), [156](lead/156.png), [157](lead/157.png) and [158](lead/158.png) are navigation images. Actual readings use original-scale crops.
- Opposite orders apply to assigned panels. Readers sometimes chose different adjacent lines or opposite portions of an arc. Reader 01 extended scan 135 after opening 136. Reader 02 revisited 138 after the other third-batch rectangles. Earlier coverage notes are snapshots and later batches fill only part of those gaps.
- [Fold comparisons](folds.md) match secondary strips on 155 to 154 and on 157 to 158. No spans were taken from those duplicate edges. The backing on 156 remains unidentified. On 158, moving across a mapped panel edge does not create another instance. Where shadows obscure ink, continuity remains open.

## What remains

[Scan totals](coverage.csv), [panel totals](panels-coverage.csv) and [region totals](tiles-coverage.csv) measure the union of the ten readers’ span rectangles in original TIFF pixels. At most 500 × 500 pixels per region, clipped at panel boundaries. Of 1,328 regions, 925 contain no recorded span. The boxes cover 10,572,751 of 284,466,742 pixels. Both readers cover 5,954,069 of those pixels. **273,893,991 pixels lie outside the boxes.** These figures include backgrounds, blank margins and illustrations. Inside a box there may be incidental ink from a different row. Outside it the photograph may have been seen in context. The figures cannot estimate the proportion of writing read or the number of signs. No broad context view counts as detailed coverage. The separate lead supplement is excluded from all these totals.

|Scans|Detailed areas include|Still incomplete|
|---|---|---|
|135–138|Tapered enclosure, rows above heads, marginal strokes, hands beneath dotted arc|Flanking and lower blocks, intervening rows and remaining marginal traces|
|141–146|Vessels, curved extension, pool border, upper figures and nearby short rows|Ends and interiors of long blocks, thin side writing and picture boundaries|
|149–154|Lower figure groups, arches, winding path, canopy and pool labels|Remaining main rows, labels beyond target rectangles, faint boundaries|
|155–157|Upper, middle and lower bands, circular rims, sideways sectors and inverted rows|Intervening paragraphs, interior columns, concentric rows, central faint strokes and outside marks|
|158|All six panels, selected rims, marginal group, upper-right return, small ring, middle fold, lower-right diagonal groups|Other rim sectors, interior and radial groups, connectors, faint marks and ink beneath the fold|

## Using the records

Coordinates are integers with origin at the upper left and exclusive right and bottom edges. Line IDs and order are local to each reader, scan and panel. Boxes can overlap. A line ID can describe an arc or non-writing marks. Neither boxes nor descriptions are an alphabet. [Line envelopes](lines.csv) summarize the individual boxes and how the first and last midpoints differ. Keep the individual spans for curvature. [Paired intersections](intersections.csv) list positive-area overlaps by merged file row, counting the header as row one. They locate possible comparisons, including accidental overlap between rows. Do not count intersections as matches or independent evidence.

**Gap values refer to the preceding span in local inspection order.** [Gap handoff](gaps.md) lists the ten methods, direction changes and exceptions. [Gap context](gap-context.csv) records the adjacent row IDs without shifting any values. The empty field is unmeasured. Widths depend on the chosen height, faint edges, projection and threshold.

[Origins](origins.csv) reverses the merge. Raw files stay unchanged. Reader 05 reused B on scan 154. The second run, raw lines 75–81 above the pool, is B.upper in the merge. Reader 06's first file passed a column count but contained an invalid coordinate at row 34 on scan 153. The reader reinspected the crop and [documented](readers/06/correction.md) the two [replacement rows](readers/06/correction.tsv). No inferred coordinate was inserted. No differences in shape, divisions or gaps were resolved by vote.

## Original reports

- Reader 01 · [batch 1](readers/01/report.md) · [batch 2](readers/01/report2.md) · [batch 3](readers/01/report3.md)
- Reader 02 · [batch 1](readers/02/report.md) · [batch 2](readers/02/report2.md) · [batch 3](readers/02/report3.md)
- Reader 03 · [batch 1](readers/03/report.md) · [batch 2](readers/03/report2.md) · [batch 3](readers/03/report3.md)
- Reader 04 · [batch 1](readers/04/report.md) · [batch 2](readers/04/report2.md) · [batch 3](readers/04/report3.md)
- Reader 05 · [batch 1](readers/05/report.md) · [batch 2](readers/05/report2.md) · [batch 3](readers/05/report3.md)
- Reader 06 · [batch 1](readers/06/report.md) · [batch 2](readers/06/report2.md) · [batch 3](readers/06/report3.md)
- Reader 07 · [batch 1](readers/07/report.md) · [batch 2](readers/07/report2.md) · [batch 3](readers/07/report3.md)
- Reader 08 · [batch 1](readers/08/report.md) · [batch 2](readers/08/report2.md) · [batch 3](readers/08/report3.md)
- Reader 09 · [batch 1](readers/09/report.md) · [batch 2](readers/09/report2.md) · [batch 3](readers/09/report3.md)
- Reader 10 · [batch 1](readers/10/report.md) · [batch 2](readers/10/report2.md) · [batch 3](readers/10/report3.md)

## Provenance and verification

[Filtered image metadata](sources/index.csv) preserves original filenames relative to the project root, Yale URLs and IDs, dimensions, sizes and verified SHA-256 values. The local creation date is recorded separately from the unknown original retrieval date. [Panel metadata](sources/panels.csv) and [navigation checksums](sources/navigation.sha256) document the inputs. No new external sources were used. TIFFs remain in their original location. Derived crop filenames give the scan, panel and original bounds, or a context suffix for a reduced panel view. Lead crop names use the scan followed by bounds.

[Build script](build.py) checks the schema, source bounds, paired assignments, repeated IDs and report links while producing the tables. Run it from this directory on a working copy. The [freeze manifest](frozen.sha256) covers the team files except itself. Verify from the team directory with `shasum -a 256 -c frozen.sha256`. Keep later work separate from this snapshot.
