# Does an entry supply its own last group?

**Use the repeat on f107v to compare two possible words. Leave the sentence open.** Earlier complete groups rarely supply the last one. Even the longest exact closing repeat in the reused reserve also occurs twice together inside other lines. This gives us a place to check spacing, without a translation or a new way to locate a sentence end.

## One double occurrence to inspect

* [f107v row 44](../../../../analysis/reading-book/index.html#192/192044015/0) has the same six locations twice at **192044015–020 and 021–026**, x1051–1440 y2829–2916. The same group occurs [one row earlier](../../../../analysis/reading-book/index.html#192/192043014/0) at 192043014–019, x929–1103 y2760–2843. The [layout reading](../../../../analysis/reading-book/layout/r.tsv#L3) places an [entry end after the second copy](../../../../analysis/reading-book/layout/anchors.tsv#L642). [Local](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) · [Record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L193)
* [f103r row 46](../../../../analysis/reading-book/index.html#183/183046027/0) agrees at **183046027–032 and 033–038**, x1425–1804 y2686–2782. Both pages agree for two more locations to the left, including tags. The boxes leave 23 px before the double and 25 px in its middle on each page. Here the writing continues after 27 px. [Local](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254) · [Record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L184)

Searching straight fragments without using dots yields [ten exact copies of the double](../../../../analysis/reading-book/evidence/blindend/doubles.tsv) including tags. Each has one trial dot inside, after location six. Nine continue after another dot. The middle box interval varies from 8 to 58 px. The [single group](../../../../analysis/reading-book/evidence/blindend/copies.tsv) is common, with 285 complete trial groups, including four at proposed ends and three at wraps. These are selected book parallels, without fresh readings of the ink. A writer could have repeated a group across two statements even inside a line. The parallels do not settle that question.

On [f107v rows 29–31](../../../../analysis/reading-book/evidence/blindend/paired.tsv#L203), 192029033–036 (x1645–1781 y1887–1990) repeats at the [ordinary wrap](../../../../analysis/reading-book/index.html#192/192030037/0) at 192030037–040 (x2246–2367 y2005–2091). At the proposed end one row later, 192031031–034 (x1675–1795 y2031–2104) has the same length and last location type but no earlier whole match in the entry.

## Measurements

[Direct recovery](../../../../analysis/reading-book/evidence/blindend/supply.tsv) uses all earlier eligible complete groups, including on the terminal row. The opening is the literal first group where firm. The final column is an exploratory prediction. Choose the most frequent earlier group of at least three locations, breaking ties by latest occurrence.

| Sample | Ends | Any earlier match | Opening matches | Correct single guesses |
|---|---:|---:|---:|---:|
| Development ¶ | 330 | 38 | 0/323 | 2 |
| Development wrap | 1,739 | 157 | 1/1,637 | 15 |
| Reused reserve ¶ | 73 | 9 | 0/69 | 3 |
| Reused reserve wrap | 335 | 16 | 0/323 | 2 |

For [paired choices](../../../../analysis/reading-book/evidence/blindend/paired.tsv), hide the last group of the preceding wrap and offer the same set of earlier groups for either ending. Prefer more overlap of adjacent locations within groups, weighting rare pairs more. In a separate test, swap two endings between different entries on one scan and prefer the assignment with greater total overlap with each entry's earlier groups. The latter holds endpoint frequencies fixed. Percentages give ties half credit and weight [scans equally](../../../../analysis/reading-book/evidence/blindend/scans.tsv). Pairs share observations.

| [Test](../../../../analysis/reading-book/evidence/blindend/totals.tsv) | Development | Reused reserve |
|---|---:|---:|
| Pick ¶ over preceding wrap, exact echo | 50.1% of 252 | 54.1% of 63 |
| Same choice, pair overlap | 55.2% | 59.9% |
| Same choice, training frequency alone | 57.9% | 58.8% |
| Pair overlap, equal group lengths | 55.8% of 78 | 44.0% of 17 |
| Pair overlap, similar row extent | 39.1% of 19 | 50.0% of 3 |
| Assign two ¶ endings to their entries | 56.8% of 1,080 | 38.5% of 349 |
| Same, groups at least four locations | 52.8% of 767 | 38.2% of 228 |
| Same, matching final site | 57.9% of 333 | 33.4% of 79 |
| Assign two ordinary wraps | 54.0% of 11,549 | 54.9% of 2,286 |

## Interpretation and limits

The apparent 59.9% rests on [five reserve scans with one or two wins apiece](../../../../analysis/reading-book/evidence/blindend/scans.tsv#L4456-L4468). Pooled there are 28 wins, one tie and 34 losses. Restricting entries to ones beginning after a known ¶ gives 45.5%. Assigning two ¶ endings using only their first groups gives 58.8% on reserve, falling to 41.1% for endings of four or more locations. With all earlier groups, using recorded gaps, retaining tags or excluding open internal divisions separately gives 48.5%, 48.9% or 48.7% in place of 38.5%. Neither an advantage nor an inverse rule is reliable. A real gain over wraps when exchanging endings of matched length and extent on further scans would change this assessment.

## Reproduce

From the repository root run `python3 -B analysis/reading-book/evidence/blindend/predict.py` then `python3 -B analysis/reading-book/evidence/blindend/follow.py`. See [plan](../../../../analysis/reading-book/evidence/blindend/plan.md), [main script](../../../../analysis/reading-book/evidence/blindend/predict.py), [follow-up](../../../../analysis/reading-book/evidence/blindend/follow.py) and [all endpoints](../../../../analysis/reading-book/evidence/blindend/sites.tsv). Addresses use first and last ink numbers then x1 y1 x2 y2 in original pixels. Input is the [twelfth book](../../../../analysis/reading-book/readings.js) via [model.py](../../../../analysis/reading-book/evidence/model.py). Fit pair and whole frequencies outside each of the [six held bands](../../../../analysis/reading-book/evidence/design.md), always excluding reserve, overlapping views and scans 129–130. G13 is expanded within a single physical location. Use firm groups bounded by dots or assumed row edges, omitting groups touching fragment joins. Endpoints require a preceding intraline dot, three or more locations and a comparable following line. Pool both ¶ grades. Use no next-row score. Similar extent means within five locations, 100 px in span and 100 px in right edge. All boundaries are hypotheses. The labels depend on layout and the book already used these pages, so the comparisons cannot validate grammatical punctuation independently.
