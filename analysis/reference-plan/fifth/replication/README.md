# Will three counts on another wheel predict the fourth?

24 December 2026 UTC · [Selection before scoring](plan.md) · [Code](check.py) · [Sites and source coordinates](sites.tsv) · [Quarter turns and neighbours](tests.tsv) · [Counts](summaries.tsv) · [Yale photographs and checksums](sources.tsv)

**The nearest second example gives zero, one, two, then two again.** The [f68v2 proposal](../clock/README.md) would be useful for reading if it let us predict which of four stations a group identifies. In this separate test I kept out the whole of scan 124. Nothing supported assigning a numeral or a quarter to a given string of cups.

## The attempted prediction

On [f69v](../../../../images/126_69v_and_70r_1006199.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006199)), start at the upper-right spoke numbered 3 in the [earlier register](../../../translation/count/circle.tsv). Jump seven of the 28 positions each time. This starting point was picked after looking at all seven possible sets. The progression would put **three** immediately consecutive unbarred cups after the paired shafts on spoke 24.

| Spoke | Ink | Original rectangle | Immediate cups in the book |
|---|---|---|---|
| 3 | 126053001–005 | 2028 1022 2127 1162 | 0 |
| 10 | 126060001–005 | 2365 1807 2514 1903 | 1 |
| 17 | 126067001–007 | 1760 2257 1853 2457 | 2 |
| 24 | 126074001–008 | 1195 1504 1430 1593 | 2 |

All four start with a ring and paired shafts in the working book. [An earlier check](../../../translation/left-b/README.md#L11) found a free left point on spoke 3 and a loop on the next spoke, both blank in the tip field. Treat a repeated opening with unspecified tips cautiously. Another four consecutive spokes, 4–7, give the same zero, one, two, two. Spoke 22, 126072001–007, x1176–1392 y1805–1894, includes two low bodies under a bar and an extra cup. Under the original rule this counts as zero immediate **unbarred** cups. Ink 126072004 is an alias of 003. Moving to that spoke and counting the barred cups too would change both location and rule.

## How many independent tests were possible?

Across **95 selected positions** in 11 series, 51 had a readable count after paired shafts in second position. Of those, 24 had zero, 17 one and 10 two. None had three. Of twenty sets separated by a quarter of the indexed places, only four gave four counts. On [f67r1](../../../../images/121_67r_1006194.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006194)), segments 51, 54, 57, 60 give 0, 1, 1, 1. The three evaluable sets on f69v give 0, 1, 2, 2 and 2, 0, 0, 2 and 2, 1, 1, 0. The remaining sets, including the [f57v](../../../../images/114_57v_1006187.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006187)) inner diagonals, are missing an eligible pair of shafts in at least one place. They give no test of order. Adjacent groups and their filtered versions are overlapping comparisons on these same sites. Even permitting the first paired shafts anywhere in each inscription gives no three-cup example among 61 countable positions. **There was no independent quartet containing all four values to test their order.** A limited convention on f68v2 remains open.

The [f57v and f67r account](../../../dictionary/09-structures/rings/report.md) supplied the distinction between diagonal and circumferential writing. The earlier [tests of star counts](../../../translation/count/stars.md) and [the f111r descending series](../../../translation/mixture/cups.md) compare other predictions. In the latter two whole groups intervene between three and two. The [earlier f69v tests](../../../translation/count/README.md#L31) considered colour, length and calendar position of specific labels. The present comparison measures a possible recurring ordinal across layouts, independently of any assigned date or object name. It does not settle [W1–W4 or N1–N5](../../../../HYPOTHESES.md#ranked-assumptions). A separate wheel with all four equally spaced, recognizable expressions bearing the four counts in order, and a known starting point, would justify another reading attempt.

Run `python3 -B analysis/reference-plan/fifth/replication/check.py` from the root. The study uses shared inventory positions, whole G13, aliases once and separately indexed parts. The inscription is the indexed segment, including inner gaps. An open or tentative position interrupting the count disqualifies it. A noncup immediately after G3, or G3 at the end, scores zero. No G3 is missing data, shown as a dash in the summary. The earlier reports supply the photographic observations. No new visual decisions here.
