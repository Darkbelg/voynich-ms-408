# Can we locate a name in a starred entry?

This study used the [archived reading book](../../../../analysis/reading-book/evidence/arms/before.js.gz). See the [subsequent photograph checks](../../../../analysis/reading-book/evidence/isolation/README.md) for revisions.

**No reliable place for a name emerged.** A model using the second and third ink locations on either side could weakly distinguish strings also seen as detached inscriptions. The advantage disappeared when we required a plausible free-standing group. This gives us comparisons to inspect, without a new sentence division or translation.

## A match the model missed

The [earlier G7 study](../../../../analysis/readings-g7/README.md#L9) drew attention to a five-location inscription between roots on [f88v–89r](../../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)), ink 162310001–005, x6623–6796 y2122–2193. The current book gives two more matches on [f113r](../../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)). Both sit inside opening rows.

* [Row 13](../../../../analysis/reading-book/index.html#199/199013007/0), ink 199013007–011, x440–592 y878–938. Outside intervals measure 25 and 32 pixels, with at most 1 inside. The model preferred [its control](../../../../analysis/reading-book/evidence/names/reserve.tsv#L309).
* [Row 37](../../../../analysis/reading-book/index.html#199/199037026/0), ink 199037026–030, x1319–1471 y2342–2415. The preceding box overlaps by 46 pixels horizontally. The interval after is 31 pixels, with at most 1 inside. Here [the match won](../../../../analysis/reading-book/evidence/names/reserve.tsv#L329).

For a positive comparison, [f78r](../../../../images/141_78r_1006214.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006214)), 141042001–006 x2004–2207 y2637–2718, reappears at [f107r](../../../../images/191_107r_1006262.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006262)), 191030022–027 x1300–1501 y1893–1996. Intervals are 40 and 47 outside, at most 5 inside. It [beat a control with the same immediate neighbours](../../../../analysis/reading-book/evidence/names/reserve.tsv#L524). These examples were selected after scoring. All readings and intervals come from the index. Overhanging strokes can mislead. No fresh visual assessment here. [Source records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv).

## What transferred

The [prediction](../../../../analysis/reading-book/evidence/names/plan.md) cleared 50% on each reserved leaf, **55.8% on f107 and 61.0% on f113**. These are ranks against matched controls, with a tie worth half. Average within each inscription first, then weight distinct inscriptions equally. The same inscription can appear on both leaves. Of 290 literal matches in 45 completed star intervals, 134 had primary controls. The following comparisons refit the model separately on development data under each matching rule.

| Controls | Development | Reserve | Reserve matches / types |
|---|---:|---:|---:|
| Length, endpoints, row role and column band | 51.7% | 62.2% | 232 / 53 |
| Also match both outside gap classes (primary) | 64.5% | 55.6% | 134 / 47 |
| Primary plus frequency band | 51.0% | 69.8% | 40 / 20 |
| Primary plus same scan | 51.0% | 61.2% | 83 / 34 |
| Primary plus same immediate neighbours | 39.5% | 54.5% | 26 / 14 |
| Primary restricted at scoring to [root or vessel candidates](../../../../analysis/readings-g7/results/inscriptions.tsv) | 76.7% | 41.7% | 14 / 7 |

**Further check after scoring.** Freeze the primary model and keep only pairs where both strings have at least 12 pixels on each side and under 12 at every internal interval. This gives 54.4% on development and **44.0% on reserve**, with 42 matches to 21 types. Eight types beat half, two tied and eleven fell below. A local spelling convention could help predict embedded strings. A reliable position for names ought to survive on clearly separated candidates associated with identifiable objects across more leaves. The small illustrated subset, reused controls and overlapping windows preclude a strong inference either way.

## Reproduce

From `analysis/reading-book` run `python3 -m evidence.names.test`, then repeat with `--reserve`, then run `python3 -m evidence.names.check`. [Study script](../../../../analysis/reading-book/evidence/names/test.py) · [Checks](../../../../analysis/reading-book/evidence/names/check.py) · [Development sites](../../../../analysis/reading-book/evidence/names/development.tsv) · [Reserved sites](../../../../analysis/reading-book/evidence/names/reserve.tsv) · [Subtotals](../../../../analysis/reading-book/evidence/names/checks.tsv).

* Use the [book model](../../../../analysis/reading-book/evidence/model.py) with the [shared exclusions](../../../../analysis/reading-book/evidence/design.md). Take every complete, certain detached row of 4–8 physical locations on eligible scans 121–182, yielding 355 sources and 300 distinct sequences. Keep expanded G13 together at its ink location, count aliases once and pool variant tags. A source may span several units. Use [star positions](../../../../analysis/blocks/tests/stars.tsv) with both bounding stars assigned and more than 15 pixels ahead of the alternative row. Ignore all assigned stops and spaces.
* Search inside straight fragments with three known locations each side and no tentative or unassigned locations in the window. Controls are other strings on the same leaf, sharing no candidate ink, with equal physical and expanded lengths, first and last location codes, row role (opening, interior, closing or sole) and proximity to each row edge (under ten locations or more). Split each outside interval at 12 pixels. Frequency bins use 0, 1–3, 4–15, etc. in eligible straight writing before scan 183.
* Train on development scans, omitting the leaf being scored and all strings sharing the candidate's lengths and endpoints. Each inscription type contributes unit mass against its averaged controls. Sum smoothed log frequency ratios for the four individual flank positions two and three sites away, the pair on each side and the two second neighbours together. Neither the candidate nor its immediate neighbours enter this score. The four reserved scans were previously studied and held out of this fit only.
