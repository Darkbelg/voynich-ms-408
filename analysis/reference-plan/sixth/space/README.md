# Does remaining space tell us how many cups to put before the curl?

24 December 2026 UTC · [Plan before scoring](plan.md) · [Later tip check](tip-plan.md) · [All locations](sites.tsv) · [Yale ledger](sources.tsv) · [D76, D77, D80, D81](../../../section-questions/pools.md#does-one-cup-shorten-two-on-f76v)

**I would keep one and two separate when trying a reading.** Space left on a line gives little guidance. A more promising clue comes from the way the high pair projects over the preceding ring. That tendency has exceptions on a single page. It could indicate penmanship, a conventional spelling or a distinction between expressions. None of these comparisons gives a word or tells us what the curl supplies.

## An opening worth checking

On [f84r](../../../../images/153_84r_1006226.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)) line 1, [153001014–018 and 153001025–030](sites.tsv#L591), x766–1270 y855–959, the book puts the tall pair **15 px** back over the ring before one cup and **1 px** back before two. Both groups have clear outer divisions. Compare [f31v](../../../../images/062_31v_1006135.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006135)) line 1, [62001012–022](sites.tsv#L35), x1057–1430 y485–585. The two adjacent groups have **7 px** before one and **15 px** before two. Both have ample estimated room. These figures compare the left edge of the shaft box with the right edge of the ring box. They cannot establish where the strokes touch or whether a return encloses a light centre.

[Earlier observations](tip-sites.tsv) help explain what this measurement might capture. Among sites lacking the initial triangle G1, an overlap greater than 8 px identified 25/31 recorded loops, with only 2/27 free tips crossing the same cutoff. With G1 it identified 42/63 loops, with 19/182 free tips crossing the cutoff. The catalogue samples were deliberately selected. An unassigned G3 says nothing about the actual tip. Treat the further paired readings as comparisons outside the book.

On [f78r](../../../../images/141_78r_1006214.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006214)), the book records a loop before one cup at 141011019 on line 8 and a free tip before two at 141012006 on line 9. On line 11 the free tip at 141014018 precedes **one** and on line 36 the loop at 141043006 precedes **two**. [Ink and rectangles](sites.tsv#L360). Both counts occur after each tip. This is the best reason to withhold a rule.

### Which count goes with a projecting tip?

[Pair each site at most once](disjoint.tsv), within a scan and initial class, using nearest row and then nearest horizontal position to choose between candidates. The selection uses opposite tip categories or opposite sides of the overlap cutoff without consulting cup counts. Each row below gives the number of pairs. In a tie both sites have the same count.

| Feature compared | Initial triangle | One at the loop or greater overlap | Two there | Tie |
|---|---|---:|---:|---:|
| Recorded loop against free tip | Absent | 6 | 1 | 10 |
| Recorded loop against free tip | Present | 17 | 17 | 23 |
| Overlap above 8 px against at most 8, no tip record found | Absent | 26 | 10 | 52 |
| Same | Present | 8 | 6 | 40 |

The [all-pairs comparison](overhang.tsv) without G1 gives 19 against 3 for recorded tips. Those 22 comparisons use only 24 sites on [five scans](by-scan.tsv). Of them 11 against 3 come from the live catalogue and 8 against 0 from additional observations. With G1 it gives 125 against 92 and the catalogue alone gives 70 against 65. The [earlier masked check](../../../interchange/heads/README.md#does-the-left-loop-predict-the-cup-count) already found virtually equal rates with G1 in a different selection. Many of its sites recur here. For the unreviewed overlap comparison without G1, all pairs favour one by 178 to 71. Nineteen scans favour the tendency, eight reverse and one ties. Moving the threshold to 4 or 12 px gives 177 to 93 and 150 to 61. The threshold and the decision to pursue overlap came **after** examining the test data. These are exploratory checks of the same observations. A test on other photographs could cover the writing after the shafts, score the left tips and retain both spellings when a matched pair reverses the pattern.

## What could be predicted without seeing a cup?

The [earlier width result](../../../reading-book/evidence/cupnumber/README.md#what-predicts-one-or-two) measures the stretch **occupied** by the cups. Here the [planned comparison](summary.tsv) starts at the left of the ring and estimates the right limit from other lines. Hide the cup region and every position after it on this line. Compare opposite counts on the same scan with the same initial class. Each fraction gives how often the larger estimate or predicted probability went with two cups, counting ties half. These pairs reuse sites.

| Held-out comparison | Without G1 | With G1 |
|---|---:|---:|
| More estimated room | 204/446 | 725/1,534 |
| Median edge instead | 205/446 | 723/1,534 |
| Opening dimensions, preceding space and tip | 269/449 | 852/1,534 |
| Add the room estimate | 260/449 | 837/1,534 |
| Occupied width as a check | 435/449 | 1,513.5/1,534 |

The room estimate locates a real constraint. [Seventeen of 25](room.tsv) test sites within eight estimated steps of the edge are line-final, against 9 of 492 farther away. The near sample has only six matched pairs, four in the predicted direction. Only four development cases and no test cases end at a fragment break inside a row or before a 150 px gap. Whether a writer stretched a group to reach an interruption remains open. On the [D76 line](../../fifth/README.md#one-change-twice-in-a-single-line) the first short form occurs with an estimated 46 steps left, the second long one with 29. On the [D81 lines](../../fifth/readers.md#both-orders-on-one-page) the two-cup group falls nearer the edge on line 29 and farther away on line 39.

The development scores for opening shape alone were 224/304 and 754/1,176. On test neither class reached the planned 60%. Predicting just from section and initial class got 314 of 523 assignments correct. Adding shape gave 304 and including room as well gave 307. Average negative log probability rose from 0.961 bits to 0.971 and 0.978 respectively. The physical predictions failed to improve on the baseline overall.

Could the last curl shift to avoid high strokes below? [Compare two possible positions](clearance.tsv) at 76.25 and 95.5 px right of the shaft box centre, the development medians. Among 434 test cases with writing below at both places, 150 had different upper limits. The less crowded choice worked in 69. Using the row above instead gave 65 of 133. Writing below could have reacted to what lay above. No sequence of writing follows.

## Reproduction and limits

Run `python3 -B analysis/reference-plan/sixth/space/score.py` then `python3 -B analysis/reference-plan/sixth/space/tips.py` from the root. The [main code](score.py) uses the [shared inventory export](../../../translation/corpus.py) with G13 whole, joins once, splits distinct and unknown or tentative runs excluded. Require full single-segment horizontal runs with the ring, G3, one or two G296, G64 and G75, optionally preceded by G1. The [prior 438 unprefixed cases](../../fifth/surround.tsv#L8) recur before exclusions. Omit the ten partial or overlapping scans of the [earlier design](../../../reading-book/evidence/design.md). Reserve scans 138 and 193 for illustration. Other scans alternate in blocks of four from scan 3, development first. These are fresh model predictions on previously examined pages.

* As in the [fourth comparison](../../fourth/space/README.md#reproduction), take the sixth sorted right edge of the nearest eight other lines, where possible using [likely wraps](../../../reading-book/evidence/succession/alignment.tsv) on the 21 star-aligned scans. Choose the fragment nearest the ring x on each line. Divide by the median positive step within their runs. The estimate can miss drawings or include a fragment after a break. No edge width is available with fewer than eight rows. The model uses a missing indicator. For the row above or below take the nearest vertical limit of boxes extending into a 20 px band centred on each predicted position.
* The logistic estimates use a common slope for each feature and a quadratic penalty of 4 on the coefficients except the intercept. Section distinguishes pool and starred pages from the rest. The shape variables use ring and paired-shaft width and height, relative left and lower edges, free and looped tip indicators and the preceding box gap. Unknown and doubtful tips have neither indicator. Training sites can overlap other studies. The positive control uses the distance from three quarters across G3 to the centre of G64.
* The [tip code](tips.py) keeps the [catalogue](../../../dictionary/10-review/visual/g3/README.md) unchanged. Of 1,029 sites, it contains 200, including 15 unresolved. For the rest, search the files named observations.tsv immediately under each [reading-book study](../../../reading-book/evidence/). Require both readers to report the same definite G3a or G3b at every linked occurrence. This adds 118 sites, leaves 20 unclear and finds no record there for 691. These counts describe the search, not all previous readings. The [tip ledger](tip-sites.tsv) gives the study folder, observation line and reports, and the line in [sites.tsv](sites.tsv). The [separate selections](tips.tsv) include overlap among source studies once per ink number.
* These are book searches and previous observations only. No new photographic judgments, outside data or assignments. Original Yale paths, archive references, URLs and recorded checksums are in [sources.tsv](sources.tsv). No expansion follows for D33 or D80. A corresponding independently identified longer expression would change the argument.
