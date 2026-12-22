# Blind scoring handoff · locked 17 December 2026

Two conditional claims about the photograph. Use the same physical wedge for the left and right comparison. A complete arrangement and versions cut at either or both sides of the rim remain separate explanations. Neither prediction counts characters.

**R.** More wedges with a visible rim on the right alone than on the left alone.
**T.** Given a right rim, more cases with two tall strokes immediately beyond than all clear alternatives together. T does not test the added value of a wedge over a rim alone. The tests share ink.

## Select before judging

Validator only. Use both faces of every test group in the public [split](../10-checks/split.csv) in scan order, unrotated indexed Yale TIFF pixels. No review of reserves by team 07. Retain all groups even if blank. No other captures, reader data, labels, fitting, manual additions or substitutions. Apply [nominate.py](nominate.py) with Python 3, Pillow 11.3.0 and NumPy 2.0.2. No trained weights. For each original `im` use the following calls, where `im` is a PIL image.

```python
from nominate import nominate, cards
crop = im.crop((200, 100, im.width - 200, 1100))
points = nominate(crop)
sheet = cards(crop, points)
original = [(x+200,y+100) for x,y in points]
```

The script's command line expects an already cropped lossless file and emits crop-relative coordinates. The code defines the fixed threshold, summed boxes, shaft test, 60 px inset, tie order and suppression of neighbouring peaks. Results apply only to those nominations. First give only the sheet to the selector. Number across 16 columns from 1, ignoring padding after the last point. Each 34 × 74 image places the candidate at (25,31). Freeze yes, doubtful and rejected IDs before revealing context. Do not select by adjacent rims. Edge fragments may still be visible.

Keep pointed left projections on a downward shaft, solid or hollow. Trace stroke midlines. Within ±4 px of nomination in x and y find the shaft meeting the base of a triangle. Its tip must extend ≥10 px to the left, its lower edge change height ≤5 px, its upper edge rise toward the shaft by ≥5 px, and the shaft extend ≥18 px down with ≤6 px horizontal drift. Round falling heads alone fail. Keep doubtful cards for context. Log any unresolved landmark as unclear.

## Score

Have a separate judge unaware of predictions check all retained cards in original context (at least x−155 to x+165, y−75 to y+75, widen to trace neighbouring lines). Use original pixel distances. No contrast remapping. Require two other visible low bodies with centres each within 150 px horizontally and 12 px vertically of the junction. Use centres of bounding boxes of low outlines excluding extensions, no rotation. Exclude high crowns, rules, illustration, other surfaces and unsupported rows. Check both sides have intact support including blank parchment. Classify doubtful eligibility as unclear. Log exclusions individually. Use the same extent for all proposed cuts.

* R — From the shaft centre on the right and triangle tip on the left inspect the first low outline outward. Require centre within 45 px horizontally and ±12 vertically from the junction level. Measure the rim alone excluding links and trailing extensions. Require width and height each 10–38 px inclusive and a light interior containing a 3 × 3 pixel square. Allow at most one break ≤2 px between visible endpoints. Include round heads with tails, flag these separately. A horizontal connector may intervene. Another low trace or slant first, an open bend or intact blank field scores absent. Record right only, left only, both, neither or unclear if either side is uncertain.
* T — Freeze the right rim call even when the left is unclear. With a clear right rim require the first upright centre 0–45 px beyond its outer right edge, then a second 7–32 px farther right. Measure centres at 12 px above junction level. Both strokes must reach within 12 px of that level and rise to at least 30 px above it, linked by a visible high stroke at least 20 px above level. Allow tilt and crossings. A low bend, slant or other body first, a single long stroke with only a short high return, or blank support fails. Do not borrow a descending stroke from above. Obscured contacts, borderline distances, ambiguous contours or competing row assignments are unclear. No clear right rim means ineligible.

Log original coordinates, visible landmarks, proposed cuts and uncertainty. Where nominations share disputed ink or gap, take the transitive union once per contrast, first ID in scan and card order as key. Retain all readings. Conflicts or uncertain duplicates are unclear. Context overlap alone does not merge. No score for unexamined ink. A missing file, changed script, broken masking or incomplete scan ledger invalidates the run. Record failures without tuning.

## Decision per prediction

Within each leaf sum +1 for right only (T success), −1 for left only (T failure), 0 for ties or unclear. Report counts and signed leaf totals separately. At least four nonzero leaves required per claim. Fewer means insufficient. Otherwise a strict majority of nonzero leaves positive supports the prediction, a strict negative majority contradicts it and equal numbers tie. Also show the result assigning every unclear eligible observation against the prediction. Flag any reversal as fragile. This is a fixed descriptive replication criterion. No population significance, pooled reader votes or combined R and T score.

Development informed these rules. Relative to the [development design](design.md), the lock makes the tip rise, nomination tolerance, centres, tail treatment, link height, masking and leaf criteria explicit. Development visual calls were not made blind to hypotheses and have not been rescored to simulate this test.
