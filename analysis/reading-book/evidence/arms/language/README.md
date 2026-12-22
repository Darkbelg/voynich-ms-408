# Do these corrections change how we search for G7?

**Search all three beginnings and keep them distinct.** The 24 reversals recover four more cross-folio matches for G87 before G7. All four gains come from corrected reserve sites. One other case loses its third following location at a fragment edge (168001027). We still have little basis for reading either G87 or G1 as a productive prefix. Recurrent compound forms with similar endings would also fit.

## A complete run to check

After G63, the same indexed run from G7a through G75 occurs with three different beginnings. These examples came from the [book matches](../../../../../analysis/reading-book/evidence/arms/language/matches.tsv) after scoring. No new photograph reading is claimed. Coordinates include the preceding location.

* **G7a alone at the start** on f103v row 12, 184012035–040, x1840–2048 y805–929. [Local](../../../../../images/184_103v_1006255.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006255)
* **G87 before G7a** on f113r row 37, 199037036–042, x1623–1870 y2311–2425. The correction places 199037038 before 199037037. [Local](../../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270)
* **G1 before the ring and tall sign** on scan 155, f85r part, row 26, 155027013–020, x743–1009 y2076–2172. [Local](../../../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006228)

The first three locations after G7a recur on f107r row 38, 191038026–032, x1310–1639 y2378–2478. Here the preceding location ends in G9. With this predecessor all eight development matches in the G87 comparison include the ring. Free substitution would be a poor default. [Local](../../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262)

## Cross-folio test

Each fraction counts reserve sites with a development match **with the opposite choice** of the candidate. For G87 we exclude G1. For G1 we require G87. The last column gives the central 95% of 999 shuffles of the choice within each scan, left context and tall variant on both sides of the comparison. The windows can overlap. Treat the shuffle as descriptive.

| Match after G7 | Candidate | Before | Revised | Revised shuffle count |
|---|---|---:|---:|---:|
| Next three locations | G87 | 44/107 | 48/106 | 48–56 |
| Next three locations | G1 | 31/68 | 32/74 | 30–38 |
| Complete indexed run | G87 | 22/80 | 25/80 | 27–33 |
| Complete indexed run | G1 | 34/62 | 37/68 | 35–41 |

No comparison shows excess sharing. The complete G87 runs share less than the shuffle suggests. The same three-location tests on G3 are unchanged by these edits. [All scores and controls](../../../../../analysis/reading-book/evidence/arms/language/scores.tsv)

**Spacing is separate.** In the revised three-location test, 46/48 examples with just G87 and 24/26 with both signs have a box gap of at least 20 px before the first. None have one inside the opening through G7. Only 9/58 with neither sign show that gap before G7. The projecting arm itself can hide space. Boxes cannot settle where the bodies separate or whether the signs form a compound. [Gap counts](../../../../../analysis/reading-book/evidence/arms/language/spacing.tsv)

From analysis/reading-book run `python3 -m evidence.arms.language.test`. The [script](../../../../../analysis/reading-book/evidence/arms/language/test.py) swaps intact sites from the [frozen book](../../../../../analysis/reading-book/evidence/arms/before.js.gz) per [orders](../../../../../analysis/reading-book/evidence/arms/orders.tsv). Use the [reserve](../../../../../analysis/reading-book/evidence/design.md), excluding overlap scans and 129–130 throughout. These folios are held out of development counts but familiar from other work.

Use assigned sites in one straight fragment, excluding rows flagged for an internal cut. G13 is expanded within a single location. Joined locations count once. The three-location test ignores spaces and holds the preceding final group (G75, G54, G63 or G9), tall variant and following groups with their location boundaries fixed. Matching the entire left location and all variants leaves the G7 opposite counts unchanged. The supplementary run test keeps those stricter matches and requires clear or possible indexed gaps at both ends, with at least one following location inside the run. [Source records](../../../../../analysis/dictionary/10-review/corpus/sources.csv)
