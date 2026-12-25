# Could a shortage of room explain the curl?

24 December 2026 · [D30, D33, D43, D44, D53 and D65](../../../../HYPOTHESES.md#ranked-assumptions) · [Earlier tests](../../../section-questions/stars.md#could-one-curl-stand-for-an-entire-word-or-phrase)

**A short ending fits a short space. The evidence gives us no reason to expand it.** If the writer sometimes substituted G75 for several positions, the same opening might take G75 when there was little room left. Ordinary choice of shorter expressions, squeezing the writing or special forms used at the edge would also put shorter endings closer to that edge. An exchange that preserved its surroundings and worked again elsewhere would be more useful.

The [earlier study](../../../sign-analogues/writer/README.md#which-version-comes-first) found no preference for dropping G64 before a retained G75 at line ends. The [margin comparison](../../../kummervold/README.md#the-margin-effect-survives-a-change-of-evidence) established a strong positional bias for G799. The [last investigation](../../third/README.md#what-happened-to-the-bigger-abbreviation) tested an ending with a ring and hook. Here I estimate space **before** choosing between endings of different lengths, including endings without G75. This is exploratory and the data overlap.

## Two page comparisons

Of [452 comparisons](pairs.tsv) at likely wraps, 292 have a longer ending that does not itself finish in G75. Just [two](context.tsv#L6) of those also repeat the entire preceding run. In both, G75 alternates with the same two positions, G57 followed by G799. These are leads from the visual book, without new photographic judgments.

| Ordinary Yale scan | Positions including the previous run | Original rectangle, x then y | Estimated room after the shared opening |
|---|---|---|---|
| [f108r](../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) | 193029042–053 | 1821–2199, 1840–1958 | 118 px, longer |
| Same | 193039043–053 | 1937–2276, 2430–2544 | 66 px, curl |
| [f107r](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262) | 191011037–045 | 1888–2268, 730–814 | 54 px, longer |
| [f107v](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) | 192037040–047 | 2023–2399, 2436–2511 | 18 px, curl |

On f108r the longer ending adds **66 px** beyond the base, exactly the estimated room at the shorter site. On f107v the curl extends 27 px beyond the base, already 9 past the estimate. The two shorter runs have uncertain preceding gaps. Neither pair supplies a verified match at the next line opening. In the [available longer alternatives](alternatives.tsv) without final G75, the two positions already account for two of two at the first opening and two of three at the second. They account for 109 of the 292 comparisons. Their recurrence after two openings tells us little about omission.

**The counterexample.** Allow the same preceding run and opening anywhere on the line. In the [ten contexts exhibiting both endings](transfer.tsv), **all ten** longer examples are line-final and just **two of twenty** curls are. Compare [f116r](../../../../images/205_116r_1006276.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006276)), 205016030–039 x1322–1618 y963–1058 inside the line, against 205027039–049 x1739–2098 y1607–1685 at its end. Both central gaps are indexed clear. Even the shorter f108r combination recurs **inside** two lines of [f111v](../../../../images/196_111v_1006267.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006267)), 196004036–046 and 196041021–031. The general [line-ending frequencies](baseline.tsv) already differ sharply, 78/95 for G57 followed by G799 against 262/3,162 for G75 after an opening of three or more and a known previous run. A habitual line ending fits the pattern. No particular hidden phrase follows.

## Controls

[Comparisons with less estimated room for the single position](summary.tsv), out of all eligible combinations. Repeated sites make these descriptive counts. For example, the first same-scan cell uses only 19 curl sites and 11 distinct openings. Nine openings have a positive median difference.

| Single position against two or more | Same scan | Different scans |
|---|---:|---:|
| G75 | 25/30 | 361/422 |
| G75, both gaps firm | 5/7 | 67/79 |
| G75, longer ending lacks a final G75 | 12/16 | 239/276 |
| G75, requiring three or more and no final G75 | 3/4 | 126/134 |
| G799 | 11/14 | 220/279 |
| G54 | 3/3 | 32/44 |
| G63 | 1/1 | 10/25 |
| G13 whole | 3/10 | 50/137 |

The [median additional widths](widths.tsv) for G75, G799, G54 and G13 are 25, 36, 27 and 82 px. A single position can itself be wide. Against another single position excluding G13, G75 has less room in only 3/6 comparisons. Allowing nonfinal runs near the edge gives 21/47 against single positions excluding G13 and 884/1,158 against longer endings. Requiring a line-final run can itself select for physical fit. No line-final pair tested the ring and hook of D65.

## Reproduction

Run `python3 -B analysis/reference-plan/fourth/space/room.py` from the root. [Code](room.py) uses the [current inventory via the reading book](../../../translation/corpus.py), with joined sites counted once, parts and named variants retained, G13 whole, and unknown or tentative runs excluded from matches. Unspecified variants remain ambiguous. [Source ledger](../../../dictionary/10-review/corpus/sources.csv). The [star alignment](../../../reading-book/evidence/succession/alignment.tsv) covers 21 scans from 183–205 excluding 202 and 203. Of 998 physical lines, 697 have a following line on that scan without an aligned star. These are possible wraps. Star placement and missing stars introduce uncertainty.

* For each row take the eight nearest other possible wraps by row number, preferring the earlier in a tie. Use the sixth of eight sorted rightmost ink coordinates as an estimate of the reach of the text. Subtract the right edge of the opening alone. Divide by the median difference in consecutive left coordinates within runs on those eight lines. Negative values mean the opening itself passes that estimate. No endpoint or width of the tested ending goes into its own estimate.
* Compare the final indexed runs of different possible wraps. Match the entire opening before a single final position to the same beginning of a longer run. Require at least three opening positions and a different first position after them. Include both if the estimated room at each site is at most eight local steps. A comparison can share neighbours used to estimate the edge. For each ending test, count each combination once. No external transcription enters.
* In the summary, firm uses clear or start and clear or end boundaries, near allows nonfinal runs, all_last allows all rows, two permits two-position openings and tight limits room to five steps. Median uses the median right edge and start measures from the start of the entire run, keeping the original comparisons fixed. Same-scan G75 scores are 23/30 and 24/30 with one tie in the latter. The wider context search removes all position and clearance criteria and requires exact previous runs within lines. The extra search was suggested by the two matches and reuses them.
