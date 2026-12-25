# Does one word introduce different names?

25 December 2026 · [Initial prediction](plan.md) · [Every neighbour](sites.tsv) · [Counts](counts.tsv) · [Follow-up on edges](edges-plan.md)

**Assume the five captions name the corresponding plants.** The same complete expression never immediately precedes two different names or follows two. That gives us no way to recognise a sixth name by this rule. This is a question about a possible naming formula. It leaves the premise open.

## What surrounds the five names?

Across 22 other indexed occurrences there are 12 eligible preceding groups and nine following ones. Four occurrences have no mapped line, including two isolated zodiac inscriptions. There is no [shared neighbour](matches.tsv) even after pooling variants, or between two copies of the same name. The [sixth-name list](predictions.tsv) therefore has no rows.

| Different names compared | Pairs of eligible positions | Same neighbour | Mean after reassignment | Reassignments with zero |
|---|---:|---:|---:|---:|
| Before | 45 | 0 | 0.261 | 7,695 of 10,000 |
| After | 24 | 0 | 0.056 | 9,460 of 10,000 |
| Before with firm edges | 3 | 0 | 0.002 | 9,979 of 10,000 |
| After with firm edges | 2 | 0 | 0.002 | 9,979 of 10,000 |

Restricting to the five large plants permits only three comparisons before and one after. None has firm edges throughout. For instance, [the group before F224 on f57r](sites.tsv#L10) includes unresolved writing. Immediately before two copies of F101 on scans 189 and 200 there is only one recorded position each, excluded by the length rule. A shorter marker remains possible. Zero matches is common under the controls, so this cannot establish avoidance.

## Some groups recur near line edges

From the [physical row map](../../../../parallel/lines/map.js) and [all positions](edges.tsv), F069 opens f33v row 8, f58r row 18 and f85r row 14. It is seventh of nine on f101v1 row 1. F058 ends the first segment on f39v row 12, but the row continues with three more groups. The group ends whole rows on f79v and twice on f107r. F101 ends rows on f40v, f79v and f82r and occupies internal positions in all four starred examples. F081 ends f44v row 7. F224 is internal on f57r row 6.

Do these positions tell us where to look for names? A [comparison across all 581 groups](edge-counts.tsv) shows that the outside occurrences do often return to the same edge. However, the comparison changes greatly once the first or last sign is held fixed.

| Position on the plant panel | Outside occurrences | At the same edge | Mean with length held fixed | Mean also matching outer sign |
|---|---:|---:|---:|---:|
| First on physical row | 251 | 99 | 51.78 | 97.39 |
| Last on physical row | 157 | 58 | 40.24 | 55.29 |
| First, firm edges at both sites | 35 | 23 | 20.68 | 23.20 |
| Last, firm edges at both sites | 18 | 5 | 4.00 | 4.50 |

Omitting the five groups that prompted this check gives 97 starts against 95.39 with the first sign held fixed and 56 ends against 52.96 with the last fixed. Weighting each origin equally gives the same direction. Using segment ends including internal breaks gives 73 against 68.28, falling to five against 4.50 with firm edges.

**The control has a limitation.** Matching the outer sign among the 581 leaves only 21 first and 26 last predictions that could change. [Expanding the pool](expanded.tsv) after seeing this, to all comparable groups at those destinations, lets 105 and 81 change respectively. Here 99 starts compare with 82.26 and 58 ends with 39.99. This broader pool also admits ordinary groups that lack the original selection for a single plant panel. A residual preference for edges is possible. Neither comparison singles out a plant name. A useful next test would require a particular neighbour that repeatedly goes with independently recognised plants in comparable line positions.

## Scope and reproduction

Run `python3 -B analysis/rescan/distinct/names/context/edges.py` from the root. This also runs [check.py](check.py). [Input checksums](inputs.tsv) give repository paths. [The shared projection](../../../shared/inventory.cjs) uses the [visual book](../../../../parallel/inventory.cjs). Both scripts check current runs, key, held readings, parts and locations. Keep G13 whole with slant counts and count joined positions once. The seed definition pools variants as in the [original trace](../../trace/README.md). Exact neighbours preserve variant, return and contact. Possible spaces remain eligible. Firm means unmodified clear gaps or segment boundaries on both sides. Physical lines follow the current book. See [ink numbers and boxes](../../trace/occurrences.tsv) and the [ordinary photograph register](../../../shared/sources.tsv). This comparison uses the assignments and adds no fresh readings.

* Neighbours are immediate runs of at least two comparable positions on the same row, segment and panel. The seed itself must also be comparable. Never skip an open group. Shuffle eligible neighbours on the same side within scan, initial or medial or final position, and joint edge certainty, sampling without replacement with seed 4082512. The two sides are scored separately.
* [Edge comparison](edges.py) takes the first indexed whole-plant example per group, then each occurrence outside those panels with at least two runs on each mapped row. Include unreadable writing in the row order. Exchange outside positions on their own scan and panel at fixed length and edge certainty, then also match the outer form and slant count. For each stratum the overlap has the distribution for drawing positions without replacement. Combine counts across strata. The equal-weight columns sum each origin's fraction of hits. These are exploratory controls, with repeated occurrences and shared scans. They are not independent replications.
* [Earlier comparisons of neighbouring runs](../../../../reference-plan/second/fresh/README.md) asked about spelling alternatives. [L3, L6, H8, H9 and S11](../../../../../HYPOTHESES.md#ranked-assumptions) concern naming, pictures or passage co-occurrence. [F113](../../../../translation/labels/README.md#L7) already illustrates that repeats at line ends alone can be misleading.
