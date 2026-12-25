# Do starred passages bring back two groups from the same large plant?

25 December 2026 · [Question and rule before counting](plan.md) · [Counts](counts.tsv) · [All locations](sites.tsv) · [Pairs](pairs.tsv)

**No convincing excess.** In 255 selected passages, two different groups matching a single plant panel occurred together 11 times. Shuffling within the same scan gave 11.62 on average. A repeated pair might help locate a description where a plant was mentioned again. This test gives us no reliable way to do that.

| Star intervals | With at least one match | Matching occurrences | Distinct-group pairs from one plant panel | Average over shuffles | Shuffles at least as high |
|---|---:|---:|---:|---:|---:|
| Earlier 147 | 125 | 383 | 3 | 6.72 | 9,711 of 10,000 |
| Later 108 | 103 | 295 | 8 | 4.91 | 1,156 of 10,000 |

Of the 581 forms, 284 recur here, representing 105 whole-plant panels. Only two of the 11 pairs are adjacent in the starred passage. Another 27 pairs repeat one form, including three ways of pairing three occurrences in one passage. They do not contribute to the 11.

**Clear spaces.** Requiring firm edges at each plant and star occurrence leaves 79 occurrences of 47 forms. No scan then has even two different candidate forms from the same plant panel in the eligible passages combined. This narrower comparison has no opportunity to distinguish the alternatives.

## A pair worth inspecting

[The start of line 31 on f115v](../../../../../images/204_115v_1006275.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006275)) has [two consecutive matches](sites.tsv#L648), ink 204031001–006 at x537–761 y2057–2163 and 204031007–012 at x792–967 y2079–2170. On [f46r](../../../../../images/091_46r_1006164.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006164)), they are on separate rows in reverse order, 91011001–006 at x264–448 y1001–1087 and 91006042–047 at x1643–1820 y709–814 respectively. Both proposed right boundaries on f46r are uncertain. The first tall form is recorded with an extended arm on f115v and a compact one on f46r. A shared phrase in the same order would have been stronger.

The latter run also occurs on [f113r](../../../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)), [199037038, 037, 039–042](sites.tsv#L549), x1707–1870 y2311–2425. The [earlier reading-order correction](../../../../reading-book/evidence/arms/README.md#L9) puts the oval before the shaft. A different group from f46r follows on the next line. These examples came from the search. No new visual readings were used here.

## How to check

Run `python3 -B analysis/rescan/distinct/trace/stars/check.py` from the root. The [script](check.py) uses the [shared book projection](../../../shared/inventory.cjs), [current runs](../../../../dictionary/10-review/visual/symbols/current/words.tsv), [physical row map](../../../../parallel/lines/map.js), [panel membership](../../../shared/panels.tsv) and [ordinary Yale source register](../../../shared/sources.tsv). It recovers the 581 by the [same comparison](../../count.py). It counts a join once, uses split parts separately, keeps G13 whole with its slant count and pools recorded variants. It excludes open or tentative runs and requires two or more positions. A firm edge is a clear gap or segment edge without a modifier.

Use the [previously fixed star intervals](../../../../sentences/intervals.tsv) marked “excess” on scans 183–205 under the [earlier division of the sample](../../../../reference-plan/protocol.md#1-find-a-division-inside-a-passage). Omit the two pilot faces and the passage containing f113r row 10. The count covers only those intervals. Their limits remain approximate under [S1](../../../../../HYPOTHESES.md#ranked-assumptions). The [earlier timing comparison](../../../../translation/timing.md#L26) tested specific proposed words, while the [previous f113r lead](../../../../session-review/patterns.md#L17) links ingredient writing to a starred passage. This check uses distinct groups from whole-plant panels and makes no internal division of an entry. It does not test S9 or provide direct evidence for S6 or S7.

Count unordered pairs of occurrences of different forms from the same panel. The distance in [pairs.tsv](pairs.tsv) is the difference of the positions in the full run list for that passage, including open runs. A distance of one means consecutive indexed runs. The main control moves every matching occurrence to another randomly assigned matching slot on its scan, preserving frequencies and numbers of hits per interval. Its exact expected totals, 6.75 and 4.89, follow from the fraction of all possible slot pairs on that scan falling in the same interval. A supplementary check exchanges the complete sets of positions of forms occurring equally often on each scan, retaining the clustering of identical forms. Its means are 6.71 and 5.15. Neither comparison singles out a plant or rules out a single name used alone.
