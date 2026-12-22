# Independent numerical recount

Run `python3 analysis/reading-book/evidence/cupend/readingcount/check.py` from the repository root against the edition fingerprinted in [inputs.tsv](../../../../../analysis/reading-book/evidence/cupend/readingcount/inputs.tsv). Rerunning against a revised edition replaces these counts. This check uses the published [reading book data](../../../../../analysis/reading-book/readings.js) and copies only the reserve intervals from [model.py](../../../../../analysis/reading-book/evidence/model.py). It excludes every scan in [sources.tsv](../../../../../analysis/reading-book/evidence/cupend/sources.tsv) and scans 128–130, 132, 156, 164, 165, 171, 179 and 181.

[cases.tsv](../../../../../analysis/reading-book/evidence/cupend/readingcount/cases.tsv) holds all eligible four-position windows within a single straight segment, skipping detached rows and rows with an inside division. Consecutive parts sharing an ink number count once. G13 is expanded as supplied, with multipart codes kept together for scoring. The first two positions must each be a firm singleton G296. Y must be firm. A question mark in the X column includes tentative assignments and unassigned parts. These do not count as successes or failures. The gap is the left edge of Y minus the right edge of X, in scan pixels, using the full extent of every part. Negative values are overlaps.

In [summary.tsv](../../../../../analysis/reading-book/evidence/cupend/readingcount/summary.tsv) and [guesses.tsv](../../../../../analysis/reading-book/evidence/cupend/readingcount/guesses.tsv), spacing 1 uses the gap and 0 ignores it. A predicts G75 at gaps of at least 20 pixels. B requires singleton G75 at Y even without the gap test, and predicts G64 at gaps of at most 6 pixels. Each distinct X code or tuple has its own count. These measure agreement with assignments and cannot establish the identity of open ink or a translation.

## Open reserve cases

The following comparisons were selected after seeing the two open addresses. They are exploratory.

- A, [51v local](../../../../../images/102_51v_1006175.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006175)), scan 102 row 11, ink 102011010, box (1257,1319)–(1285,1390), gap 35. With Y also restricted to G75, development has 15 G75 and six G63. All three firm reserve matches are G75 on scan 191.
- B, [113r local](../../../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)), scan 199 row 50, ink 199050047, box (2147,3134)–(2173,3182), gap −18. Reserve B cases overlapping by at least 18 pixels have four G3, three G64 and two G296. Both firm matches on scan 199 are G3 at 199030028 and 199044004.

The photo links are addresses from the book. This check did not examine or change the readings.
