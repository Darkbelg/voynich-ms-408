# Could we read an ending if we covered the ink?

24 December 2026 UTC · [Claim register](../../../../HYPOTHESES.md#ranked-assumptions) · [Plan before scoring](plan.md) · [Test](test.py) · [All denominators](scores.tsv) · [Second count](review.md) · [Local repetition](echo-scores.tsv)

**Keep the photograph. The neighbours do not reliably choose a completion.** [The Bavarian comparison](../larger/README.md) shows why the opening alone might be insufficient. One shortened form has a different completion in a dialogue and an instruction. In MS 408 we cannot use an editorial expansion to check the answer. We can first test how well we can recover *visible* writing when the beginning is supplied.

## One hit and one miss

[The photographed examples](../guess.png) give comparable openings. The examples were selected after scoring. Both guesses use other leaves, with the length of the ending withheld.

* **Top** · [f106v, line 2](../ink/106v-guess.png) · [Yale](https://collections.library.yale.edu/download/tiff/1006261). Hide the end of 190002026–030, x1493–1663 y253–357. After the triangular head and low ring the two neighbours separately predict paired shafts, a pocket with a short leg and a high hook. The most common answer would end with a crossed loop. [Reader one](../readers/2r.md) and [reader two](../readers/2s.md) see the angled foot at x1635–1658 projecting beyond the fine rise, and agree on the hook. Both question whether the preceding ring fully closes. A gap before the two shafts also makes the group division uncertain. [The same site scores twice](index-strict.tsv#L211), once with the shafts given and once without. **A simpler explanation works here. Both adjacent groups already end with the pocket and hook.**
* **Bottom** · [f82v, line 5](../ink/82v.png) · [Yale](https://collections.library.yale.edu/download/tiff/1006223). Hide the end of 150005020–024 at x1552–1698 y835–917 after the triangular head and ring. [The prediction](index-strict.tsv#L120) ends in a returning bowl. Both [first](../readers/82va.md) and [second](../readers/82vb.md) readers see the heavy crossing and fine lower-left diagonal of G54 at x1674–1694. [The parallel on f80v](../repeat.png) helps recover this appearance. Giving both whole neighbouring groups at once is a different test, and it has poor [overall results](../full/README.md).

## What the experiment measures

Use the [same three-run selection and leaf blocks](../full/find.py) as the whole-group test. Only three fully assigned non-tentative runs in a single horizontal line and segment qualify. Leave out both faces and all linked overlapping views of the target leaf. A cut leaves two or more positions at the start of the middle run. Every eligible cut with at least two further positions was tried on runs without a final G75. An answer must be a complete continuation seen elsewhere for this opening. Require unique most frequent answers among occurrences with the same whole left neighbour, then among those with the same whole right neighbour. The two must agree and it must be possible to choose one supporting leaf block per side that differs from the other. The donor sets can overlap. Compare with the most frequent ending on the opening alone, including all lengths. A tie gives no answer. For the main comparison use the supplied assignments with G13 whole, split parts kept, joined positions once and unclassified tips still unclassified. Splitting G13 could change which questions count as two positions.

| Hidden material | Eligible cuts | Answered | Context correct | Opening correct |
|---|---:|---:|---:|---:|
| Two positions | 6,681 | 138 | 61 | 48 |
| Three or more | 5,678 | 114 | 5 | 10 |
| Combined | 12,359 | 252 | 66 | 58 |
| Combined apart from G1 G87 | — | 166 | 49 | 49 |

These are questions at 228 distinct starts. With fully disjoint supporting blocks the combined result is 31 versus 26 out of 131. [The independent recount](review.md) found the entire net gain on the opening G1 G87. The default guess has length three on the two-position subset for that opening, so it cannot score there. All thirteen two-position wins on it involve G13. Pooling variants on the same 217 answered questions changes 58 against 52 to 66 against 67. [Trial divisions](trial-strict.tsv) yield 64 against 56 on 249. Even at firm boundaries the main test gives 9 against 8 out of 44. There is no dependable recovery advantage across openings.

After seeing f106v, [compare local copying](echo.py). Prefer the most frequent attested completion that is also a suffix of either immediate neighbour. Fall back to the opening alone on a tie or no such suffix. This gets 55 of 252. The neighbour prediction repeats a local ending on 52 questions. It gets 17 of those right, against 19 for the copying rule. [Individual examples](echo.tsv) and [counts](echo-scores.tsv) measure an alternative, without assuming that a scribe was copying.

## Apply the question to the curl

Replace just a final G75 in the question, leaving at least two earlier positions. Keep the same training examples. Both sides select one completion on **36 of 9,288** eligible sites, with four at firm boundaries. Three openings attract more than one prediction. Nine guesses contradict a unique default. These are **unscored suggestions**, since no expansion is known. A final G75 could also occur on a longer form, a possibility this design excludes.

One can see the conflict at [f84r 153024033](../ink/84r.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)). Both sides pick G57 followed by a crossed loop, also the default. The [closest literal match on f76v](../other.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006211)) ends in a high hook. The marked differences in shaft tips and the doubtful joined pocket on f76v argue against simply taking either answer. Neither version has an independent meaning.

Run from the root with Python 3 and the current reading book, in order, [test.py](test.py), [review.py](review.py), [echo.py](echo.py). See [retained variants](index-strict.tsv), [pooled](index-pooled.tsv) and [the inventory source register](../../../dictionary/10-review/corpus/sources.csv). Source areas and readings are given in [the photograph log](../readers.md).
