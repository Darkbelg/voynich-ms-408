# Can the final curl supply a sixth plant name?

25 December 2026 · [Rule fixed before counting](plan.md) · [D115 and premise P7](../../../../../HYPOTHESES.md)

**Seven captions each point to one large plant when a final G75 is added or removed. None points to one of the five large pictures previously favoured for that caption.** This leaves the five stipulated pairs intact. It gives no reason to translate another caption, assign the curl a meaning or infer that the pictures are unrelated.

## The seven predictions

[All 82 other single-run captions](predictions.tsv) had a clear primary placement and a fully comparable indexed reading. Four gave a longer complete counterpart and fifteen a shorter one somewhere on the 129 plant panels. Twelve of these nineteen led to multiple panels. The remaining seven follow. The unchanged column counts other panels containing the entire original inscription.

| Caption | Final G75 | Only panel | Earlier first picture | Unchanged | Same details and firm edges |
|---|---|---|---|---:|---|
| F095 | drop | f13v | f18v | 4 | no |
| F133 | add | f27v | f13v | 4 | yes |
| F138 | drop | f27v | f47r | 3 | yes |
| F141 | add | f28v | f18r (weak) | 10 | no |
| F177 | add | f22r | f2v | 42 | no |
| F190 | drop | f96v | f49r | 0 | yes |
| F193 | drop | f8v | f18r | 0 | no |

**F190 is the cleanest textual lead.** On [f101v](../../../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), use the inscription beside the upper right blade, 180105001–006 at (2594,331)–(2755,433). Its first five indexed positions match a complete run on [f96v](../../../../../images/174_96v_1006245.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006245)), 174012001–005 at (548,1218)–(732,1286). This correspondence was already listed in the [one-edit archive](../../../../translation/labels/one-edit.tsv#L25032). The earlier [picture choices](../../../../visualize-roots/top-five.tsv) favoured f42v, f25r, f7v, f27r and f1v. A convincing independent identification of the same plant or part on f96v would change the case for this pairing.

**A tempting near miss is F234.** Dropping the last position of 182101001–006 reaches f43v, fourth among the earlier picture choices. Yet [both f43v and f57r](sites.tsv#L257) have complete counterparts with the same details and firm boundaries. The unchanged form already reaches eight panels including f43v. Even the caption's [possible association with the vessel](../../../../vessel-comparison/labels/plant-words.md#L32) remains open. Choosing only f43v after inspecting the picture list would discard the competing page.

## Why two different captions reach f27v

An exploratory observation after the count merits a separate check. Within [V29](../../../../translation/vessels/vessels.tsv), the two captions on [f100v](../../../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)) point to two passages in the same order on [f27v](../../../../../images/054_27v_1006127.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006127)). [Ink numbers and boxes](sites.tsv#L251) locate both pairs.

* F133, 178103001–005 at (2070,617)–(2236,706), gains the ending at 54001025–030, (2045,469)–(2253,614). This longer example was [already indexed](../../../../translation/labels/one-edit.tsv#L22139).
* F138, 178108001–004 at (2312,1312)–(2468,1389), loses the ending at 54012001–003, (1749,1013)–(1882,1069). The shorter example falls below the earlier four-position minimum.

The changes go in opposite directions and both captions have several unchanged rivals. The prior [f27r proposal](../../../../translation/crowns/README.md#L93) concerns the other side of the leaf. The earlier main lists include f27v for two different drawings in V29, F136 in fourth place and F141 in third. Of the [21 pairs](pairs.tsv) among the seven predictions, four share a vessel band, including three of the twelve with opposite changes. This uses the widest recorded vessel groupings, both uncertain. Three of the seven predictions come from V29 and two from V34. The grouping was noticed after inspection. It cannot certify two plant names or establish that a shared subject explains the overlap.

## Checks and replication

* Of 69 captions with an earlier strong or partial first picture, six predicted one panel. Zero matched. Of 63 with earlier main-part lists, seven predicted one panel. Zero matched. [Rotating the picture assignments](shifts.tsv) across each eligible set in register order also yielded zero in 62 of 68 and 42 of 62 shifts respectively. A miss is common with this little coverage. The picture judgments may also be wrong.
* [Totals](totals.tsv) distinguish pooling from requiring all recorded details, firm edges, or both. Requiring both leaves the three marked above and promotes four others by filtering their rivals. None of these predictions hits either picture test. [Other endings](other-hits.tsv) give sole targets too. G54 and G64 give four each. No other ending gives a picture hit in the pooled single-run comparison. [Scores](scores.tsv) include ending frequencies. G75 has 3,814 occurrences in final position among comparable plant runs of at least two positions.
* Of 14 multi-run captions only F098 produced any matches, on three panels. Of the five held aside only F081 reached any panel after the change, four panels altogether. Neither gives a sole target.
* Run `python3 -B analysis/rescan/distinct/retry/curl/check.py` from the repository root. [Code](check.py) uses the [shared inventory](../../../shared/inventory.cjs), checks locations, aliases, split parts, held cases and [current runs](../../../../dictionary/10-review/visual/symbols/current/words.tsv), counts joined locations once and keeps G13 whole with its slant count. Details preserve variant, return and contact. Firm edges require clear or start before and clear or end after each run. Multi-run targets must be consecutive in a segment on one panel with at most 150 px of intervening horizontal box distance. The unchanged comparison always retains all pooled rivals. [Inputs and checksums](inputs.tsv) · [All G75 sites](sites.tsv) · [Photograph provenance](../../../../dictionary/10-review/corpus/sources.csv).
* This is a check of the visual book's current assignments. It adds no independent visual reading and assumes no fixed meaning for a nearby inscription. See the [placement cautions](../../../../session-audit/README.md#L10) and [earlier plant studies](../../../../plant-precedents/README.md).
