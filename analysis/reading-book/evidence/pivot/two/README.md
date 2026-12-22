# Is the middle interval exceptional?

**Try aligning the fourteen copies at the middle. Leave both outer edges open.** The middle interval is the largest of the nine every time, but the width itself is ordinary for G75 followed by G1. The repeated pairing gives little extra reason to posit a fixed expression. These are exploratory counts of book assignments and bounding boxes. I made no new visual judgments.

On the eleven scans with copies, 494 of 636 other eligible G75–G1 sites also have the largest interval in the middle. The median middle interval is 24 px among those controls and 23 px among the copies. Matching by scan gives the following expectations. The intervals in the last column are the middle 95% of random counts, with discrete endpoints.

| Test | Observed | Expected | Random range |
|---|---:|---:|---:|
| Middle strictly largest | 14 | 11.07 | 8–14 |
| Middle 20–150 px | 10 | 10.27 | 7–13 |
| Middle strictly largest when every other gap is below 20 px | 14 | 13.78 | 13–14 |
| Five-location halves together | 14 | 10.54 | 5–16 |

The chance of all fourteen having the largest gap in the middle is 0.036 under the first comparison. This result is sensitive to what else is in the window. Once both halves are compact, the chance is 0.80. This second check conditions on information from the observed spacing and answers a narrower question. At [f104v row 40](../../../../../analysis/reading-book/index.html#186/186040013/0) the middle interval wins by only 11 to 8 px. On [row 20](../../../../../analysis/reading-book/index.html#186/186020038/0) the left half occurs with a different continuation and a 24 px middle interval. [Local photograph](../../../../../images/186_104v_1006257.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006257)

Of 3,087 eligible sites on 161 scans, 69 have the specified left half and 578 the right. The scan comparison gives a 0.148 chance of at least fourteen joint occurrences. Matching further by whether the gap is 20–150 px gives 0.145. **There is a competing signal within individual rows.** Matching within rows gives 8.95 expected and a tail of 0.0029. Only twelve rows allow the count to vary. Removing every window sharing ink with another eligible window leaves nine copies versus 6.33 expected within rows, with only five informative rows. A local preference is worth checking in fresh passages. The sequence was chosen after seeing repetitions and these tails ignore selection and multiple comparisons. The reserve copy is included. This does not establish a word, an expression or a translation.

## Reproduction

Run `python3 -B analysis/reading-book/evidence/pivot/two/check.py` from the repository root. The [calculation](../../../../../analysis/reading-book/evidence/pivot/two/check.py) reads the [book](../../../../../analysis/reading-book/readings.js) and [registers](../../../../../analysis/dictionary/10-review/visual/symbols/current/words.tsv) directly. It checks all fourteen locations, middle and largest other gaps and sources against [the original selection](../../../../../analysis/reading-book/evidence/pivot/parallel.tsv). [Windows and links](../../../../../analysis/reading-book/evidence/pivot/two/windows.tsv) · [Scan counts](../../../../../analysis/reading-book/evidence/pivot/two/scans.tsv) · [Tests](../../../../../analysis/reading-book/evidence/pivot/two/tests.tsv)

Keep ten consecutive firm physical locations in a single straight fragment, row, scan and register. All retained windows are in the leaf register. Omit detached rows, rows with an internal layout stop and the original selection's excluded scans. Count a join once and retain expanded G13 parts together at their location. Each target position requires one group. Pool variant tags and record them separately. Only the copy beginning at 189019002 has tags. Gaps are right neighbour's left edge minus left neighbour's right edge in original pixels. Boxes can overlap.

Within each scan and register, hold the counts of A and B fixed and randomly reassign B across eligible sites. Convolve the hypergeometric overlap counts across strata. For pairing, A and B indicate the target left and right halves. For spacing, A identifies the complete sequence and B a gap property. The extra column adds a matching condition. Four, six and eight restrict controls to the corresponding central portion of the target. Isolated excludes overlap, untagged excludes recorded variants and compact requires all eight noncentral intervals below 20 px. The model assumes exchangeability within strata. Overlap and repeated passages can violate it. The script checks probability totals and expected counts independently.
