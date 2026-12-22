# Do the first groups identify the subject of an entry?

**Photographic review.** The tips at 185037014 and 185037021 agree. At 185036009 both readers see a left eye instead. [Decision and photographs](../../../../analysis/reading-book/evidence/carry17/README.md)

**Keep the second group on f104r available both whole and with its initial triangle removed.** Two later groups agree with the shorter version in the book. Elsewhere the same sort of echo points back across an entry break. I would make no new sentence division from these counts.

## Where to look

The following are numerical leads selected after scoring [all matches](../../../../analysis/reading-book/evidence/topic17/matches.tsv). They rely on assignments in edition 16 and await independent review of the photographs.

* [f104r](../../../../analysis/reading-book/index.html?divisions#185/185036007/0), [local](../../../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256). At 185036007–011 (673,2481)–(828,2583), omit the triangle to obtain 185037013–016 (1092,2549)–(1209,2613) and 185037020–023 (1446,2551)–(1581,2620). Their bounding gaps measure 54 and 42, 52 and 34, and 47 and 38 px respectively. Compare 185036039–042 and 185037038–042. This could be a prefix, a separate word or simple local repetition. Check especially the tall tips before accepting identity.
* [f99v](../../../../analysis/reading-book/index.html?divisions#176/176029008/0), [local](../../../../images/176_99v_1006247.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006247). The second group at 176029008–012 (911,2154)–(1086,2241), minus the first site, agrees with 176030015–018 (1182,2246)–(1310,2336). But the same four places occur at **176022015–018** (1206,1568)–(1346,1658), one writing row *above* the opening. The book records the same left tip for all three. Every outside gap is at least 22 px. This is the best counterexample to taking a repeated shorter group as proof of the new entry's subject.
* [f103r](../../../../analysis/reading-book/index.html?divisions#183/183027001/0), [local](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254). All seven sites of 183027001–007 (434,1598)–(604,1677) agree with 183028007–013 (637,1672)–(831,1750). Even the 20 px rule preserves the two groups. Their surroundings contain many close alternatives. The shorter group at 183039007–012 agrees with the following opening 183040001–006, but has only 5 px on the right.

## Can this locate a division?

Use the first or second group of the opening row as a proposed title. For each eligible internal group later in that entry, test whether it repeats this title, the equivalent one in the next entry, both or neither. Also try removing just the first physical location of both candidate titles. Use every eligible pair even when one opening is too short to match. The [counts](../../../../analysis/reading-book/evidence/topic17/echo.tsv) give exclusive matches in the two central columns. Different cuts change eligibility.

| Book group | Questions | Own only | Next only | Both |
|---|---:|---:|---:|---:|
| First | 9,113 | 2 | 4 | 0 |
| First, shortened | 9,113 | 26 | 49 | 0 |
| Second | 9,400 | 49 | 52 | 11 |
| Second, shortened | 9,400 | 30 | 12 | 0 |
| Second, shortened, equal row distances | 1,441 | 5 | 2 | 0 |
| Second, shortened, reserve | 1,475 | 2 | 2 | 0 |

For this last shortening rule, moving every interior stop one row earlier gives 29 against 38 exclusive matches, one row later 25 against 33. At the original stops the previous entry as foil gives 28 against 16. The [margin stars](../../../../analysis/reading-book/evidence/direct15/turns.tsv) as cuts give 12 against six. But grouping at 15 px instead gives 14 against 17 and at 20 px six against 12. Among 1,298 tests where both openings and the hidden group survive all three word divisions, the result is four against three, contributed by just three versus two distinct opening locations. The [follow-up](../../../../analysis/reading-book/evidence/topic17/control.py) also compares the same opening with the preceding and following material at equal row ranges. Across 247 eligible openings the shortened second group occurs in 16 of 3,314 following positions and five of 2,990 preceding positions. At 20 px the figures are four of 2,536 and six of 2,325. [Counts by opening](../../../../analysis/reading-book/evidence/topic17/controls.tsv)

## Can we retrieve a different group?

Take two consecutive entries on the same scan. Exchange internal groups on different rows with equal offsets from the respective starts. Require different answers, the same number of sites and widths within 15 px. Keep only pairs where neither opening is within one edit of either answer. In the stricter test both immediate outside neighbours must match as well. The two answers are supplied, so this is easier than open recovery.

| Opening and score | Matched neighbours | Wins | Ties | Losses | Mean win minus loss per scan |
|---|---|---:|---:|---:|---:|
| First, overlap | Optional | 1,268 | 643 | 1,264 | −0.038 |
| First, learned | Optional | 1,170 | 759 | 1,246 | +0.001 |
| Second, overlap | Optional | 1,125 | 710 | 1,098 | −0.003 |
| Second, learned | Optional | 1,025 | 895 | 1,013 | −0.016 |
| First, overlap | Required | 73 | 46 | 78 | −0.122 |
| First, learned | Required | 55 | 51 | 91 | −0.238 |
| Second, overlap | Required | 63 | 48 | 73 | −0.134 |
| Second, learned | Required | 68 | 46 | 70 | −0.007 |

Overlap is twice the shared site count including repetitions up to the smaller multiplicity, divided by total sites. Maximize its sum over the two pairings. For the learned score count cooccurrences of the last two opening sites with a complete target anywhere in that entry's eligible later rows. Add half a count and maximize the product across the pair. Train on development leaves only, excluding the tested leaf family. Repeat separately for all cuts. The learned score for the first group on reserve wins 226 and loses 188 before matching neighbours, yet the equal-scan difference is −0.018. With neighbours matched this becomes seven wins against 16 losses. With one near-copy-free pair per scan in manuscript order, first and second learned scores win 42 and 37 against 41 and 43 losses. Questions reuse passages and are exploratory. This gives no dependable way to recover a missing group from the start of its passage.

## Reproduction

[Plan](../../../../analysis/reading-book/evidence/topic17/plan.md) · [Scores](../../../../analysis/reading-book/evidence/topic17/scores.tsv) · [All swaps](../../../../analysis/reading-book/evidence/topic17/cases.tsv) · [Book passages and boxes](../../../../analysis/reading-book/evidence/topic17/passages.tsv) · [Photograph source register and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

Use straight rows in contiguous stretches containing an internal stop. Skip ambiguous, interrupted-order and detached rows and duplicate views. Stretch endpoints also act as cuts, including on incomplete stretches. Use assigned groups within single fragments and internal answers of three or more physical locations with known neighbours on the same fragment. Retain all tags, expanding G13 within one location. The star test treats unrecorded inner starts as unmarked. Equal distance and lag measure writing rows, which can differ in length and can pass drawings. The tests use no external transcription. All panels have previous research exposure.

```sh
python3 -B ./analysis/reading-book/evidence/topic17/test.py
python3 -B ./analysis/reading-book/evidence/topic17/control.py
```
