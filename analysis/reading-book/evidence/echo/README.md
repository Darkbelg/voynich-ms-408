# Can we recover a group between matching neighbours?

**Use the repeat to align passages. Leave the ending open.** On the reserved scans, knowing both ends recovered the middle group twice in 17 attempts. Knowing only the left end also scored twice. Both hits are the same two passages where a return was predicted successfully. These comparisons do not give a new word reading.

## A match and a near miss on f80r

* The [training passage on f75r, book row 47](../../../../analysis/reading-book/index.html#135/135049007/0) has groups of four, three and four physical locations. Ink 135049007–017, x1624–2189 y1123–1218. [Photograph](../../../../images/135_75r_1006208.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006208)
* [f80r, row 12](../../../../analysis/reading-book/index.html#145/145002018/0) matches all eleven book assignments. Ink 145002018–028, x920–1459 y534–660. [Photograph](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218)
* [Row 20 of the same scan](../../../../analysis/reading-book/index.html#145/145010012/0) matches the **first ten**. Ink 145010012–022, x599–1117 y982–1093. The [inventory](../../../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv) gives G75 at 145010022 in place of G13 with one slant at 145002028. Only one of eight training continuations after the same first two groups returned to the first group.
* The other hit spans just four locations. Compare [f33r row 7](../../../../analysis/reading-book/index.html#65/65007007/1), ink 65007007–010 ([photograph](../../../../images/065_33r_1006138.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006138)), with [f113v row 42](../../../../analysis/reading-book/index.html#200/200042015/1), ink 200042015–018 ([photograph](../../../../images/200_113v_1006271.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006271)).

These are leads from the working inventory. No new photograph judgments were made. [All recorded-cut predictions with original coordinates](../../../../analysis/reading-book/evidence/echo/examples.tsv) · [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv)

## How often did the group return?

Recorded spaces, keeping variant tags, expanding G13 within one physical location. Count the first return only within each window. The shuffle gives the expected count across **all** windows after randomly ordering groups within each uninterrupted stretch on a row. This preserves local repetitions and tests only their spacing in the sequence. Overlapping windows share evidence.

| Groups between | All windows | No earlier return | Returns | Shuffle |
|---:|---:|---:|---:|---:|
| 0 | 2,584 | 2,584 | 34 | 35.0 |
| 1 | 1,927 | 1,901 | 25 | 24.2 |
| 2 | 1,408 | 1,376 | 16 | 16.9 |
| 3 | 1,019 | 982 | 12 | 11.6 |

On matched stretches with one or two groups between, recorded cuts give 39 returns against 39.1 expected. Move every cut one physical location earlier and the count drops to 27 against 25.8 expected. One later gives 14 against 15.5. More groups repeat at recorded cuts, with no clear preference for returning at these distances. The unreviewed trial cuts yield 40 against 40.1, and 15 px cuts yield 26 against 27.4 on their respective samples. [Full counts including pooled variants](../../../../analysis/reading-book/evidence/echo/returns.tsv)

## Predicting the missing material

With one hidden group between identical ends, the training sample supplied a prediction in 17 of 25 cases. The two hits compare with two using only the left end, one using only the right and zero using the overall favourite. With two hidden groups there were ten predictions among 16 cases and no hits. Moving the cuts one site earlier still recovered two of twelve single middles.

Hiding the last group instead, 42 of 1,901 eligible two-group beginnings had returned in training. Predicting a return got 2/42. Copying the immediate neighbour, choosing its most frequent follower, or choosing the most frequent follower of both groups each got 2/42. No eligible three-group beginning had returned in training. This leaves too little evidence for transposition or for a rule to restore damaged writing.

[Plan](../../../../analysis/reading-book/evidence/echo/plan.md) · [Predictions and controls](../../../../analysis/reading-book/evidence/echo/predictions.tsv) · [Script](../../../../analysis/reading-book/evidence/echo/check.py)

Reproduce with `python3 -B ./analysis/reading-book/evidence/echo/check.py`. The inputs are [book assignments](../../../../analysis/reading-book/readings.js) from the [shared inventory](../../../../analysis/parallel/inventory.cjs). No training scan is in the reserve or excluded views. Earlier indexing and study of these scans mean the test is exploratory.
