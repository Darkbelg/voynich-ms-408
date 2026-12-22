# Can the next line restore an entire missing group?

**I would keep the sentence divisions open.** On the 21 pages studied, knowing the next opening did not improve the predicted probability of the last group before an ordinary line turn. It did not reliably separate those turns from turns before stars either. The same test does pick up information inside lines. That gives us a reason to compare neighbours within a line when filling a gap. It gives no reason to require a sentence end at every turn.

## What was hidden

Use [edition 20](../../../../analysis/reading-book/readings.js), the [physical star alignments](../../../../analysis/reading-book/evidence/twosides19/alignment.tsv) and the [original photograph records](../../../../analysis/reading-book/evidence/twosides19/sources.tsv#L172). The indexed lines on these scans agree with edition 18 used for alignment. The earlier alignment retains 192 of 299 recorded stars. Exclude ambiguous rows and both contenders for uncertain stars. An ordinary turn means no aligned star under this rule. The earlier sentence labels are never predictors.

Hide the whole closing group including its length. Give the model the last two available sites before it in the same fragment, turn type and a 100 px band of available room from the rightmost preceding box to the scan's 90th percentile right edge. The highest band pools 400 px and above. This page estimate includes the hidden row in its reference distribution. Neither the closing group's measured width nor the final blank is a predictor. Compare against the same model with the next opening visible. Score the probability of the exact sequence of physical sites including where to stop. The model generates sites backwards. A gain of one bit means twice the probability assigned to the observed sequence.

## Results in bits per group

Each scan has equal weight. The 95% intervals resample 12 physical leaves together 5,000 times, holding the fitted predictions fixed. The following [sensitivity test](../../../../analysis/reading-book/evidence/edges21/calibrate.tsv) gives equal weight to the predictions with and without the real opening. I tried this after finding that the full model was overconfident even inside a line.

| Divisions | Inside a line | Ordinary | Before a star | Ordinary minus starred (95% interval) |
|---|---:|---:|---:|---:|
| Book | +0.129 (5,007) | −0.044 (380) | −0.023 (75) | −0.022 (−0.076 to +0.040) |
| 15 px | +0.080 (3,082) | −0.033 (256) | −0.027 (53) | −0.006 (−0.053 to +0.048) |

* With only 10% weight on the real opening the gains inside a line remain +0.050 and +0.034 bits. Neither type of turn gains as much as 0.005 bits in either direction. At [full weight](../../../../analysis/reading-book/evidence/edges21/scores.tsv) ordinary turns lose 0.215 and 0.148 bits. Stars lose 0.079 and 0.072. A loss can result from unreliable estimates and does not show that neighbouring groups are unrelated.
* Match each star to ordinary turns on the same scan with pre-mask room within 100 px, excluding overlapping rows. At half weight the contrast is −0.026 bits for 35 matched stars and +0.013 for 23. Restricting full-weight predictions to the same groups under both rules, or to groups seen at least ten times in training, leaves both intervals spanning zero.
* [Six smaller samples](../../../../analysis/reading-book/evidence/edges21/scarcity.tsv) test whether the interior advantage requires thousands of examples. Randomly assign interior pairs to two pools matching the counts of each turn type on each scan. Fit separate opening counts per pool, leaving the remaining interior pairs available for general sequence counts. At half weight the ordinary-sized samples gain 0.053 bits on average with book divisions and 0.025 at 15 px, positive in six and five samples respectively. The star-sized samples range from −0.056 to +0.078 and −0.008 to +0.108. Small samples and the different forms used at line edges could hide a real link. [Sampling code](../../../../analysis/reading-book/evidence/edges21/scarcity.py)
* [Exchange two actual openings](../../../../analysis/reading-book/evidence/edges21/controls.tsv) within a scan and turn type. At ordinary turns with available room within 100 px, true openings score −0.005 and −0.016 bits against exchanged ones in 2,098 and 887 comparisons. Fixing both facing assignments instead leaves 146 and 69 comparisons with no advantage for true openings. The strongest contrary result is at stars. At 15 px, 14 room-matched exchanges on four leaves favour the actual openings by 0.111 bits (0.041 to 0.215). The book estimate on 52 exchanges is +0.073 (−0.090 to +0.186). Just one room-matched starred exchange keeps all four groups under both rules. This may deserve another look, especially if more stars can be aligned independently.

## A success and a failure on f104r

These are deliberately selected extremes found through the book, with no new photograph reading. Both rules give the same four groups in each exchange. See [the original colour photograph](../../../../images/185_104r_1006256.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006256) and [source record](../../../../analysis/reading-book/evidence/twosides19/sources.tsv#L174).

| Ordinary turn | Last group and box | Opening and box |
|---|---|---|
| [12–13](../../../../analysis/reading-book/evidence/edges21/book-turns.tsv#L62) | 185012047–051 (2254,910)–(2449,1025) | 185013001–006 (399,1031)–(599,1074) |
| [19–20](../../../../analysis/reading-book/evidence/edges21/book-turns.tsv#L68) | 185019052–054 (2305,1475)–(2401,1530) | 185020001–005 (424,1463)–(572,1557) |
| [16–17](../../../../analysis/reading-book/evidence/edges21/book-turns.tsv#L66) | 185016048–051 (2266,1230)–(2395,1323) | 185017001–008 (409,1275)–(639,1367) |
| [24–25](../../../../analysis/reading-book/evidence/edges21/book-turns.tsv#L73) | 185024045–050 (2218,1738)–(2379,1823) | 185025001–003 (377,1821)–(506,1874) |

The first pair favours the true openings by [2.24 bits](../../../../analysis/reading-book/evidence/edges21/book-swaps.tsv#L523) or [1.98 bits](../../../../analysis/reading-book/evidence/edges21/px-swaps.tsv#L253) per closing group at full weight. The second favours **exchanging** them by [3.11 bits](../../../../analysis/reading-book/evidence/edges21/book-swaps.tsv#L557) or [2.28 bits](../../../../analysis/reading-book/evidence/edges21/px-swaps.tsv#L287). The two available widths differ by 61 and 56 px respectively.

## Reproduction

Run from the [reading book directory](../../../../analysis/reading-book).

```sh
python3 -B -m evidence.edges21.test
python3 -B -m evidence.edges21.calibrate
python3 -B -m evidence.edges21.scarcity
```

[Extraction](../../../../analysis/reading-book/evidence/edges21/data.py) retains straight, consecutive, eligible lines. Within a fragment use book spaces or box gaps of at least 15 px. Keep both groups at 2–8 physical sites, requiring resolved assignments and bordering and internal gaps from −25 to 150 px. Book seams left open remain joined and are counted. G13 is expanded within a single site, variants retained and joined locations counted once. Interior pairs exclude both fragment ends. The 15 px check still uses the same inventory and boxes. These pages have already been studied.

[Prediction](../../../../analysis/reading-book/evidence/edges21/test.py) excludes the physical leaf and all reserved leaves from training. The alphabet includes the observed site types without their test frequencies. Smooth counts over previous generated sites, length, role, space and left context, then over the first site, first two sites and whole opening by role. Stop is forbidden before two sites and compulsory after eight. To hide the opening, average the complete-group probabilities over all training openings of that role, using 48 sampled openings for interiors. Comparing to the earlier intermediate estimate before any opening counts, stored as `raw`, would mistake the additional fitting of role frequencies for a benefit from the true opening. The `beyond` control skips the first prediction and removes the opening's first site, conditioning subsequent steps on the observed final site. The `transfer` control learns the opening association from interiors. The [mixture check](../../../../analysis/reading-book/evidence/edges21/calibrate.py) mixes probabilities before taking logarithms.
