# Can the reader find two pictured items from short reminders?

24 December 2026 · [Question and rule before counting](plan.md) · [Primary counts](summary.tsv) · [Two lines to check](joint.tsv)

**The same-shelf prediction failed.** A separate comparison points to two lines on f102v2 that deserve reading together. The same two short forms occur there on one line in each of two neighbouring blocks. One form could point to a caption by the upper vessel, the other to a caption by the lower one. Their order reverses. A local preference for particular forms fits too.

## Same shelf

[Earlier work](../../../translation/paired_labels/README.md) already tested full forms, shifted gaps, pooled shaft tips and variable endings of longer forms. Here the caption itself supplies a proposed expansion, even if it is already abbreviated. Choose just enough of each caption’s opening to distinguish it from the other readable captions in its band, retaining at least three positions, and add G75. Exclude cases that would merely recover an existing G75 there. Require two different results in their own assigned prose, in drawing order, on separate ink.

| Form | Same-band pairs | Both found somewhere in the 38 blocks | In order at home | Reverse at home | In order in a different block, counting each destination |
| --- | ---: | ---: | ---: | ---: | ---: |
| Complete captions, earlier baseline | 104 | 11 | 1 | 1 | 1 |
| Distinguishing opening of at least three and curl | 59 | 19 | 0 | 0 | 2 |
| Same opening alone | 59 | 50 | 10 | 8 | 208 |
| Minimum two and curl | 62 | 22 | 1 | 1 | 24 |
| Same shorter opening alone | 62 | 59 | 29 | 29 | 827 |

Only five of 68 three-or-more plus curl candidates occur in their home prose. Of the 59 pairs none succeeded elsewhere on the same panel in 83 possible placements. Both out-of-panel forward hits belong to F117/F118, reaching V17 and V44. Allowing one line break, capping box gaps at five pixels instead of 150 or requiring both outside run boundaries still gives zero home pairs for the main prediction. The unmarked openings at five pixels give six in each direction. The two-position curl test’s one forward hit, F140/F143 at V29, reuses the second cue for F132 in the same block. It disappears at five pixels or with both outer boundaries. The full-caption success repeats the [known nested F095/F097 case](../../../translation/paired_labels/README.md#two-tempting-pairs-on-f99v-scan-176). These are overlapping comparisons, not independent trials.

## An unplanned comparison across neighbouring shelves

[Ordinary f102v2 photograph](../../../../images/181_102v_part_1006252.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006252) · [Source record](../../../translation/paired_labels/sources.tsv#L13). The locations below are book leads. This test makes no new visual judgment.

* [Upper V42, F222](../../../reading-book/index.html#181/181110001/0), 181110001–005, x895–1068 y986–1043. The index puts three cups before a ring and hook. [Lower V43, F231](../../../reading-book/index.html#181/181119001/0), 181119001–007, x1500–1759 y2103–2179, starts with a ring, tall pair and cup. [Earlier comparisons](../../../translation/parts/README.md) discuss the other cup, ring, hook and final return with two slants.
* [Row 14](../../../reading-book/index.html#181/181014019/0), 181014019–026, x1476–1816 y2770–2864. Both openings plus a curl occur as neighbouring indexed runs with 61 pixels between boxes. Among [55 distinct-form pairs](cross.tsv) drawn from successive vessels on the same panel, only this one has adjacent complete runs in any of the 38 blocks. Within all book rows classed as lines the [eight positions](eight.tsv) occur uninterrupted only here, checking both orders.
* [Row 7](../../../reading-book/index.html#181/181007012/0), 181007012–015 x1071–1191 y1504–1587 and 181007023–026 x1501–1598 y1553–1612. The same candidates occur in reverse with two intervening runs. The entered base forms occur as whole runs 23 and 89 times respectively across horizontal lines with no tentative or open ink in the run. [Only these two lines](joint.tsv) contain both. Given those two lines and their contents, shuffling their seven and nine runs respectively gives a chance of 1 − (6/7 × 8/9) = 5/21 for forward adjacency at least once. This addresses order only.

Of [24 neighbouring block pairs](same_line.tsv) on the same panel, V42/V43 alone share a pair of different four-position whole runs ending in G75 on one line in each block. Ten pairs of unrestricted shapes do this in those blocks. The corresponding position in [F117](../../../translation/labels/register.tsv#L117) gives exactly the same short form as F231. Shuffling proposed short forms across all 68 three-or-more candidates gives [190 of 19,999](shuffle.tsv) assignments with any two neighbouring blocks sharing their corresponding candidates in this way. That control erases local writing preferences. Shuffling within panels gives 9,455 of 19,999. Indeed, assigning the two forms at random to the seven eligible positions on this panel puts one in each block in 10 of 21 ways. Reordering within the same block cannot change that outcome. These comparisons were chosen after seeing the pair.

The omissions would have to differ. Even if the first curl restores a ring and hook, that expansion cannot restore the other caption. [The five other eligible clear captions ending this way](replacement.tsv) never return in their assigned blocks with a curl substituted for those last two positions. Only F222 does, and two of its three matches are embedded in longer runs. This leaves L2 and D33 open. Nothing here identifies an ingredient, fixes an expansion or yields a word.

## Reproduce

Run `python3 -B analysis/reference-plan/third/order/check.py` and `python3 -B analysis/reference-plan/third/order/null.py` from the repository root. Both run [orders.py](orders.py). It uses the [current book](../../../dictionary/10-review/visual/symbols/current/locations.tsv), [row ordering](../../../translation/corpus.py), [caption register](../../../translation/labels/register.tsv), [bands](../../../recipe-parallels/formulas/slots.tsv) and [earlier mapping](../../../translation/paired_labels/mapping.tsv). G13 stays whole. Pooled base assignments lose slant counts, tip variants and return details. Aliases count once. Open or tentative locations cannot match. Suppress recorded caption and vessel runs in the 38 assigned blocks. The whole-manuscript diagnostic instead takes all indexed horizontal lines. [Queries](queries.tsv) · [Occurrences](hits.tsv) · [Pairs](pairs.tsv) · [Cross-block occurrences](cross_hits.tsv) · [Run positions](f102v2.tsv) · [Post hoc comparison](check.py) · [Shuffle](null.py). The shuffle allows all 57 eligible cross-block position pairs before dropping equal forms, leaving 55 actual pairs.
