# Independent numerical check

Run `python3 -B analysis/reading-book/evidence/tipcheck/audit/verify.py` from the repository root. This checks the selected sites, order and boxes against the eight packets and the ink IDs against all 16 reader files. It disregards the old tip column.

In `summary.tsv`, the primary row is **book, both, all**. Count G13 as a whole. A tip must be G3a or G3b, with both readers agreeing for the paired row. The individual rows use only that reader’s decision. Literal rows replace the book outcome with a firm G75 or a firm G13 family, including a G57 followed by at least one G8 and a G9 of any tip variant. The paired literal check requires family agreement and allows differences about slant count or the G9 tip. The original packets retain those distinctions.

For one scan let the numbers of G3a tips before G13 and G75 be x of n and y of m. The difference is x/n − y/m, weighted by nm/(n+m). Its weighted contribution simplifies to x − n(x+y)/(n+m). Thus the numerator of the combined estimate is the observed count of G3a before G13 minus its conditional expectation, summed over matched scans.

The script enumerates every placement of x+y free tips among n+m sites within each scan. It combines the integer counts across scans. The two-sided probability is the fraction of placements at least as far from the conditional mean as observed, including ties. Fractions stay exact through that comparison.

Counts in `summary.tsv` include all retained sites. The matched estimate uses scans retaining both endings. Scans with one tip type and both endings contribute weight and a zero difference. Only scans with both tip types and both endings change the permutation distribution. See `scans.tsv` for the individual contributions and `excluded.tsv` for the first failed condition at each excluded site. The gap summaries in `gaps.tsv` cover retained paired sites, separately for each reader. Unknown gaps remain missing. Values are estimates in source pixels after the following form, with no assumed boundary threshold.

## Results

The agreed sample contains 87 G3a and 32 G3b, with no contradictions between firm judgments. Seven sites have at least one uncertain judgment. The share of G3a is 50/61 before G13 and 37/58 before G75. The matched difference is +19.05 percentage points with a two-sided probability of 0.02061 under within-scan exchangeability. Fourteen scans favour the prediction, four tie and three go against it. The early and late estimates are +20.40 and +16.13 points. The late sample alone remains inconclusive (p = 0.467). The individual reader estimates are +18.86 and +17.67 points.

At all 100 sites retained in the paired literal check, both readers give identical following forms and the same family as the book. This check therefore tests restriction to clearer following forms. Its estimate is +19.76 points (p = 0.03559). In the primary sample the two readers give median gaps of 36 and 36 pixels after G13 with G3a, 38 and 37 with G3b. After G75 they give 38 and 38 with G3a, 32 and 32 with G3b. Both leave the same 11 gaps unmeasured.

As an additional check outside the plan, `bounds.tsv` assigns the two uncertain G13 tips and the five uncertain G75 tips in opposite directions. Since all completed scans have three sites each way, these assignments bound the possible difference at +12.70 to +23.81 points. With the assignments most opposed to the prediction the exact probability reaches 0.155. These hypothetical assignments leave the readings untouched.

The tip helps predict which of two forms follows in this context. A difference in writing movement or spacing remains possible. This comparison alone identifies no word boundary or meaning.
