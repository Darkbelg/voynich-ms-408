# Two pages, one side of a sheet

**The book supports the parallel after pooling G3 tips. I would not infer the names of two liquids or a direction of flow.** The two successes occupy the same side of one bifolium. The search compares page inventories, so the two captions need never be neighbours or even label the same kind of thing.

On [f77r](../../../images/139_77r_1006212.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006212), compare 139003 and 139005 with 139011015–025. On [f82v](../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223), captions 150102 and 150108 are at y217–284 and y2709–2777. The adjacent prose match at 150004025–035 needs G3a at 150004027 treated like plain G3. With catalogue variants distinguished, 150002001–016 works with one group between. Plain G3 leaves the tip unresolved. Both [groupings](versions.tsv) agree. This checks the recorded readings only.

## Exact checks after selection

I reproduced the [candidate sets](../outlets/comparisons.tsv) and all eight observed counts in [matched.tsv](../outlets/matched.tsv) using [current readings](../../reading-book/readings.js) and the [earlier caption locations](../../grounding/results/captions.tsv). The [plan](../outlets/parallel.md) already knew the opening lines. These are exploratory rates for **any** repeated ordered pair after adding G1 to both adjacent groups.

| Caption sets exchanged | All lines | First four lines |
|---|---:|---:|
| Twenty separate pages | 6.32% | 0.53% |
| Only ten pages with at least two eligible captions | 17.78% | 2.22% |
| Five intact bifolia, positions preserved | 20% | 20% |
| Five intact bifolia, sides may swap | 15% | 10% |

[Exact enumeration](permutations.tsv) keeps entire caption lists together and omits irrelevant permutations of unused units. The single-pair 1/190 calculation assumes twenty interchangeable pages. [Only three sides](sides.tsv) allow a pair on both pages. The one-cup caption occurs on two paired sides and the shorter crossing caption on just one of them. Only the focal sheet allows two eligible captions on **all four** pages. Holding that layout fixed leaves no alternative sheet for this observation.

A more favourable [order check](order.tsv) fixes each page's caption and prose counts, shuffling only complete eligible G1 groups among their own slots. The focal order occurs on both pages in 1.26% of such shuffles. The expected number across six possible orders is 0.064. This destroys local phrase structure and assumes independent pages. It supports checking the order further.

## Closest control

The only other side sharing two eligible captions has **five** shared ordered prose pairs. On [f75v](../../../images/136_75v_1006209.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006209) and [f84r](../../../images/153_84r_1006226.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006226), both pages carry the one-cup caption and the crossing extended by G75. Both texts instead put **two cups** before the shorter crossing, with G1 on each group, at 136064001–012 and 153025001–012. Neither caption is reproduced exactly there. [Earlier comparison](../../shelf-study/formula/README.md) found a different long repeat on this side.

On [f78r](../../../images/141_78r_1006214.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006214), neither caption is recorded. With tips pooled the prefixed pair occurs one group apart in both orders, 141003018–030 and 141007001–016. The unprefixed pair is adjacent at 141011018–026. A new test should predict the caption referents and their order on a separate sheet before opening its prose.

[Bouchard](../../bouchard-overlap/originals/research/2026-11-18-baigneuses-et-conduits/corpus/RAPPORT.md) · [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-baigneuses-et-conduits/corpus/RAPPORT.md#L5) already contrasted the editorial figure and equipment assignments on this bifolium using inherited transcriptions. See also the [G1 comparison](../../reading-book/evidence/leadone/README.md) and [other crossing contexts](../../grounding/README.md).

Run `python3 -B analysis/translation/pose-audit/audit.py` from the root. [Code](audit.py) · [Ink and boxes](evidence.tsv) · [Counts](pages.tsv) · [All page pairs](pairs.tsv) · [Shared prose](common.tsv) · [Yale sources](sources.tsv) · [Prior source](precedent.tsv). G13 stays whole. No new visual readings.
