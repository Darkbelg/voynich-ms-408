# Does an ordinary wrap preserve a link between neighbouring groups?

**The test cannot tell us where to end a sentence.** A pattern learned across recorded spaces recovers neighbours within a line. It fails to recover which line opening follows a given closing. We had predicted better recovery across an ordinary wrap than across a proposed entry boundary. The difference went the other way on both samples, with substantial uncertainty.

| Scans with both types of transition | Within a line | Ordinary wrap | Entry break | Wrap minus entry |
| --- | ---: | ---: | ---: | ---: |
| [54 development scans](../../../../analysis/reading-book/evidence/linkage/development-checks.tsv) | 66.4% | 47.3% | 54.5% | −7.3 points |
| [13 reserved scans](../../../../analysis/reading-book/evidence/linkage/reserve-checks.tsv) | 64.6% | 44.6% | 50.0% | −5.4 points |

Take two transitions on different rows of one scan. Keep both closing groups. Swap the opening groups. Which pairing fits better, the actual one or the swap? Fifty percent means chance, counting ties half. Each scan has equal weight. Conditioning on position in this way cancels any advantage obtainable by recognising the opening or the closing alone.

The [reserved comparison](../../../../analysis/reading-book/evidence/linkage/reserve-contrast.tsv#L3) has **320 ordinary wraps and 78 entry breaks**, contributing 2,815 and 271 swaps respectively. They share evidence. Only five of 13 scans favour wraps. Resampling the eight leaves together with their contributing faces gives a 95% interval of **−22.2 to +5.8 percentage points** for the difference. Six scans have only one eligible entry comparison each. Restricting the analysis after scoring to scans with at least five gives 50.9% versus 50.0%. The contrast is too imprecise to infer that restarts preserve a stronger link.

## A reversal on f20r

On [f20r](../../../../images/039_20r_1006112.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006112), [source record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L40)), the book assigns G87 to the opening location of rows 4, 10 and 13. Only the opening of 4 includes further locations in the recorded group. Try to pick its predecessor among the following ordinary wraps.

| Book rows | Closing group and original box | Opening group and original box |
| --- | --- | --- |
| [3–4](../../../../analysis/reading-book/index.html#39/39003033/0) | 39003029–033, x1831–1985 y786–846 | 39004001–004, x499–644 y854–901 |
| [9–10](../../../../analysis/reading-book/index.html#39/39009034/0) | 39009028–034, x1747–2014 y1224–1315 | 39010001, x506–535 y1349–1377 |
| [12–13](../../../../analysis/reading-book/index.html#39/39012034/0) | 39012031–034, x1901–2012 y1472–1525 | 39013001, x505–530 y1571–1597 |

Against 12 the model [chooses 3 correctly](../../../../analysis/reading-book/evidence/linkage/reserve-pairs.tsv#L82). Against 9 it [chooses 9](../../../../analysis/reading-book/evidence/linkage/reserve-pairs.tsv#L79). Both judgments persist with variant tags. At the [entry endings on rows 4 and 8](../../../../analysis/reading-book/evidence/linkage/reserve-pairs.tsv#L99), 39004017 and 39008014 both carry G75, and both next rows start with a G7 variant. Keeping the tags reverses a narrow win. These examples were selected after scoring from the [indexed groups](../../../../analysis/reading-book/evidence/linkage/reserve-sites.tsv#L23-L32), with no new visual judgments.

## What survives the controls?

* Among [all eligible reserved scans](../../../../analysis/reading-book/evidence/linkage/reserve-summary.tsv), interior gaps give 64.5% on 26 scans, wraps 51.1% on 25 and entries 50.0% on 13. Restricting swaps to pairs sharing the same adjacent physical form on at least one side gives 55.9% internally. At transitions on [ten common scans](../../../../analysis/reading-book/evidence/linkage/reserve-contrast.tsv#L4), the corresponding figures are 52.1% and 52.8%.
* Using only the two immediately adjacent locations gives 49.0% at wraps and 54.7% at entries on the 13 scans. Retaining variants throughout gives 45.4% and 60.5%. Removing the line length restriction gives 46.1% and 53.3% on 14 scans. Further [checks after scoring](../../../../analysis/reading-book/evidence/linkage/reserve-checks.tsv) tighten the length tolerance to five or exclude one-location groups. Neither rescues the prediction.
* The [earlier sign test](../../../../analysis/reading-book/evidence/wrap/README.md) measured one immediate pair across a wrap. Here even the other ends of groups and their interiors fail to recover the association seen within lines. Special margin forms, uncertainty in word division, different order or an actual break at many lines remain possible. A useful next test would need a relation shown to survive both margin positions, for example a repeated passage with the line ending moved. This comparison provides no new translation or reason to add stops.

## Method and records

[Plan](../../../../analysis/reading-book/evidence/linkage/plan.md) · [Inputs and development hashes](../../../../analysis/reading-book/evidence/linkage/inputs.sha256) · [Scoring](../../../../analysis/reading-book/evidence/linkage/measure.py) · [Recount](../../../../analysis/reading-book/evidence/linkage/check.py) · [Yale photographs, retrieval records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

Use the [current reading book](../../../../analysis/reading-book/readings.js), derived through the [shared inventory](../../../../analysis/parallel/inventory.cjs). Take original recorded groups, including possible gaps, with no division learned from the newer trial dots. Exclude open or tentative assignments from the two groups under comparison. Preserve the expanded G13 parts together at one ink location and pool variant tags except where tested. Use consecutive straight rows with no open ending between them and omit rows with internal stops. Use the book's layout decisions for entries. Follow the [shared six development bands and reserve](../../../../analysis/reading-book/evidence/design.md), excluding scans 128–130, 132, 156, 164, 165, 171, 179 and 181 throughout. Only interior pairs on development scans outside the scored band train the model. Reserve uses all eligible development scans. The reserved pages have appeared in earlier work.

Match disjoint rows on scan and transition type, with each corresponding line length within 15 ink locations. Enumerate all such line swaps. For interior comparisons require the same recorded gap class, same status as first group on the left and last group on the right, and groups within one fragment at each gap. Draw up to four controls per site without replacement using seed 408 plus scan. This permits reciprocal comparisons. For each group take nearest and farthest ink locations from the cut, second nearest or missing, full tuple and length capped at six. Fit every pairing of left and right features by actual count minus swapped count divided by their sum plus eight. Add all 25 weights. Positive actual minus swapped score favours book order. Use 10,000 bootstrap samples of leaves with replacement and seed 408 for the reserved contrast.

| Records | Development | Reserve |
| --- | --- | --- |
| All scans by test | [Summary](../../../../analysis/reading-book/evidence/linkage/development-summary.tsv) | [Summary](../../../../analysis/reading-book/evidence/linkage/reserve-summary.tsv) |
| Common scans | [Contrasts](../../../../analysis/reading-book/evidence/linkage/development-contrast.tsv) | [Contrasts](../../../../analysis/reading-book/evidence/linkage/reserve-contrast.tsv) |
| Individual scans | [Counts](../../../../analysis/reading-book/evidence/linkage/development-scans.tsv) | [Counts](../../../../analysis/reading-book/evidence/linkage/reserve-scans.tsv) |
| Line transitions | [Groups and coordinates](../../../../analysis/reading-book/evidence/linkage/development-sites.tsv) | [Groups and coordinates](../../../../analysis/reading-book/evidence/linkage/reserve-sites.tsv) |
| Line swaps | [Margins](../../../../analysis/reading-book/evidence/linkage/development-pairs.tsv) | [Margins](../../../../analysis/reading-book/evidence/linkage/reserve-pairs.tsv) |

Run `python3 -B measure.py`, `python3 -B measure.py --reserve` and `python3 -B check.py` here. Run `python3 -m evidence.carry.previous` from the reading book directory for the original book checksum. Verify the other inputs here with `grep -v readings.js inputs.sha256 | sha256sum --check`. The current annotated edition retains the same original grouping and layout.
