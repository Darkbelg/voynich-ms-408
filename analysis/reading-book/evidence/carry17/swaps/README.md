# Which continuation belongs to which opening?

**Photographic review.** At 195001005 both readers see only 6 px before the next low bar. The proposed opening used in this test may have been too short. [Decision and photographs](../../../../../analysis/reading-book/evidence/carry17/README.md)

**Keep both assignments open when only resemblance favours one.** An opening can share an ending with the wrong continuation. Matching the two neighbouring sites and available space leaves little evidence that resemblance can decide which later group belongs to an entry. The test gives no new sentence ending or meaning.

## Exchanging the same two choices

The [independent plan](../../../../../analysis/reading-book/evidence/carry17/swaps/plan.md) supplements [part 3](../../../../../analysis/reading-book/evidence/carry17/plan.md). The [extraction](../../../../../analysis/reading-book/evidence/carry17/swaps/check.py) reads edition 16 directly. It accepts a straight row numbered 1 or a row immediately after a stop on the previous straight row. Require uninterrupted consecutive straight rows through the later target, one segment per row, no detached, doubtful or internally divided rows. Take one to ten assigned sites up to the first internal space of the opening row. On a later line, take a complete group of two to seven assigned sites bounded by spaces, with two assigned outside neighbours and gaps between −25 and 150 px around and inside the group. Repeat with cuts at 15 px, holding proposed stops fixed. Exclude the partial views listed in the [book model](../../../../../analysis/reading-book/evidence/model.py) and scans 129–130. G13 expands inside one physical site, retaining tip variants and counting joined locations once. A tentative space is eligible. A doubtful sign within the opening, group or immediate flanks is not.

This yields [12,163 targets](../../../../../analysis/reading-book/evidence/carry17/swaps/targets.tsv) under 572 starts with book divisions and 8,451 under 527 starts at 15 px. All assignments are taken from the book. I made no new visual identifications. Pair different openings and different later groups on the same scan. Require equal numbers of hidden sites, their box widths within 15 px, and the same immediate outside site on each side. The two candidate groups therefore fit the same criteria in either order. Add the numbers of shared sites between each opening and its continuation, counting repeated forms up to the lower count in the two groups. Compare with exchanging the two continuations. Ties count half. No parameter is fitted.

| [Comparisons](../../../../../analysis/reading-book/evidence/carry17/swaps/score.tsv) | Pairs | Wins | Ties | Losses | Credit by pair | Equal weight by scan |
|---|---:|---:|---:|---:|---:|---:|
| [Book, both sides](../../../../../analysis/reading-book/evidence/carry17/swaps/book_same.tsv) | 2,310 | 837 | 715 | 758 | 51.7% | 48.9% |
| Reserve subset | 312 | 103 | 114 | 95 | 51.3% | 52.9% |
| No copy of either opening | 2,301 | 834 | 713 | 754 | 51.7% | 48.9% |
| No repeated entry | 185 | 67 | 58 | 60 | 51.9% | 51.0% |
| At least two rows later | 987 | 372 | 288 | 327 | 52.3% | 50.1% |
| [15 px, both sides](../../../../../analysis/reading-book/evidence/carry17/swaps/15_same.tsv) | 1,128 | 397 | 362 | 369 | 51.2% | 50.3% |
| Book, left only | 11,429 | 4,153 | 3,501 | 3,775 | 51.7% | 47.7% |
| Book, right only | 5,662 | 2,110 | 1,782 | 1,770 | 53.0% | 49.2% |

The [76 scans](../../../../../analysis/reading-book/evidence/carry17/swaps/by_scan.tsv) reuse 451 openings and 2,854 targets. Of these scans 32 favour the actual assignment, 34 favour the exchange and ten tie. Using only a shared initial pair gives 50.2% credit by pair. Using only a shared final pair gives 50.7%. A control pairing across leaves within a scan band gives [53.7% with book divisions](../../../../../analysis/reading-book/evidence/carry17/swaps/book_cross.tsv) and [54.7% at 15 px](../../../../../analysis/reading-book/evidence/carry17/swaps/15_cross.tsv). Across leaves an opening can distinguish the writing on its own page without distinguishing the entries on it. Related foldout views stay together. The same-scan comparison is more informative. Reserve labels here use the explicit scan list. The main model also withholds views related to it. That difference affects the cross-scan control only, since scans 121–126 contribute no same-scan comparisons.

An [exploratory check](../../../../../analysis/reading-book/evidence/carry17/swaps/shuffle.tsv) shuffles whole openings between all entries contributing targets on a scan. Every pair and target stays fixed. If a reassigned opening matches the other one the pair ties. Among 5,000 shuffles, 300 meet or exceed the observed total and 3,501 meet or exceed the equal-scan score. The central 95% of simulated totals span 47.7–52.2% by pair. The 28 scans with under ten pairs contribute only 93 pairs, accounting for much of the sensitivity to weighting. Restricting to scans with at least ten gives 51.3% with equal scan weights. These are descriptive controls. Shuffling assumes that entries on a scan are interchangeable and can disturb differences in their positions.

## Passages to check

[Prior exposure](../../../../../analysis/reading-book/evidence/carry17/swaps/exposure.tsv) records overlaps of the opening or target with [prior reading packets](../../../../../analysis/reading-book/evidence/unused16/rows.tsv) and [edition 16 observations](../../../../../analysis/reading-book/evidence/slot16/observations.tsv). It also tests exact hidden spans against both [older](../../../../../analysis/reading-book/evidence/hidden/prediction.tsv) and [additional](../../../../../analysis/reading-book/evidence/hidden/new-prediction.tsv) predictions and [the attachment experiment](../../../../../analysis/reading-book/evidence/slot16/answers.tsv). Only two of 2,310 pairs avoid all four flags for both members. Other work, partial masks, flanks and surrounding rows can still overlap. Neither leaf is untouched. Both pairs depend on a book division at a gap below 15 px.

* [f44r](../../../../../images/087_44r_1006160.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006160). Openings 87001001–006 and 87005001–003. Compare [87004014–017](../../../../../analysis/reading-book/index.html?divisions#87/87004014/0) at (952,669)–(1104,747) with [87006025–028](../../../../../analysis/reading-book/index.html?divisions#87/87006025/0) at (1444,817)–(1604,917). The first assignment wins by six shared sites to five. Check the 12 px after 87006028.
* [f111r](../../../../../images/195_111r_1006266.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006266). Openings 195001001–005 and 195017001–004. Compare [195004003–008](../../../../../analysis/reading-book/index.html?divisions#195/195004003/0) at (475,331)–(631,410) with [195019003–008](../../../../../analysis/reading-book/index.html?divisions#195/195019003/0) at (497,1123)–(639,1186). The book gives the same first four sites, different final two. Exchanging them wins by six shared sites to five. Check 13 px before the former against 33 px before the latter.

Two longer cases selected after scoring survive both spacing rules with the same outside forms. [f113r](../../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270) gives six shared sites against three at 199009014–020 and 199011009–015, under openings 199008001–006 and 199010001–006. [f108r](../../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) gives six against **eleven** at 193012021–027 and 193020008–014, under openings 193011001–007 and 193017001–008. Both later groups there start with the same four sites. Swapping them makes both endings fit the opening more closely. The [target list](../../../../../analysis/reading-book/evidence/carry17/swaps/targets.tsv) gives bounding boxes, ink IDs, original paths and Yale links. [Photograph register](../../../../../analysis/reading-book/evidence/carry17/swaps/sources.tsv)

## Reproduction

Run [exchange.py](../../../../../analysis/reading-book/evidence/carry17/swaps/exchange.py), [exposure.py](../../../../../analysis/reading-book/evidence/carry17/swaps/exposure.py) and [randomize.py](../../../../../analysis/reading-book/evidence/carry17/swaps/randomize.py) in sequence. The [cross-check](../../../../../analysis/reading-book/evidence/carry17/swaps/verify.py) independently matches all 20,614 eligible targets to the main tables including flanks, widths, internal intervals, open flags, site IDs, group assignments and opening assignments.

```sh
cd ./analysis/reading-book/evidence/carry17/swaps
python3 -B exchange.py
python3 -B exposure.py
python3 -B randomize.py
python3 -B verify.py
```

## Independent recovery check

The [integer calculation](../../../../../analysis/reading-book/evidence/carry17/swaps/predict_check.py) and a [direct probability mixture](../../../../../analysis/reading-book/evidence/carry17/swaps/direct.py) agree on the winning candidates, credit and covered log scores for all [3,484 reserve questions](../../../../../analysis/reading-book/evidence/carry17/swaps/reserve.tsv). Training uses bands 1–6 in the common [book groups](../../../../../analysis/reading-book/evidence/carry17/book-groups.tsv) and [15 px groups](../../../../../analysis/reading-book/evidence/carry17/px-groups.tsv), including rows without eligible openings for the frequencies and flanks. The five opening features use only positive opening rows. No reserve leaf or related view enters training. Conditioning and smoothing follow the [common plan](../../../../../analysis/reading-book/evidence/carry17/plan.md). We restrict all three distributions to the same groups of matching length with training width within 15 px, then normalize again. Credit divides equally among tied winners. Absent answers get zero credit and no log score.

| [Reserve](../../../../../analysis/reading-book/evidence/carry17/swaps/reserve-score.tsv) | All | Available | Frequency | Flanks | Flanks and opening |
|---|---:|---:|---:|---:|---:|
| Book, credit | 2,023 | 1,695 | 253.5 | 330 | 311 |
| Book, mean log₂ | 2,023 | 1,695 | −5.412 | −5.633 | −5.727 |
| 15 px, credit | 1,461 | 1,169 | 179 | 204 | 211 |
| 15 px, mean log₂ | 1,461 | 1,169 | −5.282 | −5.543 | −5.633 |

Higher log scores mean better probabilities. Adding the opening loses 19 credits with book cuts and gains seven at 15 px. Both log averages worsen. The flanks alone improve first guesses but give worse log scores than frequency. Both tests concern candidate ranking under different cuts, so the raw counts across the two cuts do not rank the cuts themselves.

```sh
cd ./analysis/reading-book/evidence/carry17/swaps
python3 -B predict_check.py
python3 -B direct.py
```
