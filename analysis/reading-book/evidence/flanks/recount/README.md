# Independent count of matched four-site windows

The two outside sites help predict one another when all three gaps are below 20 px. The result gives us a reason to check a proposed restoration against the whole four-site sequence. It cannot tell us whether the sequence is one word or supply a translation. I have made no new visual identifications.

## Results

Each entry gives the average score as a percentage and the number of contributing scans in parentheses. A score of 50% is chance. A dash means no comparisons. **N** covers −25 through 19 px and **W** covers 20 through 150 px, read from left to right. These codes describe the horizontal gaps between boxes. They do not transcribe signs or establish word spaces.

| Gaps | Development | Reserve | Ten extra scans |
|---|---:|---:|---:|
| NNN | 58.62 (152) | 55.75 (25) | 56.23 (10) |
| NNW | 53.65 (150) | 54.06 (25) | 61.24 (10) |
| NWN | 51.41 (149) | 51.10 (24) | 30.20 (10) |
| NWW | 58.33 (8) | — | — |
| WNN | 52.72 (150) | 55.08 (25) | 45.41 (10) |
| WNW | 46.02 (66) | 51.27 (15) | 85.00 (4) |
| WWN | 37.50 (4) | 0.00 (1) | — |
| WWW | — | — | — |

The [full results](../../../../../analysis/reading-book/evidence/flanks/recount/results.tsv) include counts and 95% bootstrap intervals. The [paired differences](../../../../../analysis/reading-book/evidence/flanks/recount/contrasts.tsv) use only scans with comparisons in both classes. With all gaps narrow, the score exceeds that with a wide central gap by 7.17 percentage points in development (3.79 to 10.50), by 4.90 in the reserve (−1.96 to 12.13) and by 26.03 on the ten extra scans (8.70 to 43.21). None of the four reserve differences excludes zero. The ten extra scans score unusually poorly with a wide central gap. Eight of ten score below half. This difference is too unstable across samples to use for moving a particular division.

The [individual scans](../../../../../analysis/reading-book/evidence/flanks/recount/scans.tsv) show why the 85% result deserves caution. Across the extra scans with two wide flanks the four scores are 3/3 on scan 12, 1/1 on 58, 6/15 on 64 and 2/2 on 72. Giving every comparison the same weight would yield 12/21. Only scan 64 supplies more than three comparisons and there the preferred arrangement loses. Even with all three gaps narrow, scan 18 gives 14 wins, one tie and 32 losses.

The all-narrow class has 48,988 development windows against 14,085 with a wide central gap. The more common class can benefit from more precise frequency estimates. A higher score could reflect that difference, repeated passages or local preferences in writing. An equally supported comparison on further independent passages could better distinguish these possibilities. The extra scans are held out of fitting here. Their selection alone gives no assurance that earlier research never used them.

## Reproduction

The [independent script](../../../../../analysis/reading-book/evidence/flanks/recount/audit.py) reads the [tenth edition](../../../../../analysis/reading-book/readings.js) directly, following the [design](../../../../../analysis/reading-book/evidence/flanks/design.md). The input SHA-256 was `cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210`. Run the following in the [reading book directory](../../../../../analysis/reading-book).

```sh
python3 -B -m evidence.flanks.recount.audit
python3 -B -m evidence.flanks.recount.check
```

I kept entire straight rows except detached rows and rows with internal breaks. I dropped the ten excluded scans, kept first and last positions, and stayed within each segment. G13 is expanded. All parts of one physical site stay together as an ordered tuple of group numbers, pooling variants. The box spans all parts. A tentative or unknown part invalidates that site and every window through it.

Each unordered pair of windows on different rows of one scan must match in both middle sites and all three gap classes. The two left sites must differ and the two right sites must differ. Cross-side repetitions are allowed in this primary comparison. Frequencies count four-site tuples separately for each gap pattern. Compare the product of the two observed frequencies with the product after exchanging the right sites. The script uses twice each count plus one, equivalent to adding half to each count. Exact ties receive half credit. Scores average first over comparisons within a scan and then over contributing scans. Reuse of a window in many comparisons does not create independent observations. The intervals resample scan scores or paired differences 10,000 times with replacement at fixed fitted counts, using seed 408. They are descriptive and unadjusted for multiple comparisons.

The 153 development scans supply 90,751 windows. For each development scan I removed its entire band from these counts. Reserve and extra scores use all 90,751 windows. Neither holdout contributes to any fit. Scan 101 belongs only to the extra sample. The [separate check](../../../../../analysis/reading-book/evidence/flanks/recount/check.py) confirmed all 110,109 windows in order against [the earlier selection](../../../../../analysis/reading-book/evidence/distances/find.py) and [the book row and fold logic](../../../../../analysis/reading-book/evidence/model.py), including sample membership with the ten extra exclusions.
