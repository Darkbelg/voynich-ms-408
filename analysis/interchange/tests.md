# How far does the pattern extend?

[Main comparison](README.md) · [Illustrated view](index.html) · [Original 95](../session-review/repeats/README.md) · [Prior research](precedents.md)

I started with the idea that the two sides of the earlier five-plus-seven matches were expressions. **I put too much weight on that division.** Only 37 of the 95 also have both outer edges marked on two leaf groups. In 34 of 88 locations where the five shapes appear to repeat inside the seven, two identical groups of seven were written side by side according to the index. The shorter match begins partway through the first group. This explains some of the apparent recombination.

## Two different continuations after the same beginning

X is the two-cup form from the [main comparison](README.md). Here the other continuation is **Y**, with a low arch and its own leg, two further down-right slants and a bowl that rises on the right and returns left. Its four final symbols all come from one ink ID. Y is different from the one-cup Z. This comparison selected X and Y because they were the two most frequent right sides among the 95.

| Left side | X · ◇▲■●●★✚ | Y · ◇▲■✦▼▼▷ |
|---|---|---|
| □◆●★✚ | f82r 15 [![149015008–019](details/149015008-detail.png)](details/149015008-context.png) | f83r 14 [![151014029–037](details/151014029-detail.png)](details/151014029-context.png) |
| ▲■●●✚ | f111r 12 [![195012029–040](details/195012029-detail.png)](details/195012029-context.png) | f82r 25 [![149024026–034](details/149024026-detail.png)](details/149024026-context.png) |

In the top row an upright loop with a diagonal tail precedes a low barred pair, one extra cup, two lobes and a descent. In the lower row a ring and two tall shafts precede two additional cups and a descending pocket. I agree with the readers on the broad contrast. The high link in the upper left and the bowl rim in the lower right are faint. On f82r row 15 the inner gap of about 36 pixels is comparable to the gaps around the pair. Spacing alone gives little reason to bind the two sides together. [Reader 3](ink-three.md) · [Reader 4](ink-four.md)

The [graph study](graph/README.md) found 111 ways of filling such a four-cell table among the 95 distinct pairs. Reassigning partners while keeping each form's number of partners gave 89.32 on average. About one draw in ten reached 111. Of the 111 tables, 101 involve X or Y. Requiring both outer edges and excluding disputed cups leaves ten tables, all made from the same five left sides and X and Y. In [522 eligible pairs](five.tsv) starting with those five left sides, X followed 29 times and Y 15 times. Other continuations account for 478.

### A longer shared stretch on f77r

The next two strips share an apparent eleven-shape lead-in, ◇▲□ ◆●●★✚ ◇▲■, before the two endings diverge. In the first picture a stroke from above reaches the low bar. A distinct raised mark there remains uncertain.

| Mapped row | Open for context |
|---|---|
| f77r 16 · X | [![139018022–036](details/139018022-detail.png)](details/139018022-context.png) |
| f77r 18 · Y | [![139020027–038](details/139020027-detail.png)](details/139020027-context.png) |
| f77r 35 · doubtful match | [![139037013–024](details/139037013-detail.png)](details/139037013-context.png) |
| f77r 46 · another ending | [![139048012–026](details/139048012-detail.png)](details/139048012-context.png) |
| f108v 42 · X | [![194042020–033](details/194042020-detail.png)](details/194042020-context.png) |

The [index search without spaces](prefix.tsv) gives five rows. On row 35 both readers and I see only one clear additional cup after the bar. A line from above crosses it. The next low curve could belong to the two-lobed form. I would leave this match open. Row 46 ends differently, with one cup, a small round or arched form and an angled foot curling back, without free slants. Its earlier bar and lobes are less certain. On f108v the first eight shapes are indexed together. The gap after the upright loop is about 7–9 pixels there, compared with about 35 on row 46.

Compare also [f77r row 36](details/139038019-context.png) and [f77v row 20](details/140020023-context.png), with a raised turn above the low pair. The former has an uncertain join. The number 38 within ink ID 139038019 identifies an older division. Use mapped row 36 to locate that strip. [Reader 1](ink-one.md) · [Reader 2](ink-two.md) · [Reader 7](ink-seven.md) · [Reader 8](ink-eight.md)

## Can three combinations predict the fourth?

Suppose A occurs before X, and B occurs before both X and Y. If the alternatives are reusable, should we expect A before Y on a different leaf? I set down the [test plan](plan.md) after seeing the initial counts. Here A, B, X and Y range over **all** eligible groups. The two popular continuations were fixed only in follow-up tests.

I used [leaf groups](../cup-audit/design/folds.tsv) 0–2 to learn which pairs occur together and 3–4 to test them. Of 10,546 test pairs, 7,909 had both sides previously seen in their respective positions. The other 2,637 could not answer this question. I shuffled right partners within scan, right length and segment-final status. I classified exact repeats anew for each shuffle. This gives common forms and short forms a fair chance to match.

| Outcome | Observed | Mean of 1,999 shuffles |
|---|---:|---:|
| Exact pair already seen in 17,583 training pairs | 2,607 | 2,201 |
| Previously unseen pair completing a table | 4,879 of 5,302, or 92.02% | 92.67% |
| Same, requiring at least two possible B forms | 82.67% | 82.96% |

**Familiar pairs return. The missing fourth combination does no better than rearrangement.** So many forms already have common partners that the proposed test admits almost everything. With clear gaps alone the completion rate is 67.7% against 69.2%. Joining doubtful gaps gives 61.3% against 62.8%. The conclusion also holds with stricter cups, recorded variants kept apart, X and Y omitted, each fold tested separately, or only lengths five plus seven retained (29/44 against 69.8%). These are internal checks on previously studied material. [Results](test.tsv) · [Sites](test-sites.tsv)

Matching the opening shape of the right side as well raises the exact-repeat expectation to 2,536. Matching both lengths and the two shapes at the boundary raises it to 2,573. In the latter test only 1,960 sites are in bins with genuine variation on both sides, down from 7,668. Some excess remains, but much less of it requires the whole partner. [Matched comparisons](matched.tsv)

A narrower favourable result also weakens under that control. Ten five-shape groups took both X and Y in training. Six took both again on other leaves, against 2.68 if the next group is shuffled within scan and end status after a five-shape group. Keeping its length and the two boundary shapes raises that to 5.49. With only clear gaps or with doubtful gaps joined, no five-shape group qualifies for selection. [Initial test](returns.tsv) · [Further controls](reuse.tsv) · [Ten choices](reuse-sites.tsv)

## Holding both neighbours fixed

A separate [three-group study](frames/README.md) kept the outside groups fixed and compared the alternatives between them. Across 22,453 eligible triples, 356 pairs of alternatives occurred in two different settings on four separate leaf groups. Preserving both adjacent pair inventories in each scan gave 365.46 on average. Exact repetitions of triples with three different parts showed an excess, 120 against 102.12. It fell to six against 6.22 with clear internal gaps.

Only two pairs of alternatives in different settings survived clear internal gaps. One also survived the earlier cup exclusions. The middle of this candidate does change. A low bar crossing two tall shafts with flanking cups alternates with two offset lobes. Compare the right end as well.

| Crossed shafts in the middle | Two lobes in the middle |
|---|---|
| f80r 42 [![145032006–016](details/145032006-detail.png)](details/145032006-context.png) | f107r 25 [![191025008–018](details/191025008-detail.png)](details/191025008-context.png) |
| f78r 33 [![141039002–011](details/141039002-detail.png)](details/141039002-context.png) | f77v 22 [![140022024–033](details/140022024-detail.png)](details/140022024-context.png) |

**The first row probably fails the unchanged-neighbour test.** On f107r the low arch has its own leg and two additional slants. At ink 145032016 on f80r I see a cup and two obliques in total. If the first belongs to the arch, only one remains. Both readers saw the same problem. I would retain the comparison on f78r and f77v, with uncertainty about a high join and ring. I have left the edition and the original counts intact. [Reader 5](ink-five.md) · [Reader 6](ink-six.md)

## The shape that comes next

A pointed head with a long descent (G1, ◇) follows the two-cup X more often than the bowl-ending Y. That difference persists when spaces are ignored.

| Where the next shape can be read | After X | After Y |
|---|---:|---:|
| Within mapped segments, ignoring spaces | 154/375 · 41.1% | 27/319 · 8.5% |
| Complete indexed pairs | 151/367 | 26/311 |
| Excluding a following X or Y | 118/334 | 19/304 |
| Only clear boundaries | 30/77 | 8/87 |
| Same preceding group and scan, both alternatives present | 17/33 | 1/25 |

In the first comparison 37 scans favour X, four favour Y and two tie. In the last there are only 22 matching settings. Ten favour X, one favours Y, eleven tie. Only one setting remains if all edges are required clear. The f77r row 16 example is already an exception to a strict rule. Its X is followed by an upright loop with a diagonal tail. A Y on row 35 is followed by the pointed head.

The tendency is broader. Among **other** whole groups ending in ★✚ the pointed head follows 1,702/4,783 times, versus 206/2,579 after ✦▼▼▷. Requiring the same earlier portion of the group on the same scan leaves only 27/77 versus 9/49, with uneven representation of the shared portions. The shorter one-cup Z also ends in ★✚ and gives 105/317. A local constraint on writing or repeating shapes could produce these differences. A grammatical constraint could too.

I learned whether a particular neighbour favoured X or Y, adjusting for how common each was in training. Each class contributes half the score. Unseen or tied neighbours receive half credit. For X versus Y the preceding group scored 51.1% against 53.5% after shuffling within scan and end status. The following group scored 64.4% against 56.5%. Keeping its first shape as well brings the comparison to 63.5%, with 412/1,999 draws reaching the actual score. The full neighbour adds little clear evidence beyond its opening. For X versus Z, both ending the same way, neither neighbour gave a reliable gain. These exploratory scores use the same split as the pair test.

[Next shapes](edge.tsv) · [Locations](edge-sites.tsv) · [Matched preceding groups](within.tsv) · [Triples](within-sites.tsv) · [Other endings](tails.tsv) · [Sites](tails-sites.tsv) · [Prediction](neighbours.tsv) · [Conditional comparison](conditional.tsv) · [Other controls](contrast.tsv) · [One versus two cups](cup-test.tsv)

## Records and reproduction

The search used the local [visual book](../parallel/README.md), [mapped rows](../parallel/lines/README.md), [guide definitions](../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../dictionary/10-review/visual/reader-guide/key.png), [variants](../dictionary/10-review/visual/reader-guide/variants.png) and the [later guide](../parallel/review/late-guide/key.png) where applicable. These are interpretations of photographs. All counts concern the index unless a passage is explicitly discussed from the photograph. Independent readers examined selected passages with surrounding writing. Selection came from a search of the index and is not independent evidence. Existing [readings of the opening on f78v](../grounding/star-search/return/edges-a.md) and [second reading](../grounding/star-search/return/edges-b.md) concern the same ink. See also [prior approaches and their limits](precedents.md). No claim of priority is intended.

The [display export](../grounding/display.cjs) used here has SHA-256 `11f0d742c04e3d0b55e12265b40ad761f77885a0ce122c99e56d847a4544e0dc`. Its difference from the earlier search was variant metadata on 1,824 G7 rows. The [graph audit](graph/README.md) checked all 413 original locations again. Slants are displayed separately. The default tests pool recorded variants of the same guide shape. The variant check separates them. No EVA sequence was used in these counts.

The main pair search uses adjacent groups within a mapped row and segment on scans 3–205, excluding segments numbered 900 and above and scan 130 segment 79. Empty groups, features, spans, unknowns and tentative marks interrupt the search. The [cup exclusions](../cup-audit/README.md) remove earlier disputed sites in the strict check. Clear requires secure outer and inner boundaries for the groups being compared. Join combines ordinary possible gaps. The separate [frame study](frames/README.md) also excludes incomplete ID coverage and flagged edges, hence its smaller denominator. The 17-shape search ignores divisions inside a segment and uses visible guide shapes without unknown, tentative or feature marks. The reversal test keeps three distinct forms and shuffles the right group within scan and middle group, preserving the two adjacent pair inventories. Overlapping triples are records, so a shuffled sample need not form a coherent line. Cases on the same leaf may be copies. The tests overlap and thresholds chosen after inspection are exploratory.

Run the following in this directory with Python 3, Node, libvips and markdown-it-py. The two linked substudies give their own commands. The website and image crops can be regenerated locally. The photographs are stored separately from derived files.

```sh
python3 test.py
python3 matched.py
python3 follow.py
python3 reuse.py
python3 contrast.py
python3 edge.py
python3 tails.py
python3 within.py
python3 cups.py
python3 long.py
python3 reversal.py
python3 spacing.py
python3 views.py
python3 publish.py
```

[All crop boxes, original files, Yale URLs, institution, retrieval dates and SHA-256 checksums](views.tsv) · [Complete local Yale register](../grounding/sources.tsv) · [Catalogue](https://collections.library.yale.edu/catalog/2002046)

### Original colour photographs

- [f43r offline](../../images/085_43r_1006158.tif) · [Yale f43r](https://collections.library.yale.edu/download/tiff/1006158)
- [f75r offline](../../images/135_75r_1006208.tif) · [Yale f75r](https://collections.library.yale.edu/download/tiff/1006208)
- [f75v offline](../../images/136_75v_1006209.tif) · [Yale f75v](https://collections.library.yale.edu/download/tiff/1006209)
- [f84r offline](../../images/153_84r_1006226.tif) · [Yale f84r](https://collections.library.yale.edu/download/tiff/1006226)
- [f78v offline](../../images/142_78v_1006215.tif) · [Yale f78v](https://collections.library.yale.edu/download/tiff/1006215)
- [f77r offline](../../images/139_77r_1006212.tif) · [Yale f77r](https://collections.library.yale.edu/download/tiff/1006212)
- [f77v offline](../../images/140_77v_1006213.tif) · [Yale f77v](https://collections.library.yale.edu/download/tiff/1006213)
- [f82r offline](../../images/149_82r_1006222.tif) · [Yale f82r](https://collections.library.yale.edu/download/tiff/1006222)
- [f83r offline](../../images/151_83r_1006224.tif) · [Yale f83r](https://collections.library.yale.edu/download/tiff/1006224)
- [f111r offline](../../images/195_111r_1006266.tif) · [Yale f111r](https://collections.library.yale.edu/download/tiff/1006266)
- [f80r offline](../../images/145_80r_1006218.tif) · [Yale f80r](https://collections.library.yale.edu/download/tiff/1006218)
- [f107r offline](../../images/191_107r_1006262.tif) · [Yale f107r](https://collections.library.yale.edu/download/tiff/1006262)
- [f78r offline](../../images/141_78r_1006214.tif) · [Yale f78r](https://collections.library.yale.edu/download/tiff/1006214)
- [f108v offline](../../images/194_108v_1006265.tif) · [Yale f108v](https://collections.library.yale.edu/download/tiff/1006265)
