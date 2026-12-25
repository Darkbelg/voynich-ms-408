# Can both neighbours restore the whole group?

24 December 2026 UTC · [Working book](../../../parallel/index.html) · [Locations of the leads](focus.tsv) · [Source ledger](sources.tsv)

**I would use the parallels to align passages and leave the curl unexpanded.** If the whole context regularly implied a particular expression, both adjacent groups might recover it where each one alone failed. There are individual successes. As a general rule it loses to looking only left. To support D33, a specific longer ending would also have to recur in distinctive contexts more reliably than competing endings. The candidate here differs from D65 in both opening and proposed expansion.

## A recovery and a failure

* [f80v](../../../../images/146_80v_1006219.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006219)), 146010015–030, and [f82v](../../../../images/150_82v_1006223.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006223)), 150005013–028, share four indexed groups of three, four, five and four positions. Hide the five at [146010022–026](questions.tsv#L1981) or [150005020–024](questions.tsv#L2218). The other leaf supplies the only complete match for the two flanks. Both single neighbours predict a more frequent group of four instead. Count this as one parallel. The first division has box intervals of 1 and −1 pixels. Joining the first seven leaves the five intact. Of [3,557 cross-block comparisons](double.tsv) with the same first and last groups and at least three positions in each interior group, four pairs match both interiors. Two have four distinct groups and agree on recorded variants. Blank tags can conceal differences.
* [f106v](../../../../images/190_106v_1006261.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006261)) has the same six, five and four positions twice, starting at 190011024 and 190016021. On [f115v](../../../../images/204_115v_1006275.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006275)), 204034020–033, the two outside groups match. [The five predicted](questions.tsv#L4487) at 204034026 are wrong. The middle ends in a descending curl where the longer form has a low arch and high hook. The predicted five actually come **after** the right neighbour at 204034034–038, box 2111 2251 2283 2357. Local repetition with variation fits this too. Both longer examples come from a single leaf.

**The photographs weaken the second comparison.** On f106v both readers on [line 11](../readers/11a.md#L15) ([second reading](../readers/11b.md#L9)) favour a cup and separate slant at x1604–1632 where one arch is indexed. On [line 16](../readers/16a.md#L17) ([second reading](../readers/16b.md#L15)) they retain the arch. Both longer middles have a loop on the left shaft. On [f115v](../readers/34a.md#L15) ([second reading](../readers/34b.md#L15)) the corresponding tip is free. I withdraw the exact match through that shaft and would keep the two longer endings separate. The following five were initially an index lead. [The later photographic check](../readers.md#the-other-apparent-exchanges) finds a free left point and a small unassigned trace at 204034034–038. Counts below describe the unchanged index. They use no measurement of the space left by the missing group.

## How often did the prediction work?

The [earlier study](../../../reading-book/evidence/cloze/README.md#can-the-neighbouring-signs-supply-a-missing-group) supplied length and used wide gaps. [Echo](../../../reading-book/evidence/echo/README.md#predicting-the-missing-material) tested identical outside groups. Here the two groups can differ and the only length information is the minimum of three.

| Available neighbours | Questions | Both | Left alone | Right alone | Overall favourite |
|---|---:|---:|---:|---:|---:|
| Whole, seen together in training | 4,546 | 190 | 286 | 257 | 147 |
| Same, three unlike groups | 4,111 | 156 | 222 | 209 | 134 |
| Whole, retaining variants, seen together | 3,686 | 121 | 186 | 183 | 127 |
| Nearest position each side, all questions | 19,387 | 957 | 720 | 798 | 483 |
| Up to two each side, all questions | 19,387 | 775 | 653 | 819 | 483 |

[Scores and controls](scores.tsv) · [all matched full contexts](questions.tsv). The columns compare guesses on the same questions within each row. Copying the left or right neighbour scored 128 and 93 in the first row. Both whole neighbours got 73 answers missed by every listed control and copying. Retaining variants cuts the one-position advantage to 635 against 609 for the right alone. Neither score demonstrates a reliable expansion.

## Why the curl remains open

[All corresponding pairs and changes](pairs.tsv). After the three-position opening in the f115v middle, I counted each distinct pair of complete outside neighbours once per alternative ending on different leaves. The proposed ending occurs in **three** such contexts. Two competing two-position endings each occur in **four**. The repeated passage on f106v contributes only one context. There are 3,183 eligible middles with this opening, 150 ending immediately in the curl. [Competing sites](competing.tsv) include the 466 middles with matching neighbours on another leaf and this opening.

[Shuffling the endings](endings.tsv) within each scan after this opening gives three or more for the proposed ending in 314 of 999 rearrangements. One rival, a ring and low crossed loop, reaches four in just 12 rearrangements considered on its own. But 453 give at least four for some two-position ending without a terminal curl among 19 alternatives. The shuffle preserves scan frequencies and breaks local associations. The opening and comparisons were selected from these data. Allowing every opening would create more chances. No single ending is identified.

## Reproduction

Run `python3 -B analysis/reference-plan/fourth/full/find.py` and `python3 -B analysis/reference-plan/fourth/full/endings.py`. The [existing loader](../../../translation/corpus.py) reads the [shared inventory export](../../../reading-book/readings.js) in book order with G13 whole, split positions retained and joins counted once. Use consecutive complete groups on one line in one segment, all positions assigned and non-tentative. Exclude the whole test leaf from training, combining contiguous scans connected by shared folios, including the 85–86 foldout together. The book has already been studied so this is exploratory cross-validation. Count training occurrences, break modal ties by training frequency then G code, and score unseen contexts as misses. The firm-query subset uses clear edges or row limits around all three groups. Trial divisions and recorded variants are sensitivity checks. In the ending table, ge counts shuffles at or above the observed number, any_two_ge does this for the maximum over eligible two-position endings. Rows with fewer than 20 occurrences and zero matches are omitted. Source details for other passages are in the [full ledger](../../../dictionary/10-review/corpus/sources.csv).
