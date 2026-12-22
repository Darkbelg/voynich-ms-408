# Which nearby repeats are worth following?

I tested a narrower question after the plant readers flagged a local repeat. Could one complete label select its own panel from the 15 pharmaceutical panels with both fragment labels and prose? Only the printed editions were used for the search. Requiring a unique panel rules out a common expression as an anchor even when it happens to be next to a drawing.

**Only one location survives both ways of treating gaps, in both editions.** It is the already studied f89r2.5 / .22 correspondence. This screen establishes neither independence of the editions nor a value for the repeated group.

## What changes with spacing

The [design](local-design.md) preceded the count, after the f99v example was known. [Code](local.py) · [every label and exclusion](local.csv) · [matching lines](local-hits.csv) · [counts](local-results.txt). [ZL](../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) and [IT](../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)) were kept separate. There were 174 eligible labels out of 194 in ZL and 187 out of 195 in IT. These counts describe the editors’ records. They differ over what counts as a label.

| Rule | Own panel among matches, ZL / IT | Own panel alone, ZL / IT | Same unique panel and line in both |
|---|---|---|---|
| Keep the edited divisions | 13 / 11 | 3 / 2 | f89r2.5 and f99r.25 |
| Allow optional gaps inside the label | 14 / 14 | 3 / 5 | f89r2.5, f89r2.18 and f99v.31 |

The first rule accepts commas and periods as separators of equal status, including between label components. The second allows a gap between any two letters of the edited string. Both require outside boundaries. Neither crosses an interruption, a line end or an unresolved reading. A new rival can disqualify an existing hit when gaps are relaxed. The 15 panels differ in length and some share leaves. I would use this as a feasibility check only. No chance level or independent prediction can be inferred.

- **f89r2.5** is recorded as `opcheor`, also on .22 before `opcheol`. ZL 5828, 5851 and IT 3786, 3803. **f99r.25** is recorded as `okeoly`, also on .18. ZL 6266, 6257 and IT 4072, 4065. Both were already studied. Bouchard found some striking spatial alignments starting with known repeats. Predicting a covered word from position or the neighbouring ending failed on other examples. See [the report, lines 3–25](../bouchard-overlap/originals/research/2026-11-18-noms-dans-une-phrase/RAPPORT.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-une-phrase/RAPPORT.md#L3-L25)).
- **f89r2.18** is recorded as `cheys` in both editions, but .14 reads `chey.s` in both (ZL 5845, 5840 and IT 3799, 3795). I looked at [the original](../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)) after the search. [Continuous window](f89r2.png), x5150–6720 y1280–2440, [detail](f89r2-detail.png), x6160–6850 y1710–2210. Look under the dark split and between the drawings. In the upper line a low linked stretch and a descending curve end around x6370, then an isolated hook starts around x6440. The lower run near x6300–6430 y2140 has a much closer final hook. Holes, curved strokes from below and faded ink complicate comparison. I would leave the division open. This match requires ignoring the space in the upper line.
- **f99v.31** is recorded as `doldam`, with .34 divided differently by IT. See the [plant readers’ image](03-plants/end.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)) and [last section of their audit](03-plants/checks.md). A similar final stroke near a right edge might be positional.

I would keep f89r2.5 as a positive example when testing whether a procedure can find repetitions that we already know. It cannot also supply independent evidence for a translation derived from it.

## Independent check and a difference in the denominator

The [independent implementation](06-challenge/local/notes.md) accepts 172 ZL label records, two fewer than my 174. Compare [their inputs](06-challenge/local/inputs.tsv) with [my records](local.csv) at [ZL lines 6396 and 6398](../../handoff/sources/ZL3b-n.txt#L6396) ([original](https://www.voynich.nu/data/ZL3b-n.txt)). I removed the full initial identification comments on f100r.16 and .18, including “1st half” and “2nd half”. Their narrower parser withholds both. Under the strict rule the first finds f102v2.19 and the second has no match. With optional internal spaces the second also finds f101v.22 and f102v2.19. See the [direct check](06-challenge/eligibility.txt). Neither finds its own panel. The surviving location is unaffected.

The more revealing check hides the label's home and tries to recover it. Outside the examples on f99, among 100 agreed label locations, the strict unique-match rule returns one right and seven wrong destinations. The rest make no unique prediction. Allowing internal gaps gives two right and seven wrong. Both right destinations are f89r2, the panel offering the most text to search. This tests identification of a label's own panel. It cannot tell us whether the writer mentions that same thing somewhere else.
