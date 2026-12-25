# Can the neighbours tell us which interior to read?

24 December 2026 UTC · [Plan before scoring](plan.md) · [All scores](summary.tsv) · [Working claims](../../../../HYPOTHESES.md#ranked-assumptions)

**I would keep both counts in searches. I could not recover them reliably from the surrounding writing.** This leaves D80 open. Two abbreviations, two fully written forms and variable spelling would all allow the observed differences. D76 and D81 concern the visible contrasts. This test adds no reading of the photographs or evidence for the expansion order in D77.

## A concrete limit

On [f76v](../../../../images/138_76v_1006211.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006211)), physical line 7, ink 138013012–040, both two-cup groups received a **lower** score for two than the one-cup group beside them. On [f108r](../../../../images/193_108r_1006264.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006264)), 193029037–047, the ranking was correct. The second group in the reverse pair at 193039043–053 has no right neighbour that qualifies. [Scores and boxes](examples.tsv#L17) · [Earlier image readings and disputed tips](../../fifth/readers.md#both-orders-on-one-page). These examples contain adjacent repetitions. They were set aside with their opposite pages before the test.

On [f103r](../../../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254)), compare [183032025–029](sites.tsv#L896) and [183038019–024](sites.tsv#L905). Both are the sixth indexed group in their lines. The next four positions agree in the book. The left surroundings led to [the wrong choice](predictions.tsv#L92). The shafts are unclassified as to tip and a space before each group is uncertain.

## What transferred between leaves?

Learn which neighbours favour two cups when a triangle precedes the ring. Try that rule when the opening is just a ring before the shafts. For each eligible pair on different lines of one scan the test knows one has one cup and one has two. Credit a higher score for the latter, half for a tie, then average per scan. This is easier than guessing a single missing count. A fixed preference for a page, subject or hand scores 50%. The [earlier test](../../../reading-book/evidence/cupnumber/scores.tsv#L30) learnt separately for each opening. Here the opening changes between training and test.

| Training and test | Pairs | Wins | Ties | Scans | Mean credit |
|---|---:|---:|---:|---:|---:|
| [Triangle to plain ring](summary.tsv#L2) | 94 | 58 | 0 | 21 | 64.1% |
| [Also match thirds of the line](summary.tsv#L14) | 33 | 18 | 0 | 11 | 51.0% |
| [Plain ring to triangle](summary.tsv#L26) | 222 | 96 | 5 | 23 | 47.4% |
| [Plain ring to plain ring](summary.tsv#L50) | 94 | 46 | 0 | 21 | 56.4% |
| [Omit G64 in the test ending](summary.tsv#L74) | 63 | 13 | 0 | 8 | 27.4% |
| [Allow adjacent echoes in both samples](summary.tsv#L98) | 476 | 263 | 0 | 33 | 50.2% |
| [Trial divisions](summary.tsv#L122) | 94 | 56 | 0 | 21 | 62.9% |
| [Restore the triangle across changed counts](summary.tsv#L146) | 96 | 72 | 0 | 19 | 77.3% |

The primary comparison favoured two in the right place on both pool and starred pages, at 66.8% and 64.1% mean credit respectively. Yet [69 of 999 shuffles](shuffles.tsv) matched or beat the overall result. It fell short of the planned 65.5% threshold. Matching thirds left 52.2% and 50.0% in those sections, against 62.9% overall for position alone on the reduced sample. Changing the sample could account for the difference. In the [positive control](summary.tsv#L149) the left neighbour still helped choose the triangle when training on one cup and testing on two. This repeats [earlier evidence](../../../reading-book/evidence/attach22/README.md) for a predictable opening.

Only 76 of the 139 eligible test sites entered a pair. [Scan 154](pages.tsv#L13) supplies 44 of 94 comparisons. Pairs reuse sites. In 93 of the 94 both shaft tips lack a classification, so matching recorded tips cannot isolate handwriting effects. Only four pairs have clear indexed divisions on both sides of both targets. The results describe assignments in the book. They cannot distinguish language from a writing habit.

## When both neighbours match exactly

A descriptive check after scoring kept the recorded variants. Among the 139 plain-ring cases there was **no pair on different leaf blocks** with both entire neighbours and the recorded tip the same. In the triangle opening there were [four such pairs without adjacent echoes](witnesses.tsv#L12). One changed the count.

* [f77v](../../../../images/140_77v_1006213.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006213)), [140011011–024](sites.tsv#L363), x1345–1889 y1416–1531, has one cup between the shafts and lobes.
* [f79r](../../../../images/143_79r_1006216.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006216)), [143035008–022](sites.tsv#L447), x730–1314 y2454–2556, has two in the book. The gap before the central group is less secure.

The [earlier whole-group comparison](../../fourth/full/questions.tsv#L1757) already lists these passages among broader matches. Both central left tips are unclassified in the book. Subsequent independent [first](../readers/alpha.md) and [second](../readers/beta.md) readings distinguish a free point on f77v from a loop on f79r. The trial divisions preserve [this pair](witnesses.tsv#L30). A repeated context can thus admit both counts in the related opening. This gives no independent wording for either. I would reopen D80 if two identifiable full expressions separately predicted the two shorter ones on further leaves.

## Reproduction

From the repository root run `python3 -B analysis/reference-plan/sixth/context/check.py`. [Code](check.py) · [Sites with ink, variants and boxes](sites.tsv) · [Predictions](predictions.tsv) · [Matched pairs](matched.tsv) · [Per scan](pages.tsv) · [Linked photograph sources](sources.tsv). The [book export](../../../translation/corpus.py) keeps G13 whole, split parts distinct and joins counted once. The [leaf blocks](../../fourth/full/find.py) keep overlapping views and opposite sides together. The predictor pools variants, compares the full neighbouring run and the nearest one and two positions on each side and omits the entire test block. It uses no width or count of the hidden positions. A neighbour containing G3 immediately followed by G296 is an echo for this exclusion. The reading book SHA-256 was `b8da9ffaa100f5b52be6cc685279683d17e356df84ae57307c8f2d4d1b8fa5d0`. No new external sources or visual readings.
