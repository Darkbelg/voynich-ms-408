# Do the two spellings have the same neighbours elsewhere?

24 December 2026 · [D55](../../../../HYPOTHESES.md#ranked-assumptions) · [Test plan](plan.md) · [Earlier selection](../../review/README.md#what-survived-away-from-the-wheel) · [Counts](summary.tsv)

**No matching contexts in the new samples.** I would keep the f43v and f23v comparison as evidence about how the marks look. I would not treat the two passages as interchangeable or use one to expand the other.

| New pages only | Horizontal runs | Split occurrences | Joined occurrences | Comparisons across scans | Both outside neighbours available | Both matched |
|---|---:|---:|---:|---:|---:|---:|
| Plants | 1,468 | 0 | 19 | 0 | 0 | — |
| Pools | 6,853 | 4 | 44 | 24 | 9 | 0 |

Only **three split locations** supplied those nine comparisons, each compared with three joined counterparts. Every split location had a possible break at one or more edges. Restricting to firm divisions left no fresh comparison. Among the 24 pool comparisons, none of 12 comparable preceding runs or 18 comparable following runs matched. This includes sites missing the opposite neighbour. The samples give too few independent chances to weigh against occasional shorthand.

## The f43v and f23v family

[Family 15](families.tsv#L16) is the family that motivated this check. On [f79v, line 33](../../../parallel/index.html#144/0/144033025), 144033025–031, x1813–2085 y2392–2494, the book records a split. The preceding run begins at 144033021 and the next at 144033032. On [f82v, line 12](../../../parallel/index.html#150/0/150012021), 150012021–026, x1766–1974 y1255–1338, the joined candidate lies between runs beginning at 150012018 and 150012027. Neither surrounding run matches. Both targets have possible boundaries. [The other two comparisons with both neighbours](comparisons.tsv#L10) use f79r 143026012 and f82v 150029011 against that same f79v split.

The family also occurs in the book as one run on [f79v, line 2](../../../parallel/index.html#144/0/144002008), 144002008–013, x1340–1542 y411–499. The comparison with line 33 is excluded by the different-scan rule. The other split candidate at [f80v, line 26](../../../parallel/index.html#146/0/146026001), 146026001–007, begins a segment without a preceding run. None of these indexed locations establishes which tall tip is actually visible. The book leaves it unspecified in this family.

## Comparison with the earlier sample

Comparing a new occurrence with an opposite form from the original sample, 11 of 20 plant combinations and 29 of 78 pool combinations have both outside neighbours. Neither side gave a match even considered separately. Only three of the 40 complete comparisons have firm target divisions throughout. All reuse the f27r split beginning at 53012010. Their new counterparts begin at 174011006, 137046028 and 145031026. This family includes the [earlier failed f53v comparison](../../review/readers.md#early-pages). Count the cups in the photographs before interpreting any of them. These comparisons reuse sites and are secondary checks.

## Reproduction and limits

Run `python3 -B analysis/reference-plan/second/fresh/check.py` from the repository root. [Code](check.py) · [Family keys](families.tsv) · [All locations](locations.tsv) · [Original boxes, aliases and parts on the new pages](details.tsv) · [Every eligible comparison](comparisons.tsv).

I froze the 20 families in first-occurrence order in [sites.tsv](../../review/sites.tsv) where split_inner is 1 and joined_inner is 0. The earlier broad selection pooled variants. Each new occurrence must now agree with an observed form in all recorded group, variant, slant, return-tip and contact fields. The split and joined occurrences must also agree with each other after removing only the first terminal G75 and the division. Families 2 and 12 lack a pair passing this stricter rule even on the earlier pages. A missing detail matches only another missing detail. This is a match of records, never proof that two handwritten forms are identical.

The [visual book inventory](../../../parallel/inventory.cjs) supplies positions and physical lines. I checked them against the [current tables](../../../dictionary/10-review/visual/symbols/current/) and excluded outside locations and noncomparable runs. Each joined location counts once, split parts stay separate, and G13 stays whole. I used scans 4–113 to reconstruct the earlier selection, 117, 118, 120, 159, 160 and 165–174 for the other plants and 135–154 for pools. Immediate neighbours cannot cross a segment, physical line or unusable run. Firm targets have no possible breaks on either edge of any target run. The two samples were evaluated separately. The locations are index leads only. This check made no fresh image readings.
