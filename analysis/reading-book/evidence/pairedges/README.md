# Does G64 followed by G75 stand alone?

**Search for the longer group first.** A space after G75 is a useful lead even when the preceding sign changes. The counts leave an ordinary spelling pattern and a grammatical ending hard to distinguish. They identify no word or meaning.

On [f80v row 16](../../../../images/146_80v_1006219.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006219)), inspect [three cases](../../../../analysis/reading-book/evidence/pairedges/cases.tsv#L1386) across x1386–1890 y1307–1393. The boxes give 26 px before ink 146016013–014 and 36 after, then 21 before 146016020–021 and 29 after. The next group ends with the same pair at 146016025–026, with 5 px overlap on the left and 37 px free on the right. These are leads from the book. [Earlier measurements](../../../../analysis/reading-book/evidence/legroom/README.md) show how easily a box can hide an interval between low strokes.

## Positions

| Setting | Whole | First in longer | Last in longer | Internal |
|---|---:|---:|---:|---:|
| Detached rows, development | 0 | 3 | 81 | 4 |
| Detached rows, reserve | 0 | 0 | 12 | 0 |
| Straight text, reserve | 6 | 7 | 384 | 46 |
| Straight text, restricted subset | 3 | 2 | 99 | 11 |
| Other pairs ending with G75, restricted subset | 10 | 2 | 170 | 19 |

[Positions and threshold checks](../../../../analysis/reading-book/evidence/pairedges/positions.tsv) count occurrences. Only [five of 560 firm detached rows](../../../../analysis/reading-book/evidence/pairedges/lengths.tsv) have two locations, so whole labels tell us little. A striking exception to final position occurs twice on [f84r](../../../../images/153_84r_1006226.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)). In [rows 104 and 106](../../../../analysis/reading-book/evidence/pairedges/cases.tsv#L1807), ink 153104004–005 and 153106004–005 fall inside matching six-location beginnings. G54 follows after 3 and 8 px by box distance.

Straight groups need two outside gaps of 20–150 px within a fragment and inside gaps of −25 through 19 px. Lowering the threshold to 12 leaves 123/134 restricted pairs last in longer groups, raising it to 24 leaves 87/98. Separately, the [204 restricted pairs with firm neighbours](../../../../analysis/reading-book/evidence/pairedges/windows.tsv) give 133 close, close, wide and three wide, close, wide. [Patterns](../../../../analysis/reading-book/evidence/pairedges/patterns.tsv) use C for −25 through 6 px, W for 20–150 and ? for everything else, in order before, inside and after.

In an [exploratory control](../../../../analysis/reading-book/evidence/pairedges/controls.tsv), require a close interior and match both outer forms and scan. A wide interval follows G75 in 81.3% with G64 and 82.0% with another predecessor on reserve, 77.6% and 80.4% on the restricted subset. This gives little reason to use the pair over G75 alone to predict a gap.

## Removing the pair

Of [39 distinct beginnings](../../../../analysis/reading-book/evidence/pairedges/transfer.tsv) of at least two locations found in development labels with this pair and no competing two-location ending in G75, 22 begin a reserve group. Eight recur with the pair as ending, six recur alone and just one does both. Eleven further beginnings shared between endings were counted separately. The planned comparison with other label beginnings of the same length and last two locations had **no matched class**. We cannot tell whether the longer beginning predicts the pair beyond local spelling.

That one beginning occurs in [scan 162 row 310](../../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)), ink 162310001–005 x6623–6796 y2122–2193. Compare [both lengths](../../../../analysis/reading-book/evidence/pairedges/hits.tsv#L1471) on [f20r](../../../../images/039_20r_1006112.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006112)), row 8 ink 39008006–008 x804–925 y1165–1192 and row 12 ink 39012006–010 x714–922 y1478–1549. The 12 px before the pair in row 12 makes the grouping sensitive to threshold. This scan belongs to the wider reserve. The restricted examples include [the shorter group](../../../../analysis/reading-book/evidence/pairedges/hits.tsv#L1491) and [the longer one](../../../../analysis/reading-book/evidence/pairedges/hits.tsv#L1512) on different leaves. Predicting which length fits new contexts across several beginnings would strengthen a grammatical reading.

## Reproduce

From the reading book directory run `python3 -B -m evidence.pairedges.count`. [Plan](../../../../analysis/reading-book/evidence/pairedges/plan.md) · [Script](../../../../analysis/reading-book/evidence/pairedges/count.py) · [Book](../../../../analysis/reading-book/readings.js) · [Source checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

G13 expanded, parts kept at one location, joined locations counted once, variants pooled, tentative and open sites excluded from counted spans. Ignore editorial spaces. Detached rows can contain several words. Counts for different beginnings can reuse a group. The restricted subset removes all label scans and all [earlier alternating series](../../../../analysis/reading-book/evidence/distances/series-results.tsv) from the eligible reserve, leaving 37, 38, 40, 75, 76, 101–104, 120, 146, 167 and 199. These are previously studied pages. No new visual readings.
