# Does the writer give the ring and hook first?

24 December 2026 UTC · [Plan](plan.md) · [Counts](summary.tsv) · [First occurrences and original pixel boxes](pairs.tsv)

**No reliable direction.** On the other panels where a given opening has each ending just once, the ring and hook come first 28 times and the descending curl comes first 30 times. With firm outside divisions the result is 10 each. This gives no reason for a reader to expand an unfamiliar curl by looking only earlier in the passage.

## What changed since the earlier test

The [D39 and D42 comparison](../../../sign-analogues/writer/README.md#which-version-comes-first) used starred intervals and a different set of endings. The [f82r prediction](../predict/plan.md) gives a particular exchange to test across other openings. I excluded scans 149, 177 and 181, and compared only the first of each whole version on the same panel, using horizontal prose rows in book order. The target longer ending is G87 G63. Both controls and the target compete with the same single G75. An opening has at least three positions, without guessing whether those already stand for whole expressions.

| Longer ending | Comparisons | Longer first | Expected from counts | One each, longer first / shorter first | One each, within three rows |
|---|---:|---:|---:|---:|---:|
| Ring and projecting hook | 130 | 58 | 51.13 | 28 / 30 | 6 / 14 |
| Ring and crossed loop | 202 | 79 | 83.31 | 34 / 47 | 16 / 19 |
| Two lobes then descending curl | 469 | 277 | 249.08 | 89 / 69 | 20 / 25 |

The [first row](summary.tsv#L2) pools 49 different openings from 72 panels. A form used four times has four chances to be the first compared with a form used only once. The expectation sums the longer version’s share of occurrences in each comparison as if the two kinds of ending were shuffled among their existing locations. It does not preserve writing habits, and the samples overlap. For nearby first occurrences I give no such expectation unless each version occurs once, since reordering repeated forms can alter which pair qualifies. Pooling variants gives [34 versus 36](summary.tsv#L39) when each occurs once, [11 each](summary.tsv#L57) with firm divisions.

**The two-cup opening itself.** In [eight other panels](summary.tsv#L6), the ring and hook came first twice, exactly the rounded expectation. [No panel survives firm divisions](summary.tsv#L24). On [f96r row 2](pairs.tsv#L61) the long form at 173002005–010 comes one run before the short one at 173002015–019 with an intervening group. On [f31v](pairs.tsv#L17) the short version on the first row precedes the long version on the next. With a triangular descent added before both openings on [f11v](pairs.tsv#L5), the short and long forms sit immediately beside each other in that order. The gap between them is uncertain.

**The strongest counterexample to compulsory expansion in that order** is [f56v, physical row 14](pairs.tsv#L806), 112015014–017 followed immediately by 112015018–022, x1494–1923 y2664–2751. This different opening has just one of each on the panel, clear indexed outer bounds and the short form first. Compare [f58r row 33](pairs.tsv#L807), 115033014–020 then 115033032–037, in the other order. All these are book leads. This study makes no new photographic assignments. Prior episodes, different grammatical forms, different words or varying local patterns remain possible. The wider D33 reading remains undecided.

## Why the f96r lead is especially easy to overread

The five shorter positions start [the known eighteen-position comparison](../../../rescan/shared/README.md#longer-repetitions-and-the-earlier-four-group-test) with f100r, one of the source pages. The [earlier list](../../../rescan/shared/stretches.tsv#L2) and the [twelve-position comparison](../../../session-review/repeats/README.md#L29) already identify these sites. My [reproduction](extension.tsv#L6) confirms cuts after five and twelve on both, even retaining assigned variants. On f100r it begins inside an indexed group. Both stop inside a group, before G64 on f96r but G54 on f100r. Thus the two long passages are not two independent examples of the shorter wording. The recurrence cannot tell us whether the longer ending refers to the same thing.

Run `python3 -B analysis/reference-plan/third/direction/link.py` from the project root. This also runs [test.py](test.py). The [book export](../../../translation/corpus.py) supplies the order and readings. The [position register](../../../dictionary/10-review/visual/symbols/current/locations.tsv) supplies panel membership. Exclude open, tentative and ambiguous panel positions. Count joined locations once. Preserve split parts and G13 as a whole with slant count and return, keep assigned variants in the main comparison and pool those details only in the sensitivity check. A broad untagged G3 is not a verified shaft tip. Firm means neither outside division is marked possible. [Source manifest](../../../dictionary/10-review/corpus/sources.csv) · [Yale index](../../../../index.csv).
