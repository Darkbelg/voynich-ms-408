# Does space above an opening row explain repeated G7?

**Keep G7 as a clue to an opening row. A repetition alone gives no reliable place to cut inside it.** G7 often occurs where the writing above ends or leaves a wider interval. It also recurs under writing where a G3 would fit. The difference between opening and ordinary rows survives approximate physical matching. Evidence for an additional restart disappears into a small sample when both rows already contain a G7. The crossed forms G6 and G4 remain unresolved.

## Two passages to inspect

* [f113v row 33](../../../../analysis/reading-book/index.html#200/200033029/0). The [star](../../../../analysis/blocks/tests/stars.tsv#L259) aligns with a row beginning with G7. Five places apart, G3 at 200033024 (x1386–1432 y2103–2170) and G7 at 200033029 (x1530–1610 y2103–2172) both follow G87. The measured span from row 32 to 34 is 144 px for each. Row 32 extends to x1721. Farther right, both G3 and G7 occur beyond that end. A counterexample on [ordinary row 15](../../../../analysis/reading-book/index.html#200/200015028/0) is G7 at 200015028 (x1461–1542 y966–1039), after G75 with a smaller span of 133 px. [Positions](../../../../analysis/reading-book/evidence/clearance/reserve-sites.tsv#L2243-L2251) · [Counterexample](../../../../analysis/reading-book/evidence/clearance/reserve-sites.tsv#L2144) · [Local colour scan](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271)
* [f107v rows 19–20](../../../../analysis/reading-book/index.html#192/192020021/0). G3 at 192019016 (x1276–1320 y1242–1298) and G7 at 192020021 (x1323–1394 y1311–1368) both follow G2 with a 133 px span. G7 already occurs at 192020001 beside the [star](../../../../analysis/blocks/tests/stars.tsv#L131). The indexed writing above ends at x1609. Three further G7s occur to its right. [Positions](../../../../analysis/reading-book/evidence/clearance/reserve-sites.tsv#L1654-L1664) · [Local colour scan](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263)

These are working book assignments selected after scoring. No new visual readings were made. [Yale metadata and SHA-256 checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv#L193-L201)

## Space and row position

Follow the [plan](../../../../analysis/reading-book/evidence/clearance/plan.md). The [earlier study](../../../../analysis/blocks/README.md#L93) matched G7 against positions of all kinds. Here compare only G7 against G3 and separately G6 against G4. Skip the first five and last physical sites and fragment edges. Use the [live book](../../../../analysis/reading-book/readings.js) in [physical order](../../../../analysis/reading-book/evidence/model.py), keeping G13 expanded, counting each location once. Pool variants, require a firm single form at the target, ignore proposed spaces. Use preceding layout breaks and separately the [clear star alignments](../../../../analysis/sentences/endings.tsv). Prior studies used these leaves.

**Within an opening row**, G7 falls beyond the preceding row's right end more often than G3. On reserve, 198 pairs place only G7 beyond, 36 only G3 and 257 tie. Within ten places, the figures are 29, 5 and 135. Order along the row may explain this. Under writing, take a fixed 100 px window from the target's left edge. Measure from the lowest indexed bottom above to the median of nearby bottoms below. No height from the target row enters. Among 92 reserved pairs in 24 rows, G7 has a greater span in 53, ties in 3 and a smaller span in 36. Giving each row equal weight and splitting ties gives G7 59.7% (development 69.6%). Within ten places the scores are 59.9% and 67.7%. Ordinary rows yield 52.1% and 59.8% without a distance limit. Pairs share sites. These scores suggest a contribution from available space. Actual clearance could differ because the span includes the interval below, drawings are unmeasured and boxes can overlap.

**Between rows**, pair sites under writing on the same scan, within 100 px horizontally, 15 px in span and five places along the row. Each site is used once per test. Counts give opening versus ordinary hits among the stated number of pairs.

| Form and comparison | Development | Reserve |
|---|---:|---:|
| G7 among G7 and G3 | 83 vs 15 of 838 | 21 vs 2 of 194 |
| Require identical preceding form too | 59 vs 12 of 641 | 10 vs 0 of 143 |
| Start window at preceding right edge instead | 82 vs 13 of 825 | 21 vs 2 of 192 |
| Substitute star alignment for layout | 26 vs 18 of 523 | 7 vs 4 of 130 |
| G6 among G6 and G4 | 4 vs 3 of 26 | 1 vs 0 of 7 |

The 21 reserved opening G7s come from 16 rows on ten scans. Twenty repeat G7. The two ordinary examples come from separate scans and neither repeats. Layout review could favour distinctive openers. The star comparison covers a smaller section, overlaps the layout sample and gives a weaker difference. For G6 only one measured opening pair within a row was available in each sample.

**Exploratory follow-up after scoring.** Require earlier G7 on both rows. Only 42 of 1,259 measurable ordinary sites in reserve have an earlier G7, versus 191 of 259 opening sites. Rematching gives 8 vs 9 G7s in 46 development pairs and 0 vs 0 in seven reserved pairs. Using stars gives 2 vs 7 in 34 and 4 vs 3 in 11. The controls are scarce and conditioning on earlier G7 may itself remove part of the opening effect. A row-wide preference remains plausible. To propose an internal break, look for a distinctive preceding closing and a recurring continuation beyond G7 that separate such sites from matched repetitions on that same row.

## Reproduce

From `analysis/reading-book` run `python3 -B -m evidence.clearance.test` then repeat with `--reserve`. [Script](../../../../analysis/reading-book/evidence/clearance/test.py) · [Reserve and exclusions](../../../../analysis/reading-book/evidence/design.md)

| Sample | Sites and probes | Coverage | Within rows | Between rows | Matched locations | Exploratory |
|---|---|---|---|---|---|---|
| Development | [sites](../../../../analysis/reading-book/evidence/clearance/development-sites.tsv) | [counts](../../../../analysis/reading-book/evidence/clearance/development-counts.tsv) | [within](../../../../analysis/reading-book/evidence/clearance/development-within.tsv) | [between](../../../../analysis/reading-book/evidence/clearance/development-between.tsv) | [pairs](../../../../analysis/reading-book/evidence/clearance/development-pairs.tsv) | [followup](../../../../analysis/reading-book/evidence/clearance/development-followup.tsv) |
| Reserve | [sites](../../../../analysis/reading-book/evidence/clearance/reserve-sites.tsv) | [counts](../../../../analysis/reading-book/evidence/clearance/reserve-counts.tsv) | [within](../../../../analysis/reading-book/evidence/clearance/reserve-within.tsv) | [between](../../../../analysis/reading-book/evidence/clearance/reserve-between.tsv) | [pairs](../../../../analysis/reading-book/evidence/clearance/reserve-pairs.tsv) | [followup](../../../../analysis/reading-book/evidence/clearance/reserve-followup.tsv) |
