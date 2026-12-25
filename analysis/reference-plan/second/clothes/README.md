# Does one mark identify a clothed figure?

24 December 2026 · [All 31 positions](positions.tsv) · [Gemini candidates](candidates.tsv) · [Rotations](rotations.tsv) · [Pale bull](bull.tsv)

**The strongest Gemini rule misses every agreed clothed figure on the pale bull.** I would drop this route to a reading of dress or social role. This is a comparison of existing book assignments. It does not settle whether the writing refers to people, stars or intervals.

The [two drawing readers](../../review/readers.md#drawing-checks) put the four clothed figures at heads 9–12 in the middle ring of f72r2. The earlier [masked clothing scores](../../../grounding/dial/consensus.tsv) agree. I paired a figure with the writing immediately after it clockwise, following the [open ends of three rows](../../../grounding/dial/README.md#which-figure-owns-each-inscription). The first head is near noon. This convention fixes a side for testing without claiming a reading direction.

* All 15 recorded intervals begin with G87. A final G75 occurs at clothed heads 10 and 11 and at five others, 2, 4, 5, 6 and 15. Position 9 has an unresolved final mark. At 12 the [interval is blank](../../../grounding/dial/README.md#L47).
* G63 fourth from the opening scores best. The book records it at clothed heads 9 and 11 and at unclothed head 15. The fourth mark at 10 is unresolved. Even if both unknown answers favoured the rule, **15 would remain a counterexample**. Two [earlier](../../../grounding/zodiac-ending/yale-a.md#L31) [readers](../../../grounding/zodiac-ending/yale-b.md#L29) found the open hook and projecting foot at 130109004.
* Moving the four consecutive positions to each of 16 starts and repeating the entire search gives **10 of 16** scores at least as good as the actual placement, including the actual start. These overlapping rotations are a check on selecting a rule after seeing the ring.
* I applied that exact rule, without flipping its interpretation or moving the offset, to the only other mixed rings with [two independent masked scores](../../../grounding/dial/README.md#L57) on this spread. On pale bull f71v, it selects **0 of 11** dressed heads and **2 of 3** bare heads, with the third unscorable. One more outer figure has uncertain clothing. Outer 4 has only three full groups, so no fourth mark. Even removing it leaves 0 of 10 dressed heads. The two rings belong to one wheel on the same scan. They offer a comparison beyond Gemini, not independent evidence from another manuscript or a fresh leaf.

| Position | Book location | Original x and y bounds | Outcome |
|---|---|---|---|
| Gemini middle 9 | 130104004 | 4693–4739, 1984–2034 | G63, dressed. The next position 130104005 is open |
| Gemini middle 10 | 130105004 | 4563–4595, 1853–1885 | Unresolved, dressed |
| Gemini middle 11 | 130106004 | 4459–4502, 1689–1722 | G63, dressed |
| Gemini middle 12 | No writing assigned | Head near 4382, 1634 | Blank, dressed |
| Gemini middle 15 | 130109004 | 4584–4630, 877–921 | G63, bare |
| Pale bull inner 3 | 130029004 | 1265–1301, 1818–1866 | G63, bare |
| Pale bull outer 5 | 130014004 | 1702–1753, 2129–2182 | G63, bare |

## Scope and reproduction

A marker matching dressed figures alone and working on a second series would favour a dress distinction. Ordinary placement or shared openings could fit occasional hits. For each of 59 observed combinations of one group, offset and end, a match predicts clothing. The score gives three points per correct clothed head and one per correct other head, allowing 12 points for each class. Unknowns earn no credit either way. An open sign blocks offsets at or beyond it from the tested end. A complete shorter caption lacks the marker. The score is a comparison device, not a probability. The best actual score is 17 of 24. [All winning rules by rotation](rotations.tsv) retain ties.

Run `python3 -B analysis/reference-plan/second/clothes/check.py` from the repository root. [Code](check.py) uses the [current inventory](../../../parallel/inventory.cjs) on scan 130 only, cross-checks the [current tables](../../../dictionary/10-review/visual/symbols/current/) and uses [existing placements](../../../grounding/zodiac130/spaces.tsv#L41). Count joined positions once, retain any split parts, pool variants by group, keep G13 whole, and count across working spaces within the interval. No visual assignments changed.

The [audit](../../../session-audit/context.md#L31) and [earlier tests](../../../grounding/dial/traits.tsv#L2) cover dress, relative shape frequencies and excess length. The earlier [study by Bouchard, Test B](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-11-zodiaque-anneaux/RAPPORT.md#L23) used transcription-derived comparisons on other mixed diagrams. Its verified local text is in [the archived repository](../../../bouchard-overlap/source.tar.gz), member ending in `research/2026-12-11-zodiaque-anneaux/RAPPORT.md`, lines 23 onward. [Source record and checksum](../../../bouchard-overlap/sources.csv) · [Earlier review](../../../grounding/dial/previous.md#L19). Here the question concerns fixed positions counted in the visual book. No novelty is claimed.

[Local scan 130](../../../../images/130_71v_and_72r_1006203.tif) · [Yale 1006203](https://collections.library.yale.edu/download/tiff/1006203) · [Original source record](../../review/sources.tsv#L10).
