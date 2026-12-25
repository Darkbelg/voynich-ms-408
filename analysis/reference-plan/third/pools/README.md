# Do the pool captions return in prose?

24 December 2026 · [Question and plan](plan.md) · [Caption placements](inventory.tsv) · [Image register](sources.tsv) · [A3 and A5](../../../section-questions/pools.md#what-does-each-short-inscription-refer-to)

**Two leads for the photographs.** The most specific match is on f83v. The more intriguing order is on f80r. Both are comparisons of current book assignments. This is a search report, with no independent judgments of the ink. See the accompanying readers’ reports for any disagreement.

## One candidate that could tie distant passages together

On [f83v at Yale](https://collections.library.yale.edu/download/tiff/1006225) ([offline original](../../../../images/152_83v_1006225.tif)), the isolated group **152103001–007**, (2268,2600)–(2436,2665), matches the end of row 5 **152005039–045**, (2417,503)–(2579,563). These are the [only two indexed occurrences](other.tsv) even allowing matches across spaces and pulling together recorded G3 tips on scans 003–179. G13 stays whole. The preceding gap in the prose is marked possible. The two locations were [already in the inventory](../../../grounding/bull-test/inventory.tsv#L21298). An initial check for this sequence through scan 180 also found no further hit. The final comparison excludes 180, shared with f102r. No test on the reserved f102 vessels was made.

[Two](../../../translation/pose-e/README.md#L30) [accounts](../../../translation/pose-f/README.md#L24) describe a fork with two open ends by the lower figure. The upper drawing has a separate tube with multiple ends, so referring to an outlet in the upper text would make sense. A writer could also reuse an ending or copy a local expression. The text is high above the lower drawing. The comparison cannot decide whether these are names for structures, material or actions. Require a second example that predicts a contrast among these features before attempting a gloss.

Of [12 complete agreed captions at least seven places long](by_caption.tsv), only this one and f80r caption 8 have any counterpart in the 20 pool pages of prose even when gaps are ignored. Both have one on their own page. Exchanging intact caption sets among five folded sheets [gives 0.6 on average](lengths.tsv#L10), with 6/120 allocations reaching two. The threshold was chosen after inspection. The f80r group itself crosses an indexed cut at all [15 prose occurrences on eight scans](spans.tsv). Its frequency makes it a weak anchor.

## Two cycles on f80r

Number the [ten short inscriptions](inventory.tsv) along the top of [f80r](../../../../images/145_80r_1006218.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006218)) from left to right. Scan the 43 prose rows for these ten complete groups. Only three return, in descending picture order twice. The row numbering below starts with the prose. The reading book counts the ten captions first.

| Caption position | Caption beginning | First prose occurrence | Second prose occurrence |
|---|---|---|---|
| 9 | 145109001 | 5, 145005038–041 | 27, 145027011–014 |
| 7 | 145107001 | 16, 145016048–051 | 28, 145028004–007 |
| 3 | 145103001 | 21, 145021022–026 | 41, 145041022–026 |

The break between rows 23 and 24 divides the two cycles. [Physical observations](../../../translation/pose-c/README.md#L29) and a [second account](../../../translation/pose-d/README.md#L20) support comparing separate figures above the text. Assignment at the right edge is especially uncertain. The [six occurrences](readings.tsv#L2) have 132, 46, 55, 11 and 127 intervening runs. This cannot be treated as an adjacent list. Seven of the ten captions do not return whole.

* Of [400 caption-set and prose-page combinations](orders.tsv), only nine have even three distinct complete matches. This is the only one with two complete repetitions of three different forms in the same order. The selected case is included. The combinations are dependent and some pages have no eligible captions.
* [Compare alternate divisions](changes.tsv). Trial divisions retain all six. Requiring firm boundaries leaves only 9 and 3. Allowing a prefixed G1 adds seven copies of 9. Ignoring gaps entirely gives 16 matches including caption 8 between 9 and 7 at 145012029–036. It follows G1 and crosses an indexed cut at 032–033. Adding it alone would be selective.
* [Local control](controls.tsv). Take any two four-position forms and one five-position form, each recorded exactly twice on this page and once on either side of the break. Of 20 such triples, [five](triples.tsv) repeat their own order, including this triple. They share forms. Without requiring a hit on either side, 13 of 168 repeat. This checks how easily the prose can furnish an order, independently of any drawing.
* The same ten captions on [f84r](../../../../images/153_84r_1006226.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)) give 9, 7, 9, 7 at 153010054, 153015014, 153017040 and 153026032. Only the second has two clear boundaries. Caption 3 occurs as a possible pipe caption at 153110001, with no whole match in that prose. The assignments also fit a relationship with a pipe. The shorter contrast in [the earlier study](../../../grounding/README.md#L40) was already known.

## Does this distinguish people and outlets?

Of 171 candidate placements, 66 have at least three certain positions with two prior assignments agreeing on person (21), pipe (39) or bath (6). [Across sheets](transfers.tsv), just two complete types repeat. One links a person assignment to a pipe. The other links two people and a pipe. Repeated classification alone supplies no secure name for either category.

[Whole runs](trials.tsv) give 12/66 captions matching at least once on their own page against 9 on average under all 120 sheet assignments. Thirteen reach 12. None gives two different local captions on one prose row in the actual arrangement. [Adding G1](pairs.tsv) restores only the known f77r pair. The [older f82v parallel](../../../translation/pose-audit/README.md) includes disputed placements. G3 pooling changes the latter rate of pages with at least one pair from 24/120 to 48/120. These searches do not decide A3 against A5.

Run `python3 -B analysis/reference-plan/third/pools/order.py` from the root to rebuild all local tables. [First comparison](test.py) · [Follow-up after inspection](order.py) · [All local prose sites](sites.tsv) · [Page pairs](matrix.tsv) · [Two selected forms](two_forms.tsv). The [book reader](../../../translation/corpus.py) preserves order, split parts and aliases with joined locations counted once. Tentative and unknown positions block a match. The [current words](../../../dictionary/10-review/visual/symbols/current/words.tsv) supply boundary flags. The [previous caption table](../../../translation/outlets/captions.tsv) supplies placements. Rows containing any such caption are excluded from prose. Tables keep variants unless explicitly pooled. A plain G3 assignment does not establish tip identity. No external material was added.
