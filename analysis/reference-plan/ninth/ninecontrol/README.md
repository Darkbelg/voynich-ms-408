# Can ordinary groups on f75v suggest the same shortening?

24 December 2026 UTC · [Plan](plan.md) · [Earlier finding](../../eighth/README.md) · [A12–A17, L2, D33, D43, D44](../../../../HYPOTHESES.md#decision-history)

**Keep the pair on line 5 as a lead. Its vertical arrangement matters.** A search allowed to choose three groups anywhere on f75v can find the same two insertions with the third beginning preserved on line 49. The actual inscriptions have three different beginnings and stand together. The substitutes for line 49 have to be collected from different places, and the last two begin alike. This makes line 5 worth following as a possible reference to both inscriptions. A grammatical ending or stock phrase remains as good an explanation as abbreviation. G75 survives the change at both sites. There is still no reading of that mark.

## How much choice did the search allow?

Use the [eleven inscriptions](candidates.tsv#L2) of at least three positions ending in G75. In each trial replace them with complete prose groups from this face, also ending in G75. Draw four of the 29 three-position groups, one of the 56 four-position groups and six of the 28 five-position groups uniformly without replacement, assigning them to slots of the same length. Search all 299 eligible pairs or 251 triples on the face. Exclude an alignment if any of its chosen source groups comes from the same physical line as the target. Count each trial once if anything fits.

| What counts as a hit somewhere on f75v | Any order of the substitutes | Upper, lower, then next upper for triples |
|---|---:|---:|
| Two beginnings plus the extra cup and lobes before both curls | 33.22% | Impossible |
| Three beginnings alone | 70,255 / 100,000 | 3,131 / 100,000 |
| Three beginnings plus both insertions | 6.45% | Impossible |
| Same, with three different short forms | 3.49% | Impossible |
| Same, with three different opening pairs | Impossible | Impossible |
| Both insertions and the specific third replacement from line 5 | Impossible | Impossible |

[Counts](control.tsv) · [All matches with the insertions](matches.tsv). A beginning keeps every position before the curl. Percentages use exact counts, fractions use simulation. Any order allows 110 pairs or 990 triples. The arrangement in the drawing allows three eligible pairs and two triples. Even allowing any identical two inserted positions yielded only the cup and lobes. Applying the test to actual consecutive source strips gives no adequate sample. Only 13 available strips have two eligible groups of compatible lengths and none have three. No intact strip gives both insertions.

**Why so many zeros?** Of 299 prose pairs, only [line 5](../../eighth/line.png) has two consecutive five-position groups ending with the cup, lobes and curl. Neither of the two short forms it requires occurs in the control pool. In fact **none of the eleven complete inscriptions occurs among the 113 substitutes**. The alternative prose pairs require lengths 4 and 5, or 3 and 5, absent among the eligible vertical pairs. These zeros follow from the available material. They cannot give a probability that the writer abbreviated anything. The earlier discovery selected the face and rule.

**Keeping the actual inscriptions together leaves very few arrangements.** The two three-position pairs occupy spaces five and six. With the next upper inscription fixed, [permuting those four inscriptions](columns.tsv) gives a triple in 2 of 24 arrangements, or 1 of 4 keeping uppers above and lowers below. Keeping each vertical pair intact gives just two arrangements. Both still match line 5 as a pair, one also gives the third. Even that exchange would move a [104-pixel group into about 98 pixels](../../eighth/room.tsv#L11). The overhanging diagonal and a change of scale could allow it. I would give little independent weight to the placement of the third.

## A competing passage on the same face

[Ordinary Yale f75v](../../../../images/136_75v_1006209.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006209)) · [Lower right, x1500–2660 y2540–3500](lower.png) · [Exact addresses and boxes](matches.tsv#L162). The book search selected these examples before I inspected the photograph using the illustrated [definitions](../../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../../dictionary/10-review/visual/reader-guide/variants.png).

* Compare [136069002–004](candidates.tsv#L115) with 136071005–009. In both I see a raised mark above two barred cups. Its connection is hard to follow in the shorter group. After the bar I see one unbarred cup above, two below, with offset lobes before the lower final curl. The descent of the shorter curl meets the next line.
* Compare [136068012–016](candidates.tsv#L113) with 136071010–016. The triangle and ring precede two high shafts. After them I see one low cup above and two below, with lobes before the lower final descent. The left tips look different. The upper one appears free and the lower one loops back. A comparison requiring identical photographed tips is doubtful here too.
* [136065014–017](candidates.tsv#L105) starts like the second. Its analogue at 136071017–022 has two cups instead of the proposed third ending. The three substitutes were chosen in reverse order from lines 47, 46 and 43. There is no reason to read those lines that way.

All 140 address combinations for triples reach this one target. The three source forms above occur 10, 2 and 6 times respectively. Choose one of each for 120 combinations or repeat the second at its other address for 20. The latter fails the distinct-forms test. The [neighbouring groups at 136046026 and 136046029](short.png) show why order matters. Those three- and four-position groups match the first and third beginnings, leaving the middle one missing. The crop covers x1400–2220 y1930–2340. The additional pair at 136052023 and 136052029 requires pooling a recorded free tip with unclassified tips. [The same two insertions](control.tsv#L105) on line 49 survive retaining named variants because those tips are unclassified. The tall-tip objection on [line 5](../../eighth/README.md#what-the-two-extra-shapes-could-do) still stands. A new, spatially linked pair predicting a specific continuation and retaining the photographed tips would weigh more.

## Reproduction

Run `python3 -B analysis/reference-plan/ninth/ninecontrol/control.py` from the root. [Code](control.py) · [Inputs](inputs.tsv) · [Yale ledger with retrieval and SHA-256](photo.tsv). The [book export](../../../translation/corpus.py) and [earlier filters](../../eighth/stream.py) preserve split parts, count joined locations once, exclude tentative or open groups and keep G13 whole with slant and return distinctions. Indexed and trial groupings give identical windows here. The exact calculation enumerates all matches and uses the probability of drawing the required forms at least once, accounting for the possibility of drawing both copies of the second. Seed 408. No book readings changed.

The [session audit](../../../session-audit/context.md#L29) covers an earlier comparison of spaces three and eight. The [earlier archive search](../../eighth/related.tsv) includes other f75v work. In 15,403 messages from 1,947 available project records on 18–24 December before 20:57 UTC, the four addresses 136033001, 136034001, 136035001 and 136005013 occurred. No match for “pseudo-caption”, “mock caption” or “ordinary prose” within 30 characters before “caption” surfaced in that search. This limited check cannot establish priority.
