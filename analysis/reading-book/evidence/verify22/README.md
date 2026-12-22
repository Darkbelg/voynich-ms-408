# Independent test of longer matches beside missing ink

**Matching all seven places gives no dependable advantage over matching three.** Longer matches sometimes recover the correct length where shorter ones fail, and more often lose a correct answer. This test establishes no new reading or meaning.

I ran the [plan](../../../../analysis/reading-book/evidence/flank22/plan.md) independently from the [edition and fragment rules](../../../../analysis/reading-book/evidence/flank22/base.py). The pattern comes from [f108v](../../../../images/194_108v_1006265.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006265)), ink 194040008–014, pixels (955,2447)–(1149,2545). All scores exclude its entire leaf, scans 193 and 194. These results concern the frozen book assignments. I did no new visual classification.

## Results

With no opposite context, every method predicts the same three sites at every eligible start in a direction. The right prediction is correct 832/3,213 times and the left prediction 832/2,667 times. These count the same six-site matches in reverse. On the original reserve the figures are 126/417 and 126/488. Even at depth seven the methods tie at 63/221 and 99/194.

With two firm opposite sites, the table counts exact recoveries, including length. The main training pool excludes the test leaf only. The last two rows supply the true length to all methods.

| Mask and direction | Tests | Fixed three | Longest | Longest with five examples or fallback |
|---|---:|---:|---:|---:|
| All right | 9,284 | 3,416 | 3,379 | 3,395 |
| All left | 7,865 | 3,108 | 3,053 | 3,085 |
| Seven right | 633 | 235 | 219 | 226 |
| Seven left | 578 | 310 | 286 | 298 |
| Reserve right | 1,200 | 485 | 483 | 480 |
| Reserve left | 1,435 | 543 | 534 | 537 |
| Length given right | 9,284 | 4,962 | 4,826 | 4,907 |
| Length given left | 7,865 | 4,504 | 4,446 | 4,536 |

At depth seven the longest match wins 23 right masks and loses 39 compared with three sites. It wins 14 and loses 38 on the left. Dropping any one test leaf from the tally leaves both deficits intact. All three mask lengths can be scored at 2,975 right and 2,567 left starts. In these subsets the longest match still trails the short one by 41 and 56 exact recoveries. Masks at the same start overlap.

After excluding all reserve and discovery leaves from training, the five-example rule gains 16 left recoveries over fixed three across 7,865 masks. On the original reserve in this same run it loses one (538 against 539). In the main run the short model guesses the correct length in 5,210 right and 4,722 left tests. The longest gets 5,090 and 4,665. Supplying the length helps much more consistently than increasing context.

## Same banks, different gap lengths

These passages have identical seven sites before the mask and identical two sites beyond it. Both choices of length occur in the book.

* [f75r](../../../../images/135_75r_1006208.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006208)), ink 135069031–040, pixels (1811,2091)–(2152,2178). For 135069038 the seven-site prediction recovers one site with 10 of 59 training votes. Matching three sites instead predicts a three-place stretch with 119 of 800 votes.
* [f82v](../../../../images/150_82v_1006223.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006223)), ink 150001013–024, pixels (1308,592)–(1660,712). At 150001020–022 the short match correctly recovers three sites with 123 of 799 votes. Seven sites again predict one place with 10 of 56 votes.

I independently selected the [18 unresolved blocks](../../../../analysis/reading-book/evidence/verify22/unknown.tsv) and checked their boundaries against the [packet list](../../../../analysis/reading-book/evidence/flank22/blocks.tsv). In the main masked lookup, three-site matches predict the indexed number of places in nine blocks. Both longer rules match that count in five. The physical index may itself split or combine signs. The four-place block at 184004002–005 exceeds the candidate range. None of these comparisons scores a genuine hole as correct.

## Reproduction

Run `python3 -B analysis/reading-book/evidence/verify22/check.py` from the project root. The [script](../../../../analysis/reading-book/evidence/verify22/check.py) reads the [book data](../../../../analysis/reading-book/readings.js) through the edition loader. The frozen SHA-256 is `0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84`. The [photograph register](../../../../analysis/reading-book/evidence/fresh18/scans.tsv) gives local files, URLs, retrieval dates and checksums by scan.

Count one physical site at a time, keeping G13 whole, variant labels distinct and multiple parts at one location together. Stop at a fragment edge or unassigned place. Reverse the order of sites for leftward prediction and break frequency ties by lexical order before restoring natural order. Every valid mask of one, two or three sites contributes a training example if the next two sites are assigned. A missing longer window does not remove a shorter one. Only the unresolved lookup permits a shorter opposite bank. The five-example rule uses the longest depth meeting the threshold, defaulting to three.

* [Known cases](../../../../analysis/reading-book/evidence/verify22/known.tsv.gz) and [unresolved lookups](../../../../analysis/reading-book/evidence/verify22/unknown.tsv) use natural order for machine-readable fields. The fields ending in `d`, `n` and `votes` give depth used, available examples and votes for the winner. Empty guesses are abstentions. In unresolved rows `length` is the indexed block width, including for `next` where the forecast always covers three sites.
* [Summary](../../../../analysis/reading-book/evidence/verify22/summary.tsv) separates `next` (three sites with no opposite bank), `mask` (unknown length) and `given` (true length supplied). The `other` training pool excludes each test leaf. The `restricted` pool also excludes reserve and discovery. Each abstention counts as a miss. Gains and losses compare individual results with fixed three. Select one split and subset at a time to avoid double counting.

Run `python3 -B analysis/reading-book/evidence/verify22/compare.py` to repeat the [output comparison](../../../../analysis/reading-book/evidence/verify22/compare.py). Guesses, depths, training counts and votes for the winners agree for all 184,232 predictions in the [23,029 known tests](../../../../analysis/reading-book/evidence/flank22/test.tsv) and 288 predictions across [36 unresolved lookups](../../../../analysis/reading-book/evidence/flank22/predicted.tsv). The comparison includes both training pools and the fixed-three baseline with length supplied.
