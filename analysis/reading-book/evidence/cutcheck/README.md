# Does a familiar group help place the cut?

**Use recurring groups to suggest a second division for inspection.** They can distinguish some large from small intervals with identical neighbours. On doubtful intervals the result is weak. These checks do not establish words or translate a passage.

## How much did the shortlist matter?

The [independent recount](../../../../analysis/reading-book/evidence/cutcheck/check.py) agrees with every [published site](../../../../analysis/reading-book/evidence/split-sites.tsv) on the candidate positions, the product score and the adjacent pair score. [Scores](../../../../analysis/reading-book/evidence/cutcheck/recount.tsv) count tied choices fractionally.

| Sample on held scans | Spans | Frequency product | Adjacent pair |
|---|---:|---:|---:|
| At least two familiar splits including the observed split | 152 | 143 | 141 |
| At least two familiar splits, allowing the observed split to be unseen | 153 | 143 | 141 |
| All eligible spans with at least two possible positions | 1,421 | 850.13 | 1,256.33 |

In the last row, only 781 observed splits have both halves in the training dictionary. A zero frequency on either side makes the product zero. The first row includes 20 spans sharing a half with a preceding span. The product gained at four sites, two by half credit. It lost at [f20v row 7](../../../../analysis/reading-book/index.html#40), after ink 40007014, where the box interval is exactly 20 px ([photograph](../../../../images/040_20v_1006113.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006113)).

A further check after seeing the disagreements allowed only competitors with the same two physical forms as the observed cut. In the strict sample that leaves **two examples of one sequence**. Both place a larger interval at the first of two identical transitions from G54 to G87. The pair necessarily ties. The product prefers that first position both times.

| Passage | Ink range | Consecutive horizontal box intervals, px |
|---|---|---|
| [f80r row 52](../../../../analysis/reading-book/index.html#145) · [photograph](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218) | 145042020–025 | −7, **25**, −10, −5, −4 |
| [f80v row 13](../../../../analysis/reading-book/index.html#146) · [photograph](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) | 146013006–011 | −14, **31**, −15, −3, −1 |

Removing the dictionary requirement yields 19 spans with this kind of competition, scoring 9.58 vs 9.08. This retrospective comparison uses the true pair to select competitors. It cannot be used to find an unknown cut directly.

## Hide all nearby gaps

The [plan](../../../../analysis/reading-book/evidence/cutcheck/plan.md) calls for scoring lengths three through six on each side without seeing any gaps in the test fragment. Compare positions on the same scan with identical neighbouring physical forms. Each comparison gives half credit to ties. Average within each matched set, then within each scan, then across scans. The adjacent pair always scores 0.5. The [full results](../../../../analysis/reading-book/evidence/cutcheck/matched.tsv) and [scan counts](../../../../analysis/reading-book/evidence/cutcheck/by-scan.tsv) include a control counting the same strings anywhere and the ratio of the two scores.

| Test | Forms matched | Scans | Wider / narrower sites | Frequency product for whole groups |
|---|---:|---:|---:|---:|
| 20–150 vs −25 to 6 px | 2 | 23 | 559 / 873 | 0.652 |
| 20–150 vs −25 to 6 px | 4 | 15 | 109 / 95 | 0.453 |
| 13–19 vs 7–12 px | 2 | 20 | 237 / 270 | 0.536 |
| Same doubtful range, recorded possible spaces only | 2 | 14 | 146 / 98 | 0.410 |

With two matched forms the control counting strings anywhere scores 0.484 on the wide vs close test. Local context could explain the advantage of whole groups. Matching four forms leaves far fewer comparisons. None of these intervals is an independent label for a linguistic word.

## Group exchanges

[Recomputing the exchange scores](../../../../analysis/reading-book/evidence/cutcheck/order.py) with integer cross-products reproduced the 20 [original rows](../../../../analysis/reading-book/evidence/order.tsv) using the same fitted spacing model and decision rule. The original shifted control retains unresolved intervals between source cuts. Resetting that control whenever the source trial resets removes 105 of 2,487 held group pairs. The [no-echo mean](../../../../analysis/reading-book/evidence/cutcheck/exchanges.tsv) moves from 0.5030 to 0.5191, against 0.5436 for trial cuts. With frequent groups the shifted control still scores 0.6757, against 0.6156 for trial cuts on a different sample. Matching left endings and right tips together leaves the trial mean at 0.5938. These comparisons cannot select one division rule.

## Reproduction

Run from the repository root with Python 3.10 or later.

```sh
python3 -B analysis/reading-book/evidence/cutcheck/check.py
python3 -B analysis/reading-book/evidence/cutcheck/order.py
```

All calculations use [the reading book](../../../../analysis/reading-book/readings.js), G13 expanded, one physical location per ink number including shared parts. The strict comparison also repeats with variants distinguished. Open or tentative locations cannot match. See the [view exclusions](../../../../analysis/reading-book/evidence/design.md) and [source records](../../../../analysis/dictionary/10-review/corpus/sources.csv). These are exploratory reanalyses of the same readings and boxes, without new image judgments.
