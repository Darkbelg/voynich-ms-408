# How often would shuffled pairs match?

24 December 2026 · [Question and plan](scheme.md) · [Earlier counts](../../review/opportunities.tsv) · [All scores](summary.tsv) · [Method](shuffle.py) · [D54 and D55](../../../../HYPOTHESES.md#ranked-assumptions)

**Shuffling frequently reproduced the three firmer pairs.** Even before checking the photographs, their number provides little evidence that one final curl can close two abbreviations. The comparison [on f43v and f23v](../../review/README.md) remains useful for studying the shapes. The [f53v objection](../../review/readers.md#early-pages) still matters. I deliberately retained its original book assignment to test the count that suggested the hypothesis.

| What a match requires | Observed | Median over 1,999 shuffles | Middle 95% of shuffles | Shuffles at or above observed |
|---|---:|---:|---:|---:|
| [First curl removed](curl-right.tsv), 814 pairs | 20 | 15 | 9–21 | 191 |
| Same, firm boundaries throughout | 3 | 2 | 0–4 | 514 |
| [First curl removed, match both lengths](curl-both.tsv) | 20 | 17 | 12–23 | 373 |
| Same, firm boundaries throughout | 3 | 3 | 1–5 | 1,317 |
| [First curl absent from the outset](plain-right.tsv), 1,043 pairs | 17 | 10 | 6–15 | 18 |
| Same, firm boundaries throughout | 0 | 0 | 0–1 | 1,999 |
| [First curl absent, match both lengths](plain-both.tsv) | 17 | 11 | 7–16 | 28 |
| Same, firm boundaries throughout | 0 | 0 | 0–1 | 1,999 |

The final four rows are an important check. Real adjacent groups can have an advantage over shuffled neighbours even when their combination changes no sign. All 17 of those examples depend on at least one uncertain boundary. Ordinary differences in spacing or the way the index is divided could account for them. The samples have different starting conditions. Comparing their individual tail counts is not a test of the difference between samples.

### What stayed fixed

The [visual book](../../../parallel/inventory.cjs) supplied 9,141 comparable horizontal runs on scans 4–113. I used the same conditions as the [previous screen](../../review/check.py), including its same-segment and same-row rule, counting joins once, retaining split parts, pooling variants and keeping G13 whole. The program checks every pair of original locations against [the earlier records](../../review/sites.tsv) for both rows where a single run has no inner curl. The lookup set of single runs is fixed. Each match must have at least one such run on a different scan from the source pair. The firm subset excludes any comparison involving a possible gap at any run boundary. A firm assignment is still an editorial judgment.

The unit shuffled is a distinct ordered pair. Keep the first piece and all its original source sites. Propose exchanging second pieces between pairs with equal second length, occurrence count and number of firm occurrences. This preserves the frequency of each piece both across distinct pairs and across occurrences, as well as both lengths for each opportunity. No proposal can create duplicate pairs. The stricter comparison also requires the two first lengths to be equal, preserving which first lengths each second piece meets. Each pair counts once regardless of how many locations match.

### Reproducing the control

Run `python3 -B analysis/reference-plan/second/null/shuffle.py` from the project root. [Summary](summary.tsv) lists random seeds and numbers of proposals. All locations, source scans and eligibility decisions stay fixed on the first piece. Under the null, admissible assignments of second pieces to slots are exchangeable. Each proposal chooses a random eligible slot and another slot in its block, allowing no change. Proposals and their reversals have equal probabilities. Rejected moves stay in place. Starting from the observation, run six proposals per eligible slot to generate a common intermediate assignment. From there run 1,999 independent walks of equal length. By symmetry, under the null the observation is distributed like another endpoint conditional on that intermediate assignment. The table shows raw numbers of endpoints and empirical quantiles. The columns `ge_plus_one` and `le_plus_one` include the observation in the respective tails. They are conditional comparisons, not probabilities that the proposed reading is correct.

The primary control changes a median 755 of 814 pairings. One of the 20 observed hits stayed fixed across draws, none of the three firm hits did. The biggest limitation is the loss of local dependencies. A second piece may be typical of one page, line position or partner for reasons unrelated to abbreviation. The original book's segmentation affects both source pairs and the lookup set. This test reuses the same pages and cannot validate a meaning. Evidence would change if a rule predicted unseen substitutions in independent contexts with the details and boundaries confirmed from the ink.
