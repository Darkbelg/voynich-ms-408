# Does one drawing get one stock entry?

22 December 2026 · [Compare the bands](../index.html#bands) · [Reader A](../readers/a.md) · [Reader B](../readers/b.md) · [Positions and bounding boxes](bands.tsv) · [Code](check.py)

**I would start by reading the longer writing as a block associated with a vessel.** Each upper band on f99 has four rows no matter how many plants it contains. The one-plant bands have room for as much writing as a whole group. A short inscription among the stems could still refer to one drawing.

## A prediction from Marseille

The [earlier count](../../recipe-parallels/reader-b/README.md) already suggested a simpler list beside a single drawing. The [Roux inventory](../stock/entries.tsv) gives a more specific comparison. Its first word after any marginal mark is *Plus* in 553 of 558 indexed entries. There are also three variant openings *Plu* or *Plua*, one *Per* and the initial *Premierament*. On [3v, lines 9–18](../transcriptions.txt#L172) each of ten items occupies a row, with the item mark repeated at left and quantities aligned to the right. [Photograph](../originals/3v.jpg) · [Archive](https://dam.dalme.org/loris/28753/full/full/0/default.jpg). The clerical purpose of this inventory could itself explain that regularity.

For I20, ask whether the **longer writing** gives as many similarly marked records as there are pictured plants. Separate rows, repeated item markers or aligned quantity fields would support that reading. A continuous paragraph could still give a list, so check repetitions even across the proposed word spaces. For I2 versus I3 an instruction using the result of a previous step would help, but rejecting a rigid list cannot itself supply that instruction.

## What occupies the space?

| Folio | Vessel order | Separate drawings | Positions in longer writing | Indexed runs |
|---|---|---|---|---|
| [f99r](../../../images/175_99r_1006246.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006246) | V19–22 | 12 / 7 / 7 / 1 | 153 / 162 / 170 / 179 | 42 / 37 / 42 / 43 |
| [f99v](../../../images/176_99v_1006247.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006247) | V23–26 | 8 / 6 / 5 / 1 | 147 / 169 / 161 / 206 | 36 / 37 / 37 / 46 |
| [f100r](../../../images/177_100r_1006248.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006248) | V27–28 | 11 / 5 | 175 / 242 | 36 / 56 |

The two independent readers used the illustrated guide and full Yale photographs before earlier reports. Both see four left-hand rows under each of the top three bands on both faces. Neither found columns dividing up the longer writing by drawing. A hole near x1730–1830 y675–850 interrupts f99v. Farther down the green stem near x1720 divides the final field. A treats the break as a possible column division. B stresses how closely the writing follows the stem. Both leave reading order open. These are observations of the same sheet, counted once.

**Boundary checks.** On [f99r, first line below the long root](../../reading-book/index.html#175/175013001/0), remove the short row and V22 still has 168 positions. On [f99v, final band](../../reading-book/index.html#176/176033001/0) omitting the isolated lower-right group leaves 197. Omitting all writing to the right of the stem leaves 152, close to the 147 under eight drawings. Both counts include the open horizontal link at 176033001 once. [Alternative counts](edges.tsv). I include the possible detached ending of V25 in the table. Removing it cannot explain the contrast between V19 and V22.

**A further check on f100r.** I inspected the next face separately. The two tiers of five and six drawings near V27 have a shared block of four lines at x304–2185 y1269–1667. Five drawings near V28 have six lines at x336–2244 y2298–2841. V28 has much more free space below. If only the first tier belongs to V27, both groups have five drawings and still differ by 67 positions. [Alternative groups](../../translation/vessels/vessels.tsv#L28). A fixed page design, variable amounts of commentary or several ingredients derived from one plant would all loosen the connection between drawing count and length.

## Could an item marker survive without visible rows?

At [V19, x430–2370 y765–1152](../../reading-book/index.html#175/175001001/0) the most frequent complete indexed run occurs **three times**. Allow every starting position, even inside a run. The most frequent three consecutive groups occur **six times**. This remains six if every line is continued into the next in index order. An invariant longer marker must repeat its first three groups just as often. Twelve drawings would require eleven copies even if the first entry had a special opening. Counting only the [nine upper drawings](../../recipe-parallels/reader-b/tiers.tsv#L21) still requires eight. The gap cannot be explained by open assignments in this block, which has none. Lost ink or a different division of signs remains possible.

**The strongest counterexample is a short marker.** Two pairs could occur often enough across all six multi-plant blocks on f99 if we allow every doubtful window to help. The pair starting at [175001003](../../reading-book/index.html#175/175001003/0) occurs 12 times beside the 12 drawings and 11 times beside the 11 on f100r. But it occurs eight times beside just one drawing at V22 and 17 times beside five at V28. The other pair occurs 33 times in the one-plant V26 block. [All counts](short.tsv). Either could have another use. Frequency cannot isolate its proposed occurrences as item markers. One group, abbreviation, changing word forms, items in the captions or a different grouping of plants remain possible.

## Audit

Run `python3 analysis/shop-inventory/bands/check.py` from the repository root. The [Yale source register](../../dictionary/10-review/corpus/sources.csv#L176) records the colour images and checksums. The [shared inventory](../../parallel/inventory.cjs) supplies all positions. The script checks them against the current [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [open readings](../../dictionary/10-review/visual/symbols/current/held.tsv). Count joins once and retain split parts. Counts in the table take G13 whole, including open positions in text length. The alternative expands G13. Pool variants for the repetition test to favour matches. Original assignments are preserved. Positions are neither letters nor words.

[Windows](windows.tsv) allows overlaps within each indexed segment, including across run boundaries. The upper bounds generously add all windows touching an open or tentative position, then up to width minus one at each join. The exact V19 check across breaks is printed separately. [Shared candidates](shared.tsv) require at least one fewer copy than drawings in each multi-plant band of f99, allowing uncertain windows but excluding segment joins. The alternate uses nine drawings at V19 and six at V21. [Short pairs](short.tsv) reports only observed counts for those candidates. No line order is imposed across the divided bottom of f99v. This exploratory comparison does not certify grammatical divisions, a specific quantity, or the absence of a list anywhere else.
