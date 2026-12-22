# Can we put the rows of an entry back in order?

**We can often recognise the first row from its interior. Which ending goes with which opening remains unresolved.** A reading that uses an interior G7 to start a new statement needs independent support. It may belong to a pattern extending along the opening row. The result helps us choose passages to compare but supplies no translation.

## What carried over

After fitting on other scans, I showed the model two samples from the same proposed entry, in each case locations 5–16 from the left. Both rows had at least 20 ink locations. The model had to decide which came first using frequencies alone. Line width, margins, stars, gaps and absolute position were hidden. The [layout study](../../../../analysis/reading-book/layout/README.md) supplied the entries.

| Earlier and later rows | Development correct | Reserved correct |
|---|---:|---:|
| First and second of at least three | 342/453 | **74/97** |
| First and last of at least two | 260/360 | 54/69 |
| Second and last of at least three | 162/313 | 34/62 |
| Second and penultimate of at least four | 152/311 | **28/60** |
| First-row rule shifted to second and third of at least four | 163/314 | 32/62 |

The first versus second result held on **22 of 25** reserved scans by majority, with two tied. It gave 54/73 below the top of a scan on rows made from one strip each, 73/96 where the narrower row spanned at least 80% of the wider, and 26/36 when the first row was narrower. Sampling locations 17–28 on rows of at least 32 gave 60/80. Row width alone ranked the first before the second 60 times with one tie in 97, but ranked the second before the last 59/62. Length is already a strong clue to a final row.

**The distinction depends heavily on a few shapes.** The reserved first and second samples contained 28 versus 1 G7, 9 versus 0 G6, 123 versus 136 G3, 8 versus 15 G4, 47 versus 25 G5 and 63 versus 94 G2, counting single-form locations. Guessing first from a higher combined count of G7 and G6 gave **31 right, 1 wrong and 65 ties**. Pooling G7 with G3, G6 with G4 and G5 with G2 for training and scoring reduced 74/97 to 54/97. Scoring adjacent pairs above their expected counts after shuffling gave 70/97, or 56/97 with pooling. Keep the distinctions. Neither pooling nor the frequency shifts establish equivalence.

[Check f20r](../../../../analysis/reading-book/index.html?divisions#39). The [reader](../../../../analysis/reading-book/layout/c.tsv#L6) ended entries at rows 4, 8 and 13. On 5–6 the narrower first row wins, with G7a at ink 39005011, x1147–1255 y882–988. On 9–10 the rule fails. The sample on 10 contains G7m at 39010012, x1042–1137 y1297–1376. Row 9 has G7m at its very start, 39009001, outside the sample. This is the single reversal of the simple G7 and G6 rule. These are index assignments and boxes, selected after scoring, with no new visual judgment here. [Locations](../../../../analysis/reading-book/evidence/syntax/reserved-locations.tsv#L10) · [Local TIFF](../../../../images/039_20r_1006112.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006112) · [Source and checksum](../../../../analysis/dictionary/10-review/corpus/sources.csv#L40)

## Which rows belong together?

Take neighbouring entries on the same scan. Keep both opening and both closing samples. Swap just the closings. Each assignment has identical positions, lengths and total form counts across the two entries. A model trained to associate differences between openings with differences between closings chose correctly in **128 of 225** development pairs with one tie. The [prediction](../../../../analysis/reading-book/evidence/syntax/freeze.md) failed on reserve, **17 of 38**, with wins outnumbering losses on only 3 of 12 scans. Simply preferring shared forms gave 20 wins, 15 losses and 3 ties. The learned test also gave 32 wins, 29 losses and 1 tie matching first to second and 12 wins, 12 losses matching second to penultimate.

A special first row followed by a list, several instructions or continuous prose could all produce this result. A scribal convention allowing more raised forms on the first row could do so too. Recognition of openings cannot settle which. A useful next test would ask whether a particular change within an opening predicts a specific change later, consistently beating swaps on new pages after matching the raised forms. See the [earlier opening study](../../../../analysis/blocks/README.md), [linked cups](../../../../analysis/alternation/README.md) and [previous order and echo tests](../../../../analysis/sentences/README.md). This extends those comparisons without claiming priority.

## Reproduce

Run `python3 order.py` and `python3 order.py --reserved` here. [Frozen choices and hashes](../../../../analysis/reading-book/evidence/syntax/freeze.md) · [Code](../../../../analysis/reading-book/evidence/syntax/order.py) · [Shared split](../../../../analysis/reading-book/evidence/design.md) · [Book data](../../../../analysis/reading-book/readings.js). Development leaves the scored scan out of training. Reserve trains only on development. Across the two sets there are 543 and 113 complete candidate entries before length filters. Omit scans 128, 132, 156, 164, 165, 171, 179 and 181 as an overlap precaution. Require consecutive straight rows from the scan start or after a reviewed row end through the next such end. Discard passages interrupted by other orientations, skipped rows, open row ends or inside-row ends. The book keeps the original gaps, aliases, split parts and variant labels. Each unique ink site contributes its tuple of expanded forms once, including expanded G13. Pool variant tags. Open and tentative sites block matches. Edge controls take the first and last three sites separately.

For ordering, take the difference in counts for each feature between two rows. Weight by the sum of training differences divided by 16 plus the sum of squared training differences. Positive totals favour the recorded order. For pairing use the difference between openings and the difference between closings. Multiply each opening difference by each closing difference and sum those products across training cases to get weights. Score the corresponding products in a test case. Identity matching gives weight one only to the same form on both sides. Adjacent comparisons overlap. Ties count half in percentages. Treat scores as descriptive.

| Set | Scores | First and second sample ink | Row order | Pairing |
|---|---|---|---|---|
| Development | [Summary](../../../../analysis/reading-book/evidence/syntax/development-scores.tsv) | [Locations](../../../../analysis/reading-book/evidence/syntax/development-locations.tsv) | [Cases](../../../../analysis/reading-book/evidence/syntax/development-order.tsv) | [Cases](../../../../analysis/reading-book/evidence/syntax/development-matches.tsv) |
| Reserved | [Summary](../../../../analysis/reading-book/evidence/syntax/reserved-scores.tsv) | [Locations](../../../../analysis/reading-book/evidence/syntax/reserved-locations.tsv) | [Cases](../../../../analysis/reading-book/evidence/syntax/reserved-order.tsv) | [Cases](../../../../analysis/reading-book/evidence/syntax/reserved-matches.tsv) |
