# Does the second group tell someone to bathe?

24 December 2026 · [Plan](plan.md) · [Counts](summary.tsv) · [By scan](pages.tsv) · [All locations](sites.tsv)

**I would leave it untranslated.** The four working positions after the division in [D60](../../third/README.md) occur at 149001025–028 on [f82r](../../../../images/149_82r_1006222.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006222)) and 181014007–010 on [f102v2](../../../../images/181_102v_part_1006252.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006252)). Could the first group vary with the material and the second give a common instruction to bathe in it? That reading would let us follow a preparation into its use. A common expression with no specific link to immersion fits better than the proposed scene prediction.

## A historical instruction that could travel

In *Le livre des simples medecines*, [§530, lines 5697–5703](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L5697), the patient is given water in which galls have been boiled, then bathed from the navel down. [§568, lines 5984–87](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L5984) specifies juniper boiled in rainwater and bathing up to the navel. The next recipe uses wine by mouth. Both bathing directions mention the navel, but the ingredient, wording and intervening actions vary. This comparison licenses a test of the action. It gives no identification of either ingredient in the drawings.

Paul Dorveaux, ed. (1913), Paris, Bibliothèque Sainte-Geneviève 3113. I used the local OCR, [original](https://archive.org/download/BIUSante_pharma_032591/BIUSante_pharma_032591_djvu.txt). [Edition](../../../claim-review/sources/names-a02/BIUSante_pharma_032591.pdf) · [Internet Archive](https://archive.org/download/BIUSante_pharma_032591/BIUSante_pharma_032591.pdf) · [retrieval dates and verified hashes](../../../claim-review/sources/SOURCES-a-02.tsv#L2). OCR can misread individual letters.

## What should distinguish it from a common expression?

If this instruction regularly marks immersion, I predicted higher frequencies beside broad pools than beside individual figures, and higher than in late starred writing. The [scene groups](../../../translation/baths/prediction.md) predate the comparison. The [previous candidate selection](../../../translation/baths/selection.tsv#L103) had already placed these four 102nd for bath, with a negative early contrast. I found that row after calculating the rates. The early result counts once. The second sample comes from the same manuscript and the earlier [bath study](../../../translation/baths/README.md) selected a different group for its main transfer test. This is a new application of a previous comparison to D60, with no claim of untouched material.

| Earlier division of pages | Whole runs matching | Pages with a hit | Mean per 1,000, equal page weights |
|---|---:|---:|---:|
| First broad pools | 4 / 1,333 | 3 / 4 | 3.09 |
| First individual figures | 14 / 1,716 | 5 / 5 | 8.11 |
| Second broad pools | 3 / 1,106 | 3 / 4 | 3.06 |
| Second individual figures | 15 / 1,696 | 5 / 5 | 8.09 |
| Late starred writing | 70 / 10,496 | 22 / 23 | 6.76 |

The clearest counterexample is [f84r](../../../../images/153_84r_1006226.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)). Despite [the earlier judgment of communal bathing](../../../figures/observations.md#communal-bathing-and-fertility), none of its 341 eligible prose runs matches. At firm boundaries only, the second comparison turns positive, driven by one hit in just 12 eligible runs on [f81v](../../../translation/baths/148.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006221)), 148022013–016 x1415–1548 y1712–1759. Scan 154 supplies no firm runs. Individual scenes could also show immersion. The result weighs against using the four to pick out broad pools. It cannot settle an occasional meaning or identify shorthand.

The four paired bath-plant pages supplied one match versus none on controls, [f57r 113003022–025](../../../dictionary/10-review/visual/symbols/current/words.tsv#L10551), x1141–1277 y384–445 ([partial detail](../../../translation/baths/113.png), [Yale](https://collections.library.yale.edu/download/tiff/1006186)). The local crop begins at x1160 and the full TIFF was absent in this checkout when checked. The earlier disputed water candidate ends the preceding line at 113002036–038. Five runs intervene, two with [open readings](../../../dictionary/10-review/visual/symbols/current/held.tsv#L1166). As a follow-up, allowing at most five intervening certain runs and one row break, that candidate comes before the four 4 times in the figures and after them 9 times, 0 versus 1 in ingredients. On f82r itself it follows at 149001031–033. [All pairs](near.tsv) · [Counts](totals.tsv). The f57r lead cannot pass that check because of its two unresolved positions. These overlapping windows provide no independent support.

## Reproduce

Run `python3 -B analysis/reference-plan/fourth/meaning/test.py` from the project root. [Code](test.py) uses the [shared book export](../../../translation/corpus.py), G13 whole, joins once, parts retained, variants pooled and recorded, and excludes uncertain runs and caption rows. Firm means neither indexed edge says possible. Empty denominators are omitted from means. The follow-up also drops the plant side of 164 and excludes lines with ingredient captions. [Yale register](../../../translation/baths/scans.tsv) · [source records for the two D60 sites](../../third/sources.tsv). I used existing registrations without making any visual judgments.

The [failed prediction of the short form before the same neighbour](../../third/counter/windows.tsv) still stands. A reason to reopen would be an independently identified preparation with a specific subsequent action, for example paired exit instructions in contexts that also show a change of state. These counts give no expansion for D33 or D65.
