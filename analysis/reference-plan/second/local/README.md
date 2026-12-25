# How often do the two f43v pieces meet?

24 December 2026 · [Photographs and independent readings](../../review/readers.md#early-pages) · [Yale image records and checksums](../../review/sources.tsv) · [Earlier selection](../../review/README.md#what-survived-away-from-the-wheel) · [D54 and D55](../../../../HYPOTHESES.md#ranked-assumptions)

**Only f43v supplies the proposed pair in that order.** The individual pieces occur on dozens of pages. Their one appearance together cannot show that they supply a single shared expression on f23v. This is a check of the visual book's existing assignments.

* [f43v, last part of row 16](../../review/context-43v.png) · [local scan](../../../../images/086_43v_1006159.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006159). Call 86016017–020 the first run, 86016021–023 the second. Their combined rectangle spans x1909–2158 y1221–1343. A second occurrence of the latter on this page is at 86003033–035, x2167–2282 y508–567.
* [f23v, row 2](../../review/context-23v.png) · [local scan](../../../../images/046_23v_1006119.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006119). The term *joined* denotes the single indexed run 46002018–023 at x1444–1671 y538–647. It makes no claim that anyone joined two words. At the level of broad groups this is the first run without its final G75, followed immediately by the second run.

## Frequency

[Counts](counts.tsv) · [All locations](occurrences.tsv) · [Adjacent examples](matches.tsv). Scans 4–113 give 9,141 comparable horizontal runs, 2,224 with no possible gap at either edge. A segment edge counts as firm under the earlier rule.

| Form | Runs | Scans | Runs with firm edges |
|---|---:|---:|---:|
| First | 54 | 41 | 14 |
| Second | 63 | 43 | 16 |
| Joined | 15 | 13 | 4 |
| First without its final curl | 3 | 3 | 0 |
| Both complete in a single run | 0 | 0 | 0 |
| Any run starting with the same first three groups | 640 | 107 | 176 |

The [two earlier readers](../../../translation/blue-a/README.md#L7) [compared the f23v cups](../../../translation/blue-b/README.md#L9) with f56r in a proposed borage comparison. The [cup audit](../../../cup-audit/results/observations.tsv#L1729) also checked [the second part on f43v](../../../cup-audit/results/observations.tsv#L3740). The [earlier plant study](../../../translation/crowns/README.md#L134) reported 14 panels in its own herbal sample and questioned the cup count at 111015010–015 on f56r. The present sample retains that book match. The [old recipe test](../../../translation/crowns/dose.tsv#L291) already lists the first run and its neighbours at 86016017. That test used the first run in a [different proposed list](../../../translation/crowns/README.md#L48).

## Are neighbouring positions independent?

[All checks](independence.tsv) · [Contributing strata](contributing.tsv). We keep every immediate pair on a physical row within the same segment, including doubtful gaps. Of 6,942 positions for pairs, 37 have the first form on the left and 53 have the second form on the right. Only six scans have both available in those roles. On each scan keep the left positions in place and randomly reassign the observed right positions, without replacement. With 37 left appearances and 53 right appearances scattered across scans, the expected number together is **0.145**. The chance of at least one match for a pair chosen in advance would be **13.7%** under this model. Reversing the order yields zero observations against 0.171 expected. Allowing any run with that three-group opening on the left gives two observations against 3.61 expected.

For each scan or finer stratum with n pairs and a qualifying left and b qualifying right positions, the expected count is a × b / n. The chance of no match is the number of ways to select b positions from n − a divided by the number of ways to select b positions from n. Multiply those probabilities across strata. This tests the association of roles. Adjacent pairs can share runs, so rearranged roles need not form a physically possible page. **The pair was selected after searching. These figures are descriptive and give no significance level for its discovery.**

Sensitivity is considerable. Matching scan and lengths gives five eligible positions on just one scan and expected count 0.2. Matching scan and requiring the observed curl status of both runs gives 47 positions on one scan and expected count 0.021. Requiring firm gaps leaves only one contributing scan. Also matching segment-edge roles then leaves one slot, making the match inevitable. None of these checks supplies a second example.

## What about an echo of the preceding row?

The three-group opening of the first run occurs in the preceding physical row on both pages. On f43v the upper example starts at 86015026 (x2042–2207 y1181–1285). On f23v the example starts at 46001037 (x2102–2397 y447–574), far to the right of the lower example. Neither upper example is the full proposed pair. [Locations](above.tsv) · [Benchmarks](echo.tsv).

For 608 instances of the opening with an available preceding row, 278 have that opening somewhere in that row. A random set of the same size drawn from the other comparable runs on each scan gives 268.75 expected. Requiring the two run boxes to overlap horizontally gives 97 against 78.95 expected. Looking down instead gives 97 against 80.40. These counts reuse rows and runs. A local repetition remains plausible, but they do not establish which row, if either, supplied the other. The f43v first run's own box ends at x2028 and does not overlap the upper run. Its following run does.

Run `python3 -B analysis/reference-plan/second/local/check.py` from the repository root. [Code](check.py) uses the [shared inventory](../../../parallel/inventory.cjs) and checks the [current locations](../../../dictionary/10-review/visual/symbols/current/locations.tsv), runs, held positions, outside locations and key. G13 stays whole. Counts use broad groups, one joined location once and split parts in book order. The location table keeps variant and part details and aliases. The book has no recorded G3 tip variant in any of the 15 joined cases, so those cannot be counted as 15 matches of a free left tip. No new visual reading was made.
