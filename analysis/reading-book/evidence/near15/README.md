# What follows a second cup?

**Later check.** [Two readers now question the identical continuation on f79v. See the photographs and recalculated scores.](../../../../analysis/reading-book/evidence/succession/README.md)

**When two copies differ just before the pocket, try the next group with a returning bowl after the extra cup first.** This is a weak search clue. A match on both sides still leaves the choice open. Fewer ink locations need not mean less writing.

On f84v [row 29](../../../../analysis/reading-book/index.html#154/154029013/0) and [row 12](../../../../analysis/reading-book/index.html#154/154012026/0) the four sites before the triangle agree. Both sixes lead into a double loop after 34 and 31 px. After the extra cup on row 29 that loop leads straight into an arch, two slants and bowl. After the double loop on row 12 it leads into a ring and a descending loop. The first continuation has two locations against three, yet five assigned parts against three and a width of 144 against 77 px. Its last gap is 19 px. [Coordinates](../../../../analysis/reading-book/evidence/near15/spans.tsv#L164-L167) · [Local](../../../../images/154_84v_1006227.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006227)

* **Reversal.** On [f115v rows 3 and 15](../../../../analysis/reading-book/evidence/near15/spans.tsv#L77-L78) the bowl follows the loop side only. Compare ink 204003033 and 204015025. Both continuations have gaps above 30 px before and at least 28 px after. [Local](../../../../images/204_115v_1006275.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006275)
* **Same continuation.** On [f79v rows 24 and 29](../../../../analysis/reading-book/evidence/near15/spans.tsv#L312-L314) the four preceding sites and all five following sites agree around ink 144024027 and 144029024. The middle spaces are 42 and 46 px. The outside cuts are tentative at 12–14 px. [Local](../../../../images/144_79v_1006217.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006217)

## Matched comparisons

Each cell gives pairs favouring the prediction / reversed / tied. Predict a bowl anywhere in the group after the cup, or a shorter group by each measure. These are exploratory directions chosen after inspecting multiple features.

| Division | Bowl | Fewer locations | Fewer expanded parts | Narrower box |
|---|---:|---:|---:|---:|
| 20 px | 12 / 4 / 32 | 29 / 13 / 6 | 24 / 17 / 7 | 29 / 19 / 0 |
| 15 px | 30 / 8 / 60 | 56 / 29 / 13 | 42 / 42 / 14 | 51 / 47 / 0 |
| Book spaces | 64 / 28 / 164 | 130 / 82 / 44 | 108 / 102 / 46 | 119 / 134 / 3 |

The samples overlap. In 71 pairs at 15 px with another measurable group, the bowl comparison goes 25 / 5 / 41 immediately and 6 / 11 / 54 one group farther. Fix the following first site too and the immediate result is 13 / 3 / 19 across 16 leaves. On the seven leaves contributing at 15 but absent at 20 it is 4 / 1 / 7 without fixing that site.

The book's 256 pairs share 365 targets. After choosing nearest rows first without repeating a target the bowl score falls to 24 / 16 / 90. Counting each matched target once gives bowls after 39 of 155 extra cups and 37 of 210 double loops. The apparent advantage in location count alone could come from indexing a whole arch through bowl at one location. Local repetition and uncertain spacing remain plausible. Look for an independent repetition on further leaves before using this to restore ink. No meaning follows.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/near15/check.py` from the repository root. [Script](../../../../analysis/reading-book/evidence/near15/check.py) · [Edition 14](../../../../analysis/reading-book/readings.js) · [Scores](../../../../analysis/reading-book/evidence/near15/scores.tsv) · [Pairs](../../../../analysis/reading-book/evidence/near15/pairs.tsv) · [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv). Book leads only, without new photographic judgments.

Use assigned sites in one straight segment without open layout, bad joins, detached rows or partial views. Require three consecutive gaps of threshold to 150 px, or book spaces of either grade up to 150 px. Match different rows of one scan with the entire first group identical including variants except G296 versus G64 after G296 before G75. Require the same midpoint third by location and equal separate counts of singleton cups and loops two to four sites before the group, following the [left context study](../../../../analysis/reading-book/evidence/switch14/README.md). Require all four previous sites assigned. G13 expands inside one site. Bowl counts any G9 including tagged forms. Parts count all book components.

In pairs, 1 favours the rule, −1 reverses and 0 ties. Triangle predicts G1 first after the loop, double predicts G64 first after the cup, and ending tests predict repetition of the last two sites. Balanced averages half-credit scores equally across leaves with related foldout views grouped. Other leaves and unused targets exclude all earlier matched sets in table order. There is no untouched test set.
