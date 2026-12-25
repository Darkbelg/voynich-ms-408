# Can the same two positions replace the curl after a different beginning?

24 December 2026 UTC · [D33, D53 and D65](../../../../HYPOTHESES.md) · [Earlier prediction](../../third/predict/plan.md) · [Previous order test](../../third/direction/README.md)

**A second beginning gives a particularly long parallel. The exchange is too unspecific to use as an expansion rule.** D65 involved G87 G63. The test here concerns G57 G63. Both compete with G75. An excess of the same exchange at other openings between matching neighbours would help a reader restore an ending. A comparable number for other endings leaves different expressions in the same formula a strong rival.

## The passage to inspect

[194050011–033 and 195020027–047](extensions.tsv#L3) share eight positions before the exchange and thirteen after, including two entire following runs. The centre changes at 194050019–020 against 195020035. The shorter line counts 195020038 as two parts. Both centre edges are possible divisions in each witness. The same row on f111r [already figured in a long match](../../../shelf-study/formula/README.md) with **another** line of f108v, starting inside a run at 194008008. The [earlier frame inventory](../../../interchange/frames/locations.tsv) also indexed the two centres. Local repetition with variation is a serious concern.

[Extending all strict matches](extensions.tsv) by further complete runs on either side gives 179 cross-scan pairs for any two ending positions against one. The 21 shared positions above are the longest among 102 pairs where the shorter ending differs from both longer positions. A [22-position rival](extensions.tsv#L2) at 196005014–037 versus 194035020–042 retains the curl and varies G64 before it. This ranking was chosen after seeing the examples. The two longest reuse scan 194. The comparisons overlap and give no independent confirmation of the ink.

## Check against other endings

I excluded scans 190 and 204 and **every** centre with the original opening G1 G87 G3 before the proposed endings. The [site list](matches.tsv) keeps the exclusions for audit. In particular two seed comparisons share a single short site, 204034026. The two further strict pairs on that same opening start at 136044039 versus 143004041 and 138037023 versus 153024028. They do not test another opening.

For each nonempty opening, compare certain whole runs on different scans with one certain whole neighbour on each side in the same book row. Require the complete neighbours to agree. A near match allows exactly one insertion, deletion or substitution across those neighbours together. Keep the opening fixed. A firm match excludes every possible division around any of the six runs.

| Two positions against G75 | Pairs before checking neighbours | Exact | Expected | Near |
|---|---:|---:|---:|---:|
| G57 G63 | 138,539 | 4 | 7.19 | 42 |
| G57 G54 | 127,184 | 6 | 8.89 | 55 |
| G87 G63 | 123,882 | 2 | 6.17 | 48 |
| G64 G75 | 424,450 | 42 | 46.22 | 292 |

[All endings with assigned variants](strict.tsv) · [Pooling variants](pooled.tsv). The four exact pairs use four openings. None of the four or 42 near pairs has firm divisions throughout. Pooling increases exact matches to six against 9.52 expected. [Two extra pairs](matches.tsv#L6) disagree in slant count and tip detail. Untagged tips are not verified matches. The table counts only the immediate neighbours. Expected counts sum the probabilities of each ordered matching pair after randomly reassigning the two ending labels within each scan and opening, keeping counts and recorded flanks fixed. This is a descriptive comparison. Many assignments cannot move, and overlapping contexts are not independent.

[Direction](order.tsv) follows the earlier panel method with the new exclusions. On horizontal lines with an unambiguous panel, at openings of at least three positions and exactly one of each version per panel, the longer comes first 27 times and the shorter 36. Restricting to firm outside edges gives 9 and 6. This gives no dependable order for restoration.

Run `python3 -B analysis/reference-plan/fourth/substitute/check.py` from the root. The [book export reader](../../../translation/corpus.py) keeps G13 whole, split parts and joined locations once. Unresolved and tentative marks never enter an eligible comparison. Coordinates are original pixels in the [Yale source register](../../../dictionary/10-review/corpus/sources.csv). These are index comparisons only. A second secure pair with independently constrained meaning would help decide whether the ending supplies omitted material.
