# Coordinates, coverage and spacing

Every position refers to the original TIFF, origin upper left, with right and bottom bounds excluded. Integer positions are recorded locations. Their precision varies with ink loss, stroke contact and the viewing interval a reader chose. A line ID is local to one scan, panel and reader. Its initial letter is the pass. Inspection direction is not a proposed order of composition or reading.

## Where the reading stops

1. [Run endpoints](runs.csv) preserve the first and last short boxes in inspection order as well as a bounding rectangle and the exact list of span rows. The list is essential for interrupted or curved paths. A rectangle around a half-circle contains most of a disk outside the actual reading.
2. [Next windows](frontier.csv) give at least one specific continuation or unresolved target per panel. The window limits are search coordinates. Where readers differ, their own notes and the two endpoint records remain separate. The [comparisons](review.md) explain important discrepancies.
3. [Row guides](guide-status.csv) order the long horizontal fields. The lead used the original images in [paired survey views](navigation.md) to mark likely row heights, one local guide at a time. [Field coordinates](fields.txt) use TIFF x and reduced sheet y. The corresponding source y is the panel top plus four times sheet y minus 144. The [guide script](guides.py) keeps those hints and locates a nearby dark pixel within ±21 rows and 160 columns, preferring small vertical displacement. It uses grayscale below 135, with at least ten qualifying pixels in the search rectangle. A dark point may be an ascender from another row, ornament, damage or drawing. A course can drift past the chosen x, split or recur in another field. The list is a way to return to the image, not a row census or inferred segmentation. No guide or search width is a span.
4. The [routes](routes.txt), [continuations](continuations.txt), [last targets](ends.txt), [seam windows](seams.csv) and reader reports locate detached, radial, rotated and curving writing. The guide points cannot stand in for these paths. To resume on a circle, start at the last actual box or the specified break and use the neighboring band and drawing to check the radius.
5. The [support table](support.csv) gives candidate overlaps for every new span. A counterpart must share at least half the smaller width and half the smaller height, using the smaller dimension independently on each axis. A single footprint has no such counterpart. This conservative lookup can miss a partially shared course. A tall box can intersect a neighboring row. An overlap is no proof of agreement on shape, course, ink identity or sign count. The previous-box column counts pixels in that new interval covered by the union of first-version reader boxes. It flags possible reprises, including contextual overlap, without adding any previous span to this supplement. Earlier passes by the same reader use the same geometric test. The status of a guide point is exact membership in recorded boxes only. No unmarked area is automatically a missing row.

## Gap convention

All readers were assigned **preceding** within the same local traversal. [Gap records](gaps.csv) preserve the two row references and local direction of midpoint movement. No values were shifted, mirrored, averaged or supplied from the guides. Blank means unmeasured, including many curves. A projected horizontal interval is not a distance measured around a rim. Counts using different height bands or cutoffs cannot be interchanged.

|Reader|Direction|How to use reported pixels|
|---|---|---|
|01|Increasing x|A and B blank. C–E selected clear columns in overlapping height with green channel at least 140. See exact strips in each report.|
|02|Decreasing x|Longest run of columns with no grayscale below 130 across combined box heights between disjoint windows, at least five columns. C–E often use estimated 85 px bands.|
|03|Increasing x|Estimated from chosen visible horizontal edges.|
|04|Decreasing x|Estimated clear columns on the selected row. Some unmeasured space is inside a box.|
|05|Increasing x|A and B blank. C–E selected columns with grayscale at least 135 throughout the row band.|
|06|Decreasing x|Visual subtraction of selected edges on the relevant course.|
|07|Increasing x, down verticals, clockwise around rings|Only E on 86v3 has widths. Grayscale at least 145 in three specified height bands. Directions change locally at turns.|
|08|Decreasing x, up verticals, counterclockwise around rings|A blank. Subsequent measured values are horizontal separations of estimated projected edges above five pixels.|
|09|Increasing x, down steep groups, clockwise around rims|Selected strip in A on 86r3 with grayscale at least 150, x3597–3611 at y5740–5824. Other intervals left blank unless marked.|
|10|Decreasing x, up steep groups, counterclockwise around rims|Visual clear columns on selected horizontal runs. Follow the individual notes on rotated groups.|

The [interruptions](interruptions.tsv) preserve standalone raw gap windows with no described writing, including the spray on 152. They remain outside the observed-span table. Their removal leaves the original sequence numbers intact. Descriptions of marks, faint groups and alternatives within a span remain verbatim. See [origins](origins.csv) for the corresponding raw line and report. Counts in the [ledger](ledger.csv) include interruptions.

The origin check caught a change made as reader 09 finished. A11 on 86r3 had a preliminary right edge of 5340 and already noted that the arc reached x5385. The final exclusive edge is 5386. [Both records](reader-finalization.tsv) are preserved. The merged table uses the final reader file throughout.
