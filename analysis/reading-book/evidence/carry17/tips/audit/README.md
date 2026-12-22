# Independent check of the left tip

I would keep both possible cuts before the ring and before the triangle open. The longer beginning predicts more free tips on all four comparison pages. It adds little predictive information on the clearest examples missing from the older catalogue. Even a reproducible association might reflect the extra stroke or space required to write a return. This test does not identify a word or recover a sentence.

I ran the [plan](../../../../../../analysis/reading-book/evidence/carry17/tips/plan.md) from edition 16 and the two readers’ reports per site. This was an independent numerical check without new visual readings. I grouped split parts at one ink location, kept G13 whole and searched for the stated four-site ending between provisional internal book spaces. All 142 sites and left edges agree with the [index](../../../../../../analysis/reading-book/evidence/carry17/tips/index.tsv). Within each area I matched four successive reported left edges to the four book positions by minimum total absolute pixel difference, without using sign names. I required agreement on a definite tip within 10 px. The threshold discards no otherwise definite pair. All 284 tip readings, 142 clarity decisions, remainder agreements, row thirds and spacing classifications agree with the [other analysis](../../../../../../analysis/reading-book/evidence/carry17/tips/observations.tsv). The readers agree on 89 free tips and 44 returns. Nine remain open.

## Free tips among agreed readings

Parentheses give additional open sites. The [counts](../../../../../../analysis/reading-book/evidence/carry17/tips/audit/counts.tsv) use bare, ring and tri for these columns. The three leaves limit independent replication.

| Folio | Neither | Ring | Triangle and ring |
|---|---:|---:|---:|
| 78r | 4/5 (+1) | 3/6 | 9/10 (+1) |
| 78v, lead | 1/2 | 4/6 (+1) | 10/12 |
| 84r | 0/4 | 4/10 (+1) | 12/18 |
| 84v | 3/5 | 7/9 (+1) | 8/8 |
| 108r | 2/2 | 11/20 (+2) | 11/16 (+2) |

On the four pages beyond the lead, 40/52 against 25/45 gives a raw difference of 21.4 percentage points. Weighting each page by the product of the group sizes divided by their sum gives 23.1 points. Comparing ring alone with neither gives only 0.7 points adjusted. Excluding both sides of leaf 78 gives 19.8 points for adding the triangle. Reader 1 alone gives 22.4 and reader 2 gives 21.3 on the four pages. Assigning every open tip against the predicted effect leaves 15.1 points.

At 154010008, book x 832, both reports put the ring at 830 and the tip at 838. Taking the nearest x alone drops that return and leaves 21.4 adjusted points. See [reader 1](../../../../../../analysis/reading-book/evidence/carry17/tips/set154_1/1.tsv), [reader 2](../../../../../../analysis/reading-book/evidence/carry17/tips/set154_1/2.tsv), [local f84v](../../../../../../images/154_84v_1006227.tif) and [Yale f84v](https://collections.library.yale.edu/download/tiff/1006227).

## Where the prediction weakens

The spacing rule requires both exterior gaps at least 15 px and each internal gap below 15 px. It gives 22.1 points. Requiring both readers to confirm all three following sites gives 20.0. Excluding the [prior catalogue](../../../../../../analysis/dictionary/10-review/visual/g3/catalogue.tsv) gives 13.8. Requiring all three checks leaves 12/19 against 16/25, or −2.9 adjusted points. Matching both exterior neighbours and position by row third on the original comparison gives 7.5 points across 31 eligible sites. Matching within the same row gives 7.9 across 23. These small subsets cannot exclude a real effect.

A direct reversal survives all three checks on [local f84r](../../../../../../images/153_84r_1006226.tif) · [Yale f84r](https://collections.library.yale.edu/download/tiff/1006226). Both sites are in the middle third between G75 and G5. At 153006022, box (1059,1114)–(1100,1173), both readers record a free tip after the ring alone ([first](../../../../../../analysis/reading-book/evidence/carry17/tips/set153_1/1.tsv), [second](../../../../../../analysis/reading-book/evidence/carry17/tips/set153_1/2.tsv)). At 153020026, box (1205,2326)–(1261,2383), both record a return with the triangle ([first](../../../../../../analysis/reading-book/evidence/carry17/tips/set153_2/1.tsv), [second](../../../../../../analysis/reading-book/evidence/carry17/tips/set153_2/2.tsv)). The distance from ring right edge to cup left edge is 34 and 36 px respectively.

Matching that distance in 10 px bins across the four pages retains 21.1 points. It measures room without using the tip's own box, but it does not measure effort. On fresh leaves, compare the same ring and shafts after equally wide alternative beginnings, with and without a clear intervening gap, holding row position, hand and space around the shafts fixed. A general shortening under crowding or after any extra strokes favours pen economy. A triangle-specific effect confined to intact endings would justify a stronger test. Predict the following independent group from the tip within identical beginnings and compare held-leaf accuracy against the same prediction using geometry alone. Only improved contextual predictions would start to distinguish linguistic structure from handwriting.

## Reproduction

Run `python3 -B ./analysis/reading-book/evidence/carry17/tips/audit/check.py`. The [script](../../../../../../analysis/reading-book/evidence/carry17/tips/audit/check.py) records [site matches](../../../../../../analysis/reading-book/evidence/carry17/tips/audit/aligned.tsv), [source paths and verified checksums](../../../../../../analysis/reading-book/evidence/carry17/tips/audit/sources.tsv) and [effects](../../../../../../analysis/reading-book/evidence/carry17/tips/audit/effects.tsv). In effects, held omits f78v. All matches include page. Support counts only sites with both beginnings represented in their stratum. Group totals are before this restriction. Delta is the weighted difference as a fraction. The one-sided exact tail p_ge conditions on counts per stratum and assumes exchangeable tips. The primary value 0.014 is descriptive given repeated sequences, related pages and selection of the family. Sensitivities are exploratory.
