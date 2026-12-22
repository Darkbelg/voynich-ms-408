# Does a word continue across a wrap or drawing?

**Try a word break at most ordinary wraps and interruptions.** Keep a search across them too, especially [f19v rows 5–6](../../../../analysis/reading-book/index.html#38). Signs on each side act much like the edges of detached labels. The usual preference for a specific neighbour almost disappears. This gives us a practical way to align repeated groups. It does not identify a word or establish any sentence end. A writer may have used special forms at physical margins, or the resumed writing may be a separate caption or the wrong fragment.

## A test without known spaces

Learn how often each sign comes last versus elsewhere, and first versus elsewhere, from **537** complete detached labels with at least three ink locations outside the [reserved scans](../../../../analysis/reading-book/evidence/design.md). Add the two log frequency ratios at each candidate cut. Neither recorded spaces nor distances enter this score. Compare the cut once against a shift one ink location left, once against a shift right. Count a tie as half. All four locations must be readable. Percentages are wins over shifted cuts, never confidence in a word.

| Reserved cut | Sites | Last only | First only | Both | Pair depletion | Editorial pair rule |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary wrap | 475 | 88.8% | 70.8% | 86.0% | 71.8% | 91.2% |
| Fragment join | 46 | 84.2% | 81.0% | 88.0% | 80.4% | 92.4% |
| Earlier joins, scans 5–113 only | 18 | 84.7% | 81.9% | 91.7% | 91.7% | 94.4% |
| Entry restart | 92 | 99.5% | 35.3% | 95.1% | 73.4% | 98.9% |
| All interior sites | 18,748 | 49.9% | 50.2% | 49.8% | 50.2% | 50.1% |
| Clear gap | 1,727 | 95.3% | 77.5% | 93.0% | 64.6% | 97.2% |
| Doubtful gap | 2,565 | 95.1% | 77.5% | 93.2% | 66.7% | 96.8% |
| No recorded gap | 14,456 | 36.4% | 42.0% | 36.9% | 45.5% | 36.2% |

The ending alone works better than the sum at wraps. At entry restarts the following sign usually fits a label opening poorly. Both sides together beat chance at wraps on 26 of 26 eligible scans and at joins on 7 of 8. Giving each scan equal weight lowers the join score to 79.8%. In six [development rotations](../../../../analysis/reading-book/evidence/wrap/development.tsv) both sides won 90.0% at wraps and 89.5% at joins. [Reserved results](../../../../analysis/reading-book/evidence/wrap/reserved.tsv) include counts without a shift requirement.

**Do the two sides belong together?** From 114,017 training adjacencies inside straight fragments, estimate pair depletion as the log ratio of independent to observed pair frequency. Replace each second member by every available alternative at cuts of the same kind on the same scan, excluding overlapping pairs. A positive gain means the actual neighbours fit better than the replacements, in mean bits of log score. This tests immediate sign preference, independent of recorded spaces at training time.

| Reserved cut | Eligible | One location before | At cut | One location after |
|---|---:|---:|---:|---:|
| Wrap | 475 | +2.52 | −0.01 | +2.31 |
| Join | 45 | +2.03 | −0.14 | +2.38 |
| Clear gap | 1,727 | +2.67 | +0.38 | +2.84 |
| Doubtful gap | 2,565 | +2.89 | +0.50 | +3.14 |
| Unmarked | 14,456 | +2.62 | +3.09 | +2.69 |

At joins the sign of the small effect reverses with equal scan weighting (+0.05). [Development](../../../../analysis/reading-book/evidence/wrap/development-order.tsv) also shows little gain at wraps (+0.03) and joins (+0.01). Both contrast with ordinary written gaps, which retain some preference. The [reserved order comparison](../../../../analysis/reading-book/evidence/wrap/reserved-order.tsv) cannot tell whether the writer ended a unit, selected a margin form or switched passages.

## Where the rule could fail

These leads come from the book index. Layout descriptions come from [earlier photograph readers](../../../../analysis/reading-book/layout/README.md). Check the original ink before changing a division. In the [follow-up](../../../../analysis/reading-book/evidence/wrap/followup.tsv), selected after scoring, compare all four complete physical locations with development interiors. This checks both neighbouring signs and preserves the grouping of parts under one ink number.

* [f19v](../../../../images/038_19v_1006111.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006111)), rows 5–6. Try reading straight through from 38005019 (x1765–1813 y766–826) to 38006001 (x939–982 y853–911). The [pair](../../../../analysis/reading-book/evidence/wrap/reserved-sites.tsv#L16) has 864 unmarked and four doubtful training occurrences. Including 38005018 and 38006002, [all 79 matches](../../../../analysis/reading-book/evidence/wrap/followup.tsv#L15) have no recorded central gap. Compare [f1r](../../../../images/003_1r_1006076.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006076)), row 24, 744–745 at x1158–1271 y2911–3028. Of 269 reserved wraps with five or more four-location matches, six have only unmarked matches. A recurring unit split by the margin is plausible. Similarity of the indexed groups or a line-end variant could also account for it.
* [f99v](../../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)), row 2, [176012029 to 176013001](../../../../analysis/reading-book/evidence/wrap/reserved-sites.tsv#L409), x1668–1912 y704–783. Strongest label score among reserved joins. Earlier readers report a hole. The training pair has 1,148 clear gaps, 1,731 doubtful and four unmarked. Only one four-location match survives.
* [f93v](../../../../images/168_93v_1006239.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006239)), [row 4](../../../../analysis/reading-book/evidence/wrap/reserved-sites.tsv#L376), 168014003 to 168015001, x2008–2254 y491–554. The lowest label score conflicts with 74 recorded gaps in 78 pair matches. On [row 5](../../../../analysis/reading-book/evidence/wrap/reserved-sites.tsv#L381), 168019005 to 168020001, x2274–2435 y582–618, the weak label score agrees with 151 unmarked in 162 pair matches. No four-location match survives there. Check fragment order carefully on this page.
* [f13v](../../../../images/026_13v_1006099.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006099)), [row 7](../../../../analysis/reading-book/evidence/wrap/development-sites.tsv#L361), 26010009 part 4 to 26011001, x2065–2262 y2432–2492. Try a break at the second stem (452 gaps in 453 training pairs). At the same stem on rows 6 and 8 only 15 of 36 pairs have gaps. On [f11v](../../../../images/024_11v_1006097.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006097)), [rows 4–5](../../../../analysis/reading-book/evidence/wrap/development-sites.tsv#L340), after 24007024 and 24009023, the label score opposes a cut while 120 of 127 training pairs have a gap. Keep both readings searchable.

## Reproduce

Run from the repository root.

```sh
python3 analysis/reading-book/evidence/wrap/test_wrap.py
python3 analysis/reading-book/evidence/wrap/test_wrap.py --reserve
python3 -B analysis/reading-book/evidence/wrap/followup.py
```

[Plan](../../../../analysis/reading-book/evidence/wrap/plan.md) · [Scoring](../../../../analysis/reading-book/evidence/wrap/test_wrap.py) · [Follow-up](../../../../analysis/reading-book/evidence/wrap/followup.py) · [Source index and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv). The [reading book](../../../../analysis/reading-book/readings.js) supplies all data. Keep G13 expanded, taking the final and initial parts at the cut. Ignore variant tags, exclude tentative or open sites, and count only changes of ink ID. Use straight rows in book order, omitting rows with an inside stop. Wraps require consecutive rows on a scan with no proposed or uncertain end between them. Joins are book fragment joins, a mixture of causes. Interior comparisons include all within-fragment adjacencies regardless of width. Only the editorial competitor learns the frequency ratio for pairs at clear versus unmarked sites. See the [earlier spacing test](../../../../analysis/reading-book/test_gaps.py) for its precursor. Each training class receives 20 pooled pseudo-observations. Pair depletion uses 20 marginal draws of the second sign per first sign. An unseen sign or pair with no class evidence contributes zero to that comparison.

Locations and counts in the [development](../../../../analysis/reading-book/evidence/wrap/development-sites.tsv) and [reserved](../../../../analysis/reading-book/evidence/wrap/reserved-sites.tsv) registers refer to scan occurrences. Overlapping scans can repeat the same ink. Trials share sign assignments, physical boxes and editorial history. The held-out comparison tests transfer within this edition. Only separate evidence for recurring complete units could move a layout prediction toward a word reading.
