# Does an interior ending locate a line in an entry?

**Keep G64 followed by G75 as a lead for comparing openings and finals. Its presence does little to sort individual lines.** Repetition may matter in the later starred material. There is no reliable way here to place a middle line, move a boundary or assign a meaning.

## What transferred

Of 113 reserved multi-line entries, 73 openings, 166 of 332 middle lines and 39 finals contain this ending inside a straight fragment. Five finals have no eligible group. Opening lines have 801 opportunities against 440 on finals. To remove that advantage, pair lines from the same scan with exactly equal numbers of eligible groups. Predict which line occupies which position by the ending's presence, sharing credit for ties. Each pair counts once, though a line can recur in many pairs. Directions were fixed on development scans. Chance is 50%.

| Reserved positions | Same scan | Also equal opportunities | Different presence / pairs | Use counts at equal opportunities |
|---|---:|---:|---:|---:|
| Opening vs middle | 51.8% | 52.8% | 139/413 | 63.0% |
| Opening vs final | 68.1% | 55.5% | 24/73 | 71.9% |
| Middle vs final | 64.7% | 53.3% | 51/135 | 58.5% |

All three equal-opportunity presence estimates have intervals spanning chance. The secondary count comparison is strongest for openings against finals, with 42 wins, 10 losses and 21 ties, against just 53.2% on development. Five scans favour more on openings, two favour more on finals and six tie. A [check after scoring](../../../../analysis/reading-book/evidence/pocketorder/pairs.tsv) shows that scans 191, 192, 199 and 200 contribute 58/73 pairs and score 78.4%. The other 15 pairs score 46.7%. Many pairs cross entries. This result needs a test on other leaves.

**The choice among endings is more informative.** Compare frequencies per eligible group across positions within scan, holding fixed the sign immediately before the pair in its group (or absent) and the first sign following the space. On openings versus finals the excess was 5.7 percentage points in development and 6.6 on reserve (approximate 95% interval +1.6 to +11.5). Six scans favour openings, three favour finals, six tie. Matching the count of preceding G296 locations and the sign before those as well gives +5.9 points. Requiring a 20–150 px following gap gives +7.2, omitting scan-edge lines +6.4 and comparing only groups ending in G75 gives +17.2, each separately with the immediate flanks fixed. Matching the entire following bounded group and immediate predecessor leaves only 13 opening and 14 final sites on five scans (+13.0 points, interval −2.0 to +28.0). Evidence for an effect independent of that whole neighbour remains weak. Opening versus middle (+5.1) and middle versus final (+3.2) are inconclusive even with just the immediate flanks.

The most frequent rival ending, G296 then G75, goes the other way on openings versus finals (−6.0 points in development, −8.7 on reserve with flanks fixed). G87 then G54 and G57 then G63 give +2.8 and +1.6 on reserve, both uncertain. The contrast could reflect which groups the writer uses at different positions, or a choice of spelling. A matched comparison does not imply that one sign substitutes for another.

## Two passages to check

These are leads from the book, with no new visual reading. Coordinates bound the complete group in original pixels. [All 482 reserve hits](../../../../analysis/reading-book/evidence/pocketorder/examples.tsv) · [Yale image records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

* [f113v, rows 13 and 17](../../../../analysis/reading-book/index.html#200/200013025/0). Opening ink 200013025–026 (x1145–1365 y875–979) has the target pair. Final ink 200017015–016 (x835–994 y1157–1218) has G296 then G75. Both follow G296 and precede G87 across 35 and 34 px respectively. That same final also has the target at 200017010–011 (x677–812 y1150–1235). [Local TIFF](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271)
* [f113r, rows 8 and 9](../../../../analysis/reading-book/index.html#199/199009038/0). Ten eligible groups in each line of one entry. The opening lacks the target in ink 199008007–052. The final has it at 199009038–039 (x1553–1681 y660–720), with 24 px to the next group. [Local TIFF](../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270)

## Reproduce

From `analysis/reading-book` run `python3 -B -m evidence.pocketorder.test`, then `python3 -B -m evidence.pocketorder.test --reserve`. [Plan and refinements](../../../../analysis/reading-book/evidence/pocketorder/plan.md) · [Script](../../../../analysis/reading-book/evidence/pocketorder/test.py) · [Book input](../../../../analysis/reading-book/readings.js), SHA-256 `e95197dc9f02eeedcff107055139fce1c0f7476201f7430222c9109334be912e`. [Development](../../../../analysis/reading-book/evidence/pocketorder/development.tsv) and [rates](../../../../analysis/reading-book/evidence/pocketorder/development-rates.tsv) · [Reserve](../../../../analysis/reading-book/evidence/pocketorder/reserve.tsv) and [rates](../../../../analysis/reading-book/evidence/pocketorder/reserve-rates.tsv).

Use book entry proposals, allow scan start and require an explicit end. Exclude ambiguous entries. Take firm groups bounded by two book spaces, with two physical locations on either side in the same fragment and a firm first following site. Pool variants, expand G13, count joined locations once. Take the final part of the penultimate location and a singleton final location. Multi-part finals count as other outcomes. Position and space assignments are editorial and these reserve pages were studied previously.

Line scores are percentages, group scores are first minus second in percentage points, weighting matching strata by the product of the two sample sizes divided by their sum. Positive and negative scan counts use the raw contrast before any direction choice. Intervals use ±1.96 delete-one-scan jackknife standard errors, approximate with sparse or dependent scans. They are unadjusted for the several comparisons.
