# A change in spacing with and without a curl

24 December 2026 · [Photographs and separate observations](readers.md) · [Locations](sites.tsv) · [Sources](sources.tsv) · [Earlier proposal](../review/README.md) · [Judgments](../../../HYPOTHESES.md#ranked-assumptions)

**I would stop trying to expand these passages as two abbreviations sharing a final mark.** The visual contrast turns up within a single page. It failed the test I had proposed for identifying the same expression. The most useful result is a narrower one. The gap after the interior curl can be real even when two indexed groups are poor guides to what an author meant.

## A stronger comparison than the first two plant pages

![Two details of f84r at the same scale, row 24 above row 12](84r.png)

[Full f84r](../../../images/153_84r_1006226.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006226) · [Reader notes](readers.md#four-passages-on-f84r). Follow the two tall strokes near the left. On **row 24** above, an extra descending curl at 153024036 leaves about 49 pixels before the low barred pair. On **row 12** below, the pair starts 12–13 pixels after the shafts, with no intervening curl. The same three low cups, two lobes and final curl follow. The lower left tip comes very close to the line above.

There are two more versions on this page. [Row 19](ink/84r-c.png) has the extra curl with a 30–32 pixel gap. [Row 13](ink/84r-b.png) lacks that curl and has a 4 pixel gap, **but the left shaft has a loop**. Calling all other strokes identical would erase a possible distinction. Four comparisons here come from only two examples of each form.

![Two passages of f79v with the same contrast and a shorter ending, row 33 above row 2](79v.png)

[Full f79v](../../../images/144_79v_1006217.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006217) · [Reader notes](readers.md#f79v-and-other-pool-pages). The ending has one fewer group than on f84r. The extra curl at 144033028 is joined to the right foot of the tall pair, followed by 18 pixels. On row 2, 144002010–011, there are about 10 pixels straight to the bar. The left tips look free in both. The smaller difference and the 15 pixels between the first head and ring on row 33 leave the grouping uncertain.

This repeats the [plant-page contrast](../review/README.md) on a single page. The earlier [cup inventory](../../alternation/cups/results/start.tsv#L78255) and [opening study](../../translation/marsh/continuation.tsv#L5) already cover these locations. Both examples came from the book search. No priority claim is intended.

## The example on adjacent lines

![Two successive lines near the bottom of the same block on f99r](99r.png)

[Context](ink/99r.png) · [Full f99r](../../../images/175_99r_1006246.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006246) · [Reader notes](readers.md#adjacent-lines-on-f99r). The short group **at the end** of the f79v comparison, a barred pair, one more cup and a descending curl, appears **at the start** of the lower passage on f99r. Both readers saw roughly 52 pixels before the crossed shafts. Above it the corresponding cups run straight into the crossing. The lower line then repeats the crossing and ending a second time. This is worth preserving for comparison. An upper tail obscures one lower pocket, and copying nearby shapes is a particularly strong alternative here. The passages do not have matching neighbours.

## The test that changed my recommendation

The earlier proposal required finding one spelling **between the same two surrounding groups** as the other spelling. The test allowed the pieces before the curls to stand for entire expressions. It assigned no sound, word, number or language.

* [Look up the context first](context/README.md). In 12,575 comparable horizontal runs on scans 115–120 and 135–178, there were 794 cross-scan combinations sharing the outside neighbours. Just 20 had room for the specific change. They reused ten split sites, all with at least one uncertain boundary. **None matched inside.** This is a weak test against occasional or variable abbreviation.
* [Look up the inside first](context/centres.tsv). In the same data 26 of 1,594 distinct candidate pairs had a possible single-run counterpart on another scan after dropping the first curl. Of 196 location combinations, 125 had both neighbours available, reusing 22 split sites. None matched both neighbours. Only eight of the 125 had firm central boundaries, five using the same f99r split. These are two views of the same material.
* [Recheck the original 20 families](fresh/README.md). The nine eligible new pool comparisons are already included in the broader 125. No new plant passage had the split form. [Independent detached inscriptions](detached/README.md) gave no full match for any of the four proposed halves among 563 complete intervals. The single Leo candidate for a whole combination has a doubtful cup. The older f71r control did recover both of its halves.
* [Check the early result against chance](null/README.md). Preserving the lengths of both pieces, 1,317 of 1,999 re-pairings reached at least the three firm comparisons reported earlier. The [f43v pieces](local/README.md) occur 54 and 63 times individually and only once in order on the early pages. The original counts warranted inspection. They do not justify promoting the interpretation.

### What changes when both spellings are on one scan?

I added this [exploratory check](adjacent-plan.md) after seeing the examples. Swap the second pieces within a scan, preserving length, keeping the first piece fixed and requiring the counterpart on a different physical row. The [program](adjacent.py) counts a starting site once even if multiple counterparts exist. This check can disturb local writing habits and reuses material across trials. Results are descriptive.

| Starting pairs | Sites with a counterpart | Median of 1,999 shuffles preserving both lengths | Middle 95% | Shuffles at least as high |
|---|---:|---:|---:|---:|
| 2,010 with both curls, drop the first | 9 | 7 | 5–10 | 367 |
| 2,324 with only the final curl, keep all marks | 61 | 47 | 39–54 | 0 |

[All counts](adjacent.tsv) · [Sites](sample.tsv) · [Draws](draws.tsv). Matching only the second length gave 96 of 1,999 for the first row. The result depends on the control. Neither experiment demonstrates equivalence. The second row could reflect small differences in how an editor divides recurring writing. Only one of its 90 local location combinations had firm boundaries throughout.

![f58r lines 5 and 9](58r.png)

That one case is on [f58r](../../../images/115_58r_1006188.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006188)). At the proposed break after the first hook, both readers measured 21 pixels on line 5 and 14–19 on line 9. **The index calls one divided and the other continuous.** The closeness of the gaps leaves open how the author read it. In another [apparently exact 13-position control](repeat.png) the readers found a likely extra cup on f75v. See [both controls](readers.md#the-controls). I would check the photograph before treating either as evidence of different word divisions.

## The historical check

In a Bavarian natural history manuscript, the transcription on [f109ra, line 3](../../germanic/ref/data/ref_F001_diplomatic.txt#L2698) has *vn̄ dē*, “and the”. Removing the first bar and the space yields exactly the spelling on [f103rb, line 30](../../germanic/ref/data/ref_F001_diplomatic.txt#L1805), *vndē*, “below”. Recovering the same shape can give a false match even in writing we can read.

[The German comparison](bavarian/README.md) found a more plausible common reference in an early sixteenth-century Erfurt council text. Two places likely refer to the same feast, given the instructions about [Twelfth Day and Three Kings’ Day](bavarian/calendar.tsv). A [note on the shorter transcription](bavarian/F252-t15512.txt#L7) reports **two** black strokes over the line. Their function is uncertain. A single encoded bar would have concealed this fact. The count used [ReF v1.0.2](https://zenodo.org/records/5793616) ([offline record](../../germanic/ref/originals/record.html), [offline XML](../../germanic/ref/originals/ReF-v1.0.2.tar.gz)). This is a check on the comparison method, with no inference that MS 408 is German.

In a Latin control from Prague V G 7, f93r, lines 1, 9 and 21, the edited variations *cor(pus)* and *corpus* restore the letters when the abbreviation goes away. In X H 10 f106r, two appearances of a phrase about body and blood differ in spacing, with the editorial expansions still present. Neither licenses the proposed joint abbreviation. [Havel and Krmíčková, pp. 44–45 and 61](https://digilib.phil.muni.cz/sites/default/files/pdf/131269.pdf#page=28) · [local pp. 44–45](../../sign-analogues/prague/originals/plates.pdf#page=28) · [local p. 61](../../sign-analogues/prague/originals/plates.pdf#page=45) · [source record](../../sign-analogues/prague/sources.tsv#L3).

## Could we get a meaning by another route?

| Proposed reading | Check and result |
|---|---|
| A direction on the zodiac | [Opposed hands on Cancer](readers.md#does-an-inscription-indicate-facing-one-another) have a possible common opening. A second pair reaches the same way and has clearer examples of that opening. |
| A sign for clothing | The [best Gemini rule](clothes/README.md) misses all 11 agreed clothed pale-bull figures. |
| “Dry in the second degree” | [Neither candidate](grades/README.md) selected from henbane and houseleek predicted peony against water lily. Plant identifications are provisional. |
| Reusing a product | [Five new groups on f99v](product/README.md) fail to recur among 35 comparable runs in the next band. The two bands could be separate entries. |
| Four labels repeated on the reverse | [No match](folds/README.md) among the 103 comparable runs in the four f85r2 blocks. An explanation need not quote the labels. |

**Stopping decision.** Keep the observed contrasts for reading the ink. Reopen shared shorthand if an independently understood parallel identifies a missing expression, or if repeated, photographically verified substitutions between unchanged neighbours distinguish it from ordinary variation. Nothing here gives us a word to translate. D53 remains parked. The reserved f102 comparisons and later starred tests stayed closed.

### Scope and reproduction

36 agents contributed, including nine independent pairs of visual readers. Other assignments covered the searches, historical controls, alternative readings and critical checks. No agreement between readers is counted as a second occurrence. The searches used [the book inventory](../../parallel/inventory.cjs), G13 whole, original run order and one count per joined location. Possible gaps stayed available, with firm subsets separately identified. The [fixed-family test](fresh/plan.md) retains recorded details. The broader search pools variants. No book entry changed. Run `python3 -B analysis/reference-plan/second/adjacent.py` from the repository root to regenerate the context tables and the local comparisons. Run `python3 -B analysis/reference-plan/second/photos.py` to validate the image sources, compare locations to the book and reproduce the details. The individual reports link their own scripts and data.
