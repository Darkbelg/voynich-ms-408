# What a broad opening predicts

17 December 2026 · Spacing pilot · [Frozen prediction](predictions.md) · [SHA-256](predictions.sha256) · [All sources and readers](sources.md)

**Keep the openings as evidence of grouping. Leave the boundaries open.** On ordinary rows, a relatively wide opening more often has ink reaching down on its left than on its right. Narrow openings nearby show little such imbalance. Broad openings also tend to have smaller seams between them. Both findings fit repeated runs of writing. A writer allowing room for particular stroke shapes could produce both without any stable larger unit. The evidence does not establish a word, a reading direction, or a gap width that always separates units.

## Two places to check

On **78v**, follow the first rising row across TIFF (980,320)–(2170,475). The rightmost part has a low curl just before a clear stretch at **(1938,349)–(1990,376)**. It sweeps down on the smaller-x side. The clear stretch covers 51 samples along the row, about 2.55 times the local small-body height. A 3 px seam at (1882,365) has no comparable low extension on either side. In that same row the 40 px opening at (1621,387) also has no scored low extension. A high sweep makes even its width debatable. [Full context](../passages/A3.png) · [Local TIFF](../../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215)

On **114v**, inspect the first row at **(1158,1614)–(1184,1639)**, with surroundings (1060,1560)–(1280,1680). A low series ends in an upward return. Across the 26 px opening a narrow upright descends on the **right**. The nearby 1 px seam at (1114,1625) scores neither side. Both readers saw roughly the same opening, and changing the ink threshold gives 25–26 px. This is a genuine reverse case. Across this page wins and losses balance, six each, with 18 ties. [Full context](../passages/B4.png) · [Local TIFF](../../../images/202_114v_1006273.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006273)

## What was measured

Two fresh readers per batch examined the four windows in opposite orders. I traced the continuous writing using the supplied images, checked the paths against the ink and compared the notes without using votes to assign boundaries. [Reconciliation](reconciliation.md) gives reader line references, alternatives and coverage by window. The [source register](sources.csv) contains local paths, Yale links, dates and all verified digests. The 20 PNG dimensions matched the native crop extents. Page JPEGs were for orientation only. This deliberately varied sample cannot give volume-wide rates.

* I examined all 20 central rectangles with their surroundings. Of 147 traced paths, 138 have centre samples inside the rectangles. These comprise 85 ordinary row traces, 17 arcs, 26 isolated runs, six edge fragments and four marginal rows. Nine additional traces document context where the body falls outside. The central rectangles include blank ground, objects, tips and damage. I left these unassigned where no row could be defended. The readers sample rather than enumerate fine contacts.
* [Coverage](coverage.csv) lists every path, original TIFF polyline and strip envelope including context. [Map](map.csv) contains 3,729 occupied spans and 3,765 clear spans intersecting the window by centre samples. Of the latter, 133 touch a trace end, 35 straddle a study edge, and 3,597 are internal. Another 43 internal openings lack a full flank. A projected occupied span preserves possible touching or overlapping forms as a single interval of unresolved interior structure. It gives no count of underlying characters. The notes locate possible joins inside it. Pale hairlines, holes within forms, paint or neighbouring ink can remove or create seams.
* I chose an approximate small-body height H of 16–20 original pixels per passage from the repeated low forms. H is a scale estimate, not a claim that every form has this height. A polyline through the body gives a local tangent even on steep arcs. The opening is a sequence of clear normal sections within 0.63 H of the centre. The outcome samples separate bands 0.70–1.37 H below, one H along the row on each side. It records low dark ink, with no inference about which stroke owns it. Page left and right are geometric. The [frozen method](predictions.md) specifies all thresholds, interpolation and scoring.
* On each ordinary row with at least ten internal openings with usable flanks, take each opening wider than at least 80% of that row's openings. Match the closest lower-ranked opening (strictly narrower fraction below 0.5) 2–12 H away on the same row. The wider openings span **9–79 px**, median 31, the controls **1–8 px**, median 3. This compares extremes. Middle ranks remain in the map. Rank cannot establish a natural division into two classes.

## What held up and what failed

The primary comparison covers 84 ordinary traces on 15 scans. C4 track 1 has only nine eligible openings. For each pair compare left-minus-right low ink at the wider opening with the same difference at the control. Higher is a win, lower a loss. There are 477 distinct controls for 505 comparisons. Overlapping flanks, repeated controls and shared pages preclude treating these as independent trials.

|Opening|Only left low|Only right low|Both or neither|
|---|---:|---:|---:|
|Locally broad|141|47|317|
|Nearby narrow|35|49|421|

**159 wins, 279 ties and 67 losses.** Fourteen scans have more wins than losses, one ties. Many openings carry no diagnostic evidence. The upper band was also examined during discovery. It shows a smaller difference, with 130 left and 100 right detections for wide openings against 121 and 114 for controls, counting both sides when both register. I selected the lower band after looking. This is hypothesis formation. [Every pair](pairs.csv) · [Results by scan and layout](results.csv)

|Check|Wins|Ties|Losses|
|---|---:|---:|---:|
|Both widths stable to ink threshold changes|83|140|32|
|Number of nearby openings differs by at most one|111|206|48|
|Trace displaced 3 px upward|180|247|68|
|Trace displaced 3 px downward|148|297|84|
|3 × 3 mean before detecting ink|127|270|63|
|Arcs, exploratory only|17|38|8|
|Edge fragments, exploratory only|6|7|1|
|116v marginal rows, separate|4|29|2|

The variants remeasure and rematch, except for the first two subset checks. [Sensitivity output](sensitivity.txt) uses the numeric column order in results.csv starting at eligible_gaps. On the arcs the side convention follows the polyline, and drawing lines can enter the flanks. B2 supplies ten arc wins, C2 has two wins and three losses, D2 four each. No isolated trace qualified for a pair. Do not transfer the ordinary-row rule to those layouts.

**Crowding and drawing edges.** I counted other eligible openings within 6 H along the same row. Where there were at least seven, the median opening was 5 px (0.26 H), compared with 6 px (0.32 H) elsewhere. This proxy partly depends on the gaps themselves. In the denser group the comparison weakened to 41 wins against 24 losses, with 87 ties. On selected rows where a leaf, flower, branch or vessel approaches an end, the median within 8 H horizontally of that end was 6 px across 59 openings. Farther away on those same rows it was also 6 px across 331. Only ten matched wide openings were near those ends, seven ties, two wins and one loss. The [listed endpoints](score.py) are approximate, not a measurement of every illustration contour. This small check cannot exclude local compression. No large distance across a drawing was classified as a gap.

**Do the openings delimit runs?** In the 84 ordinary traces, 30 neighbouring pairs of eligible gaps both ranked high, versus 77.83 expected if each row's high ranks were placed uniformly among its eligible gaps. With one intervening gap the counts were 41 versus 75.44. The expectation for each candidate pair is k(k−1)/[n(n−1)] for k high ranks among n openings. On B1 there were five adjacent pairs against 3.88 expected, so the tendency is not uniform. [Per-row counts](runs.csv) · [Calculation](runs.py)

This last comparison is descriptive. Rearrangement removes the constraints of stroke geometry too. A curled end that needs room and a following cluster of linked strokes can explain both the spacing and the flanking ink. A narrow projected seam may even be internal to one shape. To favor a stable larger unit I would want the same combinations of shapes to retain boundaries under changed crowding and across different neighbouring shapes, with shape-matched controls. Losing the side effect on fresh ordinary rows would weaken even the narrower claim.

## Audit and handoff

The [reader files](readers.sha256) are unedited. All ten agents were launched with fresh contexts and Low effort, verified running and later completed. No new external sources, earlier findings, transcription keys or reserved inputs were used. No novelty claim. A first processing attempt extended a context trace out of the B2 PNG (`IndexError: index 1185 is out of bounds for axis 0 with size 1185`). Shortening that out-of-window extension preserved the study rectangle. I also corrected visible path offsets including the staggered A4 and D4 rows before tabulating the final map.

[Preparation](setup.py) verifies local sources and builds half-scale guides. [Tracks](tracks.txt) use half native coordinates relative to the PNG, multiplied by two before measuring the unresized pixels. [Measurement](measure.py) writes the coverage, projected intervals and guides ending in t. [Scoring](score.py) writes results and pairs, and [runs.py](runs.py) writes the spacing check. Run from this directory in that order with Python, Pillow and NumPy. Optional measurement modes smooth, above and below print the sensitivity checks. [Method checksums](method.sha256)

Join map and pairs by ID, track and s0, the zero-based start along the polyline. s1 is exclusive. Sort on s0 to interleave occupied and clear spans. Pixel counts approximate native path length, with integer resampling and some repeated pixels on curves. Boxes enclose sampled body pixels with exclusive maxima. H and ratio give scale, local_pitch is median spacing between clearance centres within 12 H, contrast is P77 minus P5. weak_px and strong_px measure the void containing the original midpoint with the darkness requirement shifted by −7 and +7 levels. Zero means the midpoint becomes occupied, open means an end has been reached. Stable requires nonzero bounded values each within 0.25 H of base. Blank outcome fields mean unscored. The map is a lead measurement under these assumptions. For visual attribution and site-specific uncertainty use the corresponding reader lines and original.

**Validation handoff.** Keep independent observations sealed before opening [the single prediction](predictions.md). Verify [its digest](predictions.sha256). Score the original rule on all eligible ordinary rows, reporting ties, losses, missing coverage and the simpler same-row comparison. Keep controls from known hands separate. No decision on the reserved evidence is made here.
