# Does either whole group determine G1?

**Try the division before G1 and search both ways.** Even on one page the same two indexed runs can recur with G1 present or absent between them. The left group helps predict G1 modestly. The space usually falls on the left of G1. A spelling choice, an optional prefix and a separate word written close to its neighbour all still fit. We have no translation.

## Two comparisons to check

These are leads from the indexed reading book, selected after scoring. No new photograph reading is claimed.

* **f80r** after G75. Compare [line 42](../../../../analysis/reading-book/index.html#145/145032025/0), ink 145032021–028, x1524–1961 y2366–2456, with [line 43](../../../../analysis/reading-book/index.html#145/145033017/0), ink 145033013–019, x1061–1468 y2427–2525. Only line 42 has the intervening G1, ink 145032025. The box gaps after G75 are 30 and 49 px respectively. [Local scan](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218)
* **f107v** after G63. Both left runs themselves begin with G1. Compare [line 13](../../../../analysis/reading-book/index.html#192/192013022/0), ink 192013016–025, x1187–1496 y865–951, with [line 14](../../../../analysis/reading-book/index.html#192/192014014/0), ink 192014008–018, x1093–1435 y921–1016. Only line 14 has another G1, ink 192014014. The gaps after G63 are 17 and 15 px, so the division itself is less secure. [Local scan](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263)

## What transfers

The [plan](../../../../analysis/reading-book/evidence/attachment/plan.md) predates scoring and follows the [earlier G1 study](../../../../analysis/reading-book/evidence/morph/README.md). We compared a complete earlier indexed run ending in G75, G54, G63 or G9 and the entire next run beginning, after removing any initial G1, with G87 and at least one more sign. All figures below are for the reserved scans unless specified. The scans were familiar from previous work.

* **Spacing.** Without selecting on indexed spaces, 539 of 671 eligible G1 sites had at least 20 px before G1 alone, 132 had neither interval that wide, none had a wide interval after G1. Box edges can miss low-body separation. [Counts](../../../../analysis/reading-book/evidence/attachment/spacing.tsv) · [Locations](../../../../analysis/reading-book/evidence/attachment/intervals.tsv)
* **Repetition.** Among 1,206 complete pairs, 517 have G1. Of 112 repeated right remainders, 75 occur both ways. Of 157 repeated left runs, 97 do. Fix both and the scan. Of 30 recurring combinations, 10 occur both ways at 21 sites on six scans. In development the count is 65 of 173. Hold only scan and right remainder fixed. In 563 comparisons G1 occurs only after G75, in 80 only after another predecessor and in 510 both choices agree. Sites recur across comparisons. [Counts](../../../../analysis/reading-book/evidence/attachment/summary.tsv) · [All reversals](../../../../analysis/reading-book/evidence/attachment/reversals.tsv)

Predict G1 from the last left sign and first two right signs. Add each group separately, retaining those controls. Lower bits per choice is better. The last column asks which of two sites on one scan has G1, matching all three controls and both lengths in physical locations. Each of 13 scans receives equal weight across 215 comparisons. Ties count half.

| Information added | Development bits, 5,870 sites | Reserve bits | Reserve matched |
|---|---:|---:|---:|
| None | .848 | .791 | 50.0% |
| Left group | .836 | .772 | 48.8% |
| Omit first left location if possible | .844 | .782 | 49.3% |
| Include preceding location | .842 | .777 | 55.6% |
| Right remainder | .838 | .788 | 42.4% |
| Omit last right location if possible | .839 | .784 | 44.5% |
| Include following location | .844 | .786 | 61.3% |

The full left run improved prediction cost in all six development bands. Its matched score fell from 58.9% in development to 48.8% on reserve. Fixing the entire opposite group gives the left model 49.0% over 73 comparisons and the right model 50.6% over just 19. Among 431 sites where each whole group separately occurred both ways in training under the controls, the left model scores 54.5% over 84 matched comparisons, versus 56.4% shortened and 64.5% extended. Neither complete group has a reliable advantage over moving its outer edge. Local repetition, page composition and the chosen indexing could influence these scores. [Scores and subsets](../../../../analysis/reading-book/evidence/attachment/scores.tsv) · [Exchanges](../../../../analysis/reading-book/evidence/attachment/exchanges.tsv) · [Site predictions](../../../../analysis/reading-book/evidence/attachment/sites.tsv)

From analysis/reading-book run `python3 -m evidence.attachment.test`. The [script](../../../../analysis/reading-book/evidence/attachment/test.py) reads [readings.js](../../../../analysis/reading-book/readings.js), SHA-256 `87a079f54c10efcd0dd80f9c777924f6a84040bf00dbb552d5ceee053b8bdea4`. G13 is expanded. Matches preserve variants and physical grouping of parts. Site references retain aliases and part numbers. No split within an ink ID. Fold 0 is the reserve. All fits exclude reserve, overlap scans and 129–130. Development fits also exclude their test band. [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv)
