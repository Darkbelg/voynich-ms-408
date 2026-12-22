# Does an immediate repeat carry across a sentence break?

**Keep the proposed stops.** An exact or nearly repeated group is more common across an ordinary turn than across a proposed entry boundary. Other openings on the same scan explain most of that difference. These repetitions can help find parallel spellings. They do not yet tell us which line continues a sentence.

## Two turns worth checking

* At the [tentative stop on f103v](../../../../analysis/reading-book/index.html#184/184036022/0), compare 184036017–022 (x1452–1654 y2375–2455) with 184037001–005 (x726–914 y2386–2485). The first four assignments and final pocket agree. Check whether a double loop at 184036021 occurs only in the first copy. The book scores the new opening −6.08 bits against ordinary turns. Yet row 36 ends at x1654, well short of x2442 and x2432 on its neighbours. A [pale star at x622 y2420](../../../../analysis/blocks/tests/stars.tsv#L32) aligns with row 37. The same ending could recur as a new entry begins. [Local image](../../../../images/184_103v_1006255.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006255)
* At the [ordinary turn on f82r](../../../../analysis/reading-book/index.html#149/149003034/4), 149003031–034 (x1699–1909 y588–665) and 149004001–004 (x295–489 y562–663) agree even in the G3a tag. Compare the tall shafts and count the slants in each final G13. This is the longer of only two exact repeats at eligible turns. The other spans [three sites on f84r](../../../../analysis/reading-book/evidence/chainbreak/matches.tsv#L548). [f82r local](../../../../images/149_82r_1006222.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006222) · [f84r local](../../../../images/153_84r_1006226.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006226)

These are selected leads from the working index without new photograph readings. The other side of f103 already supplied a [near repeat across a star and inside lines](../../../../analysis/reading-book/evidence/restarts/README.md). The [earlier neighbour test](../../../../analysis/reading-book/evidence/linkage/README.md) learned compatibility from other scans. Here the sole test is whether one group immediately repeats, allowing one site inserted, omitted or replaced.

## How many repeats should we expect?

Take the last and first complete trial groups on either side of the division. Require at least three firm physical sites per group, no open interval inside either group and an outer dot within each fragment. Retain variant tags and expand G13 within one physical site. Count both strengths of trial marks. Only dot-marked turns enter the main comparison. Unmarked turns might divide a group.

| Division | All eligible, exact | All eligible, within one edit | Within one edit on 56 common scans | Expected on those scans | Excess in percentage points |
|---|---:|---:|---:|---:|---:|
| Interior dot | 211/13,028 | 871/13,028 | 560/9,457 | 481.70 | +0.83 |
| Dot at turn | 2/842 | 31/842 | 13/463 | 9.27 | +0.81 |
| Proposed stop | 0/338 | 5/338 | 5/294 | 2.42 | +0.88 |

Keep each left group. Pair it with every eligible right group from another division of the same kind on that scan, excluding any shared row. Sum each left group's mean hit rate. The common sample requires controls for all three kinds and counts only divisions with controls. This accounts for recurring forms at openings and closings. It cannot remove a local change of subject or verify the cuts.

The turn advantage over stops after subtraction is **−0.07 percentage points**. Resampling the 33 contributing leaf clusters 10,000 times gives a descriptive 95% range from −2.58 to +2.39. Restricting controls to both row lengths within ten sites gives +0.81 points on 42 scans (−1.90 to +3.67). Using the four nearest sites on each side regardless of outer cuts, with the same length restriction, gives −0.11 points on 56 scans. Windows and controls overlap. These exploratory tests reuse previously studied scans. Even a future excess would need confirmation at independently verified breaks.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/chainbreak/check.py` then `python3 -B analysis/reading-book/evidence/chainbreak/contrast.py` from the repository root. The [edition 11 book](../../../../analysis/reading-book/readings.js) SHA-256 was `f41f2743d04dc2c2b477f62ec8b07b792cd79985b8d6c7b23ff98ef50e8e05cc`. Use [book rows](../../../../analysis/reading-book/evidence/model.py), its transition filter and the current evidence marks. Exclude detached rows, non-line rows, rows with inside breaks, unknown or tentative sites, the partial views in model.PARTS and scans 129–130 as in the earlier neighbour test.

[Script](../../../../analysis/reading-book/evidence/chainbreak/check.py) · [By scan](../../../../analysis/reading-book/evidence/chainbreak/scans.tsv) · [Totals and sensitivity tests](../../../../analysis/reading-book/evidence/chainbreak/summary.tsv) · [Resampling script](../../../../analysis/reading-book/evidence/chainbreak/contrast.py) · [Differences](../../../../analysis/reading-book/evidence/chainbreak/contrast.tsv) · [Group matches and four-site turn matches](../../../../analysis/reading-book/evidence/chainbreak/matches.tsv) · [Source records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

The matches table reports all qualifying base matches with separate scores for retaining tags. Zero means exact, one substitution, two insertion or deletion and three more than one edit. Box coordinates give left, top, right, bottom in the original photograph. The fixed four-site test includes turns without a mark as a separate category.
