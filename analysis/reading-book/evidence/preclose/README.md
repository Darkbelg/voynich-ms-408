# Does an ending survive hiding the last ink site?

**There is a weak lead at row ends. I would leave internal stops unchanged.** Three sites just before the last one help rank proposed entry ends against continuations. The advantage disappears on the tightest reserved comparisons. Inside rows, these endings and independently recurring openings coincide no more often than expected from their frequencies. We still cannot locate the end of a statement.

## Which row ends an entry?

On each scan compare two rows differing by at most five ink sites, 100 px in right edge and 100 px in span from first box to last. Count sites from the right, with the last site numbered 1. Predict from the frequencies of forms at each position on other scans. Scores are percentages of correct rankings, giving half credit to ties and equal weight to scans.

| Comparison | Scans | Pairs | Sites 2–4 | Sites 5–7 | Last site alone | Shorter span | Next opening |
|---|---:|---:|---:|---:|---:|---:|---:|
| Development | 37 | 770 | 54.3 | 46.9 | 56.0 | 54.1 | 82.5 |
| Reserve | 9 | 58 | 66.9 | 41.8 | 48.1 | 55.6 | 95.6 |
| Reserve, both rows known to follow continuations | 9 | 46 | 63.9 | 44.9 | 49.5 | 54.5 | 95.4 |
| Reserve, within two sites and 50 px on both dimensions | 5 | 8 | 70.0 | 70.0 | 45.0 | 50.0 | 100 |

The [planned comparison](../../../../analysis/reading-book/evidence/preclose/plan.md) passed narrowly. Sites 2–4 beat sites 5–7 on 17 development scans and lost on 10, with 10 ties. On reserve they won on five, lost on one and tied on three. Only 13 distinct entry ends contribute to those 58 pairs. With sites 2–3 versus 5–6 the advantage reverses, from 59.7 versus 50.5 on development to 42.0 versus 50.1 on reserve. Residual length differences and ordinary first-row patterns remain plausible explanations. The [earlier five-site score](../../../../analysis/reading-book/evidence/closing.py) gives 52.8 on these reserved pairs, close to the [earlier 53.5 on 72 pairs](../../../../analysis/reading-book/evidence/closing.tsv#L8). The strong opening result fits the [first-row study](../../../../analysis/reading-book/evidence/syntax/README.md).

- [f52v rows 6 and 13](../../../../analysis/reading-book/evidence/preclose/matched.tsv#L775) both have 17 sites. The rule correctly prefers row 6, ink 104006014–016 at x1510–1622 y867–942, over 104013014–016 at x1493–1576 y1532–1565. Row 6 is 37 px longer. [Local TIFF](../../../../images/104_52v_1006177.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006177) · [Record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L105)
- [f80r rows 32 and 33](../../../../analysis/reading-book/evidence/preclose/matched.tsv#L779) both have 35 sites. The rule picks row 32, ink 145022032–034 at x1695–1790 y1642–1685, over the proposed end at 33, ink 145023032–034 at x1615–1782 y1683–1761. Their right edges differ by 15 px. [Local TIFF](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218) · [Record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L146)

## One internal candidate

Apply the [previous recurrence test](../../../../analysis/reading-book/evidence/compare.py) skipping the site immediately left of the gap. Each exact triple must occur at least three times at proposed entry transitions and more than twice as often proportionally as at ordinary wraps and at 20–150 px internal gaps. Require both triples within their respective fragments.

At [f20v row 5](../../../../analysis/reading-book/index.html#40/40005020/0), ink 40005017–023 spans x1479–1802 y910–1034. Skip 40005020 immediately before the 21 px gap. The left triple occurs at three of 407 training ends and the right at six. They never coincide at one training end. [Counts](../../../../analysis/reading-book/evidence/preclose/hits.tsv#L514) · [Local TIFF](../../../../images/040_20v_1006113.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006113) · [Record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L41)

This is the sole overlap among 54 closing and 58 opening hits at 2,823 reserved gaps. As a follow-up check, uniformly redistributing opening hits among gaps within each scan gives 1.56 expected overlaps. Development gives four against 5.00 expected. A specific pairing that recurs above this baseline on other leaves would warrant a closer look. [Internal totals](../../../../analysis/reading-book/evidence/preclose/internal.tsv) · [By scan](../../../../analysis/reading-book/evidence/preclose/gaps.tsv)

## Reproduction

From `analysis/reading-book` run `python3 -B -m evidence.preclose.test`. [Code](../../../../analysis/reading-book/evidence/preclose/test.py) · [Summary](../../../../analysis/reading-book/evidence/preclose/summary.tsv) · [Scan results](../../../../analysis/reading-book/evidence/preclose/scans.tsv) · [Book](../../../../analysis/reading-book/readings.js)

Reuse the [six development bands and reserve](../../../../analysis/reading-book/evidence/design.md). Earlier studies already scored reserve. Exclude overlapping parts and 129–130. Use [the transition rules](../../../../analysis/reading-book/evidence/model.py), count joined sites once, expand G13 within its site and pool variants. For row scores require at least 11 sites and seven complete final sites in one fragment. Sum log frequency ratios at the tested positions with the original smoothing. The opening and old five-site comparisons use the original model trained on the same scans. For recurrence only the six scored sites need definite readings. Examples are index lookups selected after scoring. No new visual judgments.
