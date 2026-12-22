# Does a loop pick out a star after a full line?

**Later check.** [Matching the leading sign changes some alignments. See the additional sensitivity analysis.](../../../../analysis/reading-book/evidence/succession/README.md)

**No dependable advantage over length.** The [book build](../../../../analysis/reading-book/build.py#L45) reserves its star label for clear stars following short lines outside the pilot. Of 76 eligible clear stars after fuller lines, 38 had been classed as ordinary wraps and 38 as other turns. Admitting those stars and excluding all marked or uncertain controls changes the [earlier result](../../../../analysis/reading-book/evidence/progression/local-scores.tsv) for both lengths within five sites from 36.9% across seven stars to 51.3% across 48. The earlier apparent disadvantage disappears. There is still no basis for adding a sentence boundary.

| Preceding lines | Match | Stars / scans | Loop wins / ties / losses | Loop | Longer current | Shorter preceding | Opens G7 | Prior ends G9 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| All | Both ±5 | 48 / 19 | 95 / 20 / 68 | 51.3% | 54.7% | 59.4% | 58.2% | 50.7% |
| Both full | Both ±5 | 33 / 15 | 80 / 18 / 58 | 54.7% | 54.6% | 51.0% | 52.1% | 57.1% |
| Both full | Current ±5 | 38 / 16 | 135 / 31 / 105 | 55.2% | 53.7% | 58.0% | 54.0% | 57.4% |
| Both full | Current exact | 19 / 10 | 13 / 4 / 12 | 60.1% | 50.0% | 37.7% | 46.1% | 58.3% |
| Both full | Current exact, prior ±5 | 11 / 5 | 6 / 2 / 7 | 52.3% | 50.0% | 25.0% | 45.5% | 38.6% |

The [plan](../../../../analysis/reading-book/evidence/progression/local-plan.md) splits ties, averages controls within each star, then weights stars equally. Comparisons reuse lines. On full lines matched within five at both positions, the loop scored 59.8% on the earlier fit scans and 50.5% on the check scans. Both sets have been studied before. Requiring two known openings without G7 leaves 51.5% against 55.9% for length. G9 was [selected previously](../../../../analysis/sentences/chosen.tsv) and ties on 133 of 156 comparisons. Its slight lead needs testing elsewhere.

On [f111r](../../../../images/195_111r_1006266.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006266)), row 10 begins at 195010001 beside a star at (239.5, 693). Both it and unmarked row 28 (195028001) have 56 sites following 60. The loop score favours row 28, 1/3 against −3/64. It does favour starred row 23 over row 18. These are checks of existing records without fresh inspection.

## Reproduction

Run `python3 -B ./analysis/reading-book/evidence/direct15/test.py`. The [script](../../../../analysis/reading-book/evidence/direct15/test.py) verifies the 935 saved [line scores and exclusions within eligible turns](../../../../analysis/reading-book/evidence/progression/local-lines.tsv) for scans 183–201 and 204–205 against edition 14. It checks 43,675 sites and 91 aliases in [current positions](../../../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv), expanding G13 within one counted site. All 967 [turns](../../../../analysis/sentences/endings.tsv) agree at both endpoints. Four [distance changes](../../../../analysis/reading-book/evidence/direct15/distances.tsv) affect neither row nor ambiguity for the [margin observations](../../../../analysis/blocks/tests/stars.tsv).

Of 925 overlapping turns, 829 survive the [alignment rule](../../../../analysis/sentences/test.py) excluding both candidate rows when the advantage is ≤15 px or alignment fails. Full means under 15% unused width. Scores exist for 106/213 stars and 303/616 controls, including 38/76 and 281/565 after full lines. Use all same-scan controls with scores, no shared line within a pair. Unknown signs cast no positive vote. The extra checks restrict to known openings or endings, or require the same G7 status. The short subset constrains stars alone.

[Turn audit](../../../../analysis/reading-book/evidence/direct15/turns.tsv) · [Paired differences](../../../../analysis/reading-book/evidence/direct15/pairs.tsv) · [All results](../../../../analysis/reading-book/evidence/direct15/scores.tsv) · [Source register](../../../../analysis/sentences/sources.tsv)
