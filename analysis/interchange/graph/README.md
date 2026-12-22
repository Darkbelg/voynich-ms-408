# Do the 95 pairings show systematic recombination?

**The index has examples of two beginnings each followed by either of two endings. The evidence for a wider system depends heavily on two common endings.** This gives us places to test whether a change of ending accompanies a change in surrounding writing. It does not tell us what either form means or whether substitution preserves meaning.

## A case to check

Each cell gives a location of the complete pair, with the physical row and first ink number. Each combination recurs on at least two separate leaf groups even with disputed cups excluded. These are leads from the visual book. I made no new readings.

| Beginning | ◇▲■●●★✚ | ◇▲■✦▼▼▷ |
|---|---|---|
| ◆●●★✚ | [f77r row 16 · 139018025](../../parallel/index.html?lines#139/0/139018025/1) | [f77r row 18 · 139020030](../../parallel/index.html?lines#139/0/139020030/1) |
| ◉●●★✚ | [f104r row 4 · 185004003](../../parallel/index.html?lines#185/0/185004003/1) | [f104v row 21 · 186021005](../../parallel/index.html?lines#186/0/186021005/1) |

On [f77r](../../../images/139_77r_1006212.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006212)), compare boxes (1579,992,2008,1066) and (1683,1105,2066,1194). The recorded internal gaps after five are 42 and 24 pixels. The second row of the table uses [f104r](../../../images/185_104r_1006256.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006256)) and [f104v](../../../images/186_104v_1006257.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006257)). [All locations and boxes](../../session-review/repeats/five-seven.tsv) · [Scan register](../../grounding/sources.tsv)

## How far does it extend?

Take the [earlier selection](../../session-review/repeats/README.md) with its uniquely widest gap and sole editorial division after five. Each distinct five plus seven gets one edge. A rectangle means that all four combinations in a table like the one above occur. After each filter require the same pair on at least two leaf groups again. Whole requires both outer boundaries in the index. Strict uses the [cup audit](../../cup-audit/README.md). These are editorial criteria.

| Filter | Edges | Left × right forms | Rectangles | Mean under fixed degrees | Upper tail | Edges / rectangles after dropping both common endings |
|---|---:|---:|---:|---:|---:|---:|
| Original | 95 | 44 × 28 | 111 | 89.32 | .0998 | 51 / 10 |
| Strict | 85 | 42 × 25 | 90 | 71.65 | .0992 | 42 / 7 |
| Whole | 37 | 27 × 10 | 16 | 7.91 | .0227 | 9 / 0 |
| Whole and strict | 33 | 27 × 8 | 10 | 4.53 | .1232 | 6 / 0 |

Only 16 of 44 beginnings and 13 of 28 endings have multiple partners. The busiest beginnings are ■●●★✚ and ■✦▼▼▷ with 11 and 9 partners. The two endings in the example have 24 and 20 partners, ten shared. Those ten alone give 45 rectangles. At least one of the two endings participates in 101 of 111 rectangles. Only 51 distinct edges contribute to the 111. The [f88v and f113r pair](../../session-review/passage.md) belongs to three rectangles, one under the strict rule and none requiring whole runs.

The whole-only excess is worth checking, but 15 of its 16 rectangles use both endings. Under both filters five shared beginnings account for all ten rectangles. Removing both endings then leaves six isolated pairs, which cannot make a rectangle under any rearrangement with those degrees. The original list minus both gives ten against a mean of 7.33 (upper tail .2435).

## What if the second part repeats the first?

Eight distinct pairs have the entire five somewhere in the seven, always at the end. The fixed-degree mean is 4.24 (upper tail .0064). But **81 of 88 locations start inside a longer indexed group**. In 34 the full groups are identical sevens. On [f115r](../../../images/203_115r_1006274.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006274)), row 43, ink 203043011–031, box (726,2951,1463,3068), three successive ◇▲■◆●★✚ give two overlapping windows. Seven of the 88 sites have both outer boundaries. Only four still support cross-leaf pairs, two distinct pairings (whole strict mean 1.39, upper tail .4345). Compare [full groups](echoes.tsv) with the [original windows](../../session-review/repeats/five-seven.tsv). Repetition of longer strings is a credible alternative to combining short expressions.

## Reproduction and limits

Run `python3 graph.py` and `python3 -B echoes.py` here with Node available. [Graph code](graph.py) · [Counts](summary.tsv) · [Partner counts](degrees.tsv) · [Pairs and ink IDs](pairs.tsv) · [Rectangles](rectangles.tsv) · [Tests](tests.tsv) · [Group expansion](echoes.py)

For each filter and omission, independently sample 9,999 simple labelled bipartite graphs uniformly with every form's partner count fixed. Python 3.14.4, Random seed string `408507 <mode>`. Process left forms in decreasing degree. Group right forms by remaining degree. For each feasible allocation of the next row across these classes, multiply the number of ways to select its neighbours by the recursively counted number of completions. Draw in proportion to this product, then choose uniformly within classes. Degree-one rows take a shuffled multiset of remaining neighbours. Each full graph thus has equal probability. Every draw is checked for duplicate edges and both margins. Upper tails use (1 + number at least observed) / 10,000. These exploratory comparisons overlap and have no multiplicity correction. This null conditions on the selected pair list's degrees. It does not model writing, site frequencies, page layout or the process that selected repeated pairs.

The [display](../../grounding/display.cjs) now hashes to `11f0d742c04e3d0b55e12265b40ad761f77885a0ce122c99e56d847a4544e0dc`, different from the earlier report. The expansion script checked the shapes, ink IDs, gaps, outer boundaries and boxes of all 413 listed sites against the current display. This audit keeps the original selection and makes no claim that a fresh search would select exactly these sites.
