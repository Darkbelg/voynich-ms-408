# Would rearranged drawings also fit?

**Yes.** Pooling 287 selected lists supplies a possible name for every drawing at three of 40 vessels. Rearranging the proposed names within comparable drawings usually covers at least three. In the stronger test, one real group fits inside a single list. Roughly one in three rearrangements also gives at least one such inclusion.

## The comparison

I held the 40 group lengths fixed and moved the 223 [drawing records](../../recipe-parallels/formulas/slots.tsv) among their positions. Each record retains both ranked names. A shuffle stays within the same part categories and manuscript stretch, f88–89 or f99–102. These stretches use different [part inventories](../../recipe-parallels/formulas/README.md). The four singletons and unassigned V31 stay outside this main test. The [287 lists with at least two botanical entries](../../recipe-parallels/test/lists.tsv) and the [glosses](../../recipe-parallels/test/terms.tsv) stay fixed. Each group counts once, regardless of how many lists fit. Order within a list is free.

| Either ranked name, original narrow glosses | Actual groups | Mean over 20,000 shuffles | Shuffles at least as high |
|---|---:|---:|---:|
| Each drawing has some name in the pool | 3 | 4.36 | 18,277 (91.4%) |
| Different normalized name per drawing in the pool | 2 | 2.58 | 16,023 (80.1%) |
| Each drawing gets a different entry in one list | 1 | 0.37 | 6,620 (33.1%) |

**Requiring equal botanical counts** leaves zero. Only 29 shuffles in 20,000 produced even one such match. The [earlier inventory check](../../recipe-parallels/test/opportunities.tsv) explains why. Only two lists even have candidates for all their botanical entries anywhere under this rule. This makes the absence of exact matches weak evidence against an ingredient reading.

## Where the assumptions matter

- **V38, [f102r1](../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), #203–204**, x2878–5088, y2053–3538. Both first choices fit. Mandrake and cuckoo-pint are [botanical positions 46 and 24](../coverage/contains.tsv) in the two versions of *Potio Sancti Pauli*, [Green, p. 199](../../figures/fertility/comparison/originals/green.pdf#page=218) ([online](https://ndl.ethernet.edu.et/server/api/core/bitstreams/b73a9967-44d7-4f68-9290-173bd2c90cd4/content#page=218)). That leaves 60 other botanicals. Removing [both alternatives](../../recipe-parallels/salerno/recipes.tsv#L19) removes the only inclusion. With first choices alone, 1,995 shuffles (10.0%) produce at least one inclusion somewhere.
- **V24, [f99v](../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)), #103–108.** Six random positions from 223 would all have pooled support only 3.56% of the time. But 42 of 48 late drawings classified as root alone have support. Drawing six from those 48 gives **42.75%**. Moreover, #105 and #106 both rely solely on [valerian](../coverage/drawings.tsv). This explains why V24 drops out when each name can be used only once.
- **V9, [f89r1](../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)), #30–32.** The third drawing is the only one with that combination of head and root in its stretch. It cannot move in this comparison. The first two can, and their names need separate lists to complete the group.

## How much depends on the shuffle?

For single-list inclusion anywhere among the 40 groups, the rate was 38.5% when all 223 positions could exchange records freely. Including four singleton drawings in the exchange while scoring only the 40 groups gives 33.3% within stretches and part categories, and 20.9% within individual panels and part categories. In that last check V38 can exchange its pair with drawings #201–202. One of the six possible pairs fits. Without the singletons that local test would lock V38 in place.

A separate check holds fixed exactly which positions have any pooled support and shuffles only within those classes, stretches and parts. Only the original three groups can then fit inside one list. At least one did in 2,775 shuffles (13.9%). For V38 alone, 82 of 703 pairs drawn from the 38 covered records in its class fit inside some list. V38 was selected after searching all groups, so the rate for that position alone would overstate how surprising the find is.

**These checks measure sensitivity to the selection.** Nearby drawings may share design conventions, plant proposals can inherit the same assumptions, and historical lists share sources. The shuffles break some of those dependencies. Their rates cannot establish statistical significance, identify either plant or exclude recipes. A better test would use independently supported identities to predict a new group and the corresponding writing before searching the lists.

## Reproduce

Run `python3 -B shuffle.py` here (tested on Python 3.14.4). The [script](shuffle.py) checks the [original input hashes](../../recipe-parallels/test/inputs.tsv), records the [control input hashes](inputs.tsv) and verifies every observed vessel/list inclusion against the [frozen comparisons](../../recipe-parallels/test/comparisons.tsv). It assigns a different botanical position to each drawing using bipartite matching. Matching does not require the organ specified in a recipe to be visible. The recorded parts constrain the shuffle. No new visual readings or external research were used.

[Observed groups](observed.tsv) · [Results and seeds](results.tsv) · [Counts per shuffle outcome](histograms.tsv) · [Exchange classes](strata.tsv) · [Per-group frequencies](per_jar.tsv) · [Originals and checksums](sources.tsv). Per-group exact columns use sampling without replacement for pooled coverage and direct enumeration for single-list inclusion at two-slot groups. The other rates are simulated. The labels lead, both and loose follow the [earlier matching rules](../../recipe-parallels/test/README.md).

