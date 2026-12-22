# Proposed words and sentences across the reading book

**Earlier trial.** These marks and counts belong to the layout study. See the [revised hypothesis and current edition](../../../analysis/reading-book/evidence/README.md).

[Start at f1r](../../../analysis/reading-book/index.html?earlier#3). Try a word at each ordinary recorded gap and one sentence per separate entry. Continue through ordinary line wraps. Open **Page notes and proposed endings** to see how each page was divided and jump to the ink. [How to edit a division](../../../analysis/reading-book/README.md#trying-word-and-sentence-divisions) · [Hypothesis and tests](../../../analysis/reading-book/divisions.md)

The marks let us compare a group at an entry end with the same group inside an entry. They give us no translation yet. The strongest competing reading is that a single entry contains several instructions or a list. A frequent closing group followed by a fresh opening well inside long entries would give us a place to try splitting them. Check whether each side also appears as a complete short entry elsewhere.

## Coverage

| Writing in the book | Proposed spaces · | Proposed ends ¶ |
|---|---:|---:|
| Straight lines | 30,052 | 724 |
| Turned rows | 554 | 23 |
| Rings | 2,460 | 3 |
| Detached groups | 145 | 0 |
| **Total** | **33,211** | **750** |

The [scan register](../../../analysis/reading-book/layout/coverage.tsv) gives counts, the reader file and links to the original for each scan. All 204 scans with indexed writing have trial spaces. Scans 1–2 and 207–213 have no indexed writing. Counts refer to positions in these scans. Overlapping photographs may show the same ink twice. G13 is expanded.

On **192 scans** we could propose at least one ending. A further **88 locations** remain open across the book. They include alternative positions for the same ending. On **12 scans** we kept only spaces.

| Scans with spaces only | Why we left endings open |
|---|---|
| [114](../../../analysis/reading-book/index.html?earlier#114), [117](../../../analysis/reading-book/index.html?earlier#117) | Rings and short passages around figures on 114. An isolated inscription under a leaf on 117. See [reader H](../../../analysis/reading-book/layout/h.tsv). |
| [127–134](../../../analysis/reading-book/index.html?earlier#127) | Circular writing and separate labels. Cutting a ring to display it gives no reason to put a stop there. See [reader I](../../../analysis/reading-book/layout/i.tsv). |
| [179](../../../analysis/reading-book/index.html?earlier#179) | Ten rows reach the fold near x2250 and appear to resume on [180](../../../analysis/reading-book/index.html?earlier#180). See [reader P](../../../analysis/reading-book/layout/p.tsv). The book keeps the two scans separate. |
| [206](../../../analysis/reading-book/index.html?earlier#206) | Row 4 ends in the index at x869 y576. The writing carries on towards x1640. See [reader S](../../../analysis/reading-book/layout/s.tsv). |

## What the readers checked

Nineteen independent readers divided scans 003–206 into consecutive ranges. Each used the ordinary Yale photographs, the [definitions](../../../analysis/dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../../analysis/dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](../../../analysis/dictionary/10-review/visual/reader-guide/variants.png). Row numbers, orientations and endpoint coordinates linked their observations to the book. They judged entry boundaries from layout without the proposed divisions or a transcription. The shared row assignments can still bias both readings.

The original reports in a.tsv through s.tsv record proposed row ends, uncertain row ends and evidence. A dash means no selection. A [second reader](../../../analysis/reading-book/layout/second.tsv) checked 18 selected scans independently. Of 68 primary and 63 second-reader choices, 61 coincided. The complete sets matched on 14 scans. This measures agreement on selected layouts. It cannot tell us how often a sentence ends there.

The [review](../../../analysis/reading-book/layout/review.tsv) records decisions after comparison. We used the primary proposals, kept extra possibilities open and recorded specific changes by ink number. The [location register](../../../analysis/reading-book/layout/anchors.tsv) fixes every proposed and unresolved ending to a scan, row, run, ink number, part and original pixel box. Coordinates are measured from the top left. The 163 [pilot proposals](../../../analysis/reading-book/divisions.md#what-the-original-tests-establish) all recur in the primary reports.

## Where the choice matters

* **[f1r](../../../analysis/reading-book/index.html?earlier#3), rows 5, 8, 18 and 24.** Both new readers chose these row endings. Try including the small groups on the right, ending after ink 218, 299, 575 and 753 respectively. The [initial readers](../../../analysis/reading-book/division-readers.md) left their attachment open. The wide blanks before those groups could separate labels. On row 5 compare the gap after 211 part 4 with the proposed end at 218, x2331–2369 y871–928. [Local photograph](../../../images/003_1r_1006076.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006076)
* **[f30r](../../../analysis/reading-book/index.html?earlier#59), row 13.** Six lines on the left face five on the right. Try an end at 59018019, x1403–1436 y2492–2546. The indexed last part at 59020004, x2069–2101 y2412–2453, appears to belong to the line above. This is one of six cases where the trial ends inside a numbered row. See also scan 189 row 37 and scan 197 rows 22, 26, 30 and 36 in the [review](../../../analysis/reading-book/layout/review.tsv). We kept the book order, so check the photograph before reading across those positions. [Local photograph](../../../images/059_30r_1006132.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006132)
* **[f85v and f86r](../../../analysis/reading-book/index.html?earlier#158), foldout.** [Reader M](../../../analysis/reading-book/layout/m.tsv) proposed seven ends. The second reader chose only row 8. The trial keeps seven. On ring 9 the blank arc near x1135 y1362 to x1243 y1056 supports an end after 158016011, but the writing may simply follow the drawing. Try removing that stop. Rows 83, 152 and 155 could also be separate captions. [Local photograph](../../../images/158_85v_and_86r_foldout_1006231.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006231)

## Reproducing the marks

The [publisher](../../../analysis/reading-book/trials.py) uses the [book builder](../../../analysis/reading-book/build.py) and the [shared inventory](../../../analysis/parallel/inventory.cjs). It keeps the clear or doubtful status of each recorded gap, including across strip boundaries and around a ring from last to first. Straight gaps use horizontal distance between the last and next sign boxes. Other orientations use the shortest distance between the boxes. A gap over 150 original pixels or a join without a recorded gap stays open. A reviewed stop takes priority. The cutoff is a practical screen for interruptions. The [spacing comparison](../../../analysis/reading-book/gap-test.tsv) tested straight fragments only.

The [Yale index](../../../index.csv) and [source records](../../../analysis/dictionary/10-review/corpus/sources.csv) give original paths from the repository root, URLs, institution, dates and checksums. The scan register pairs each local path with the Yale link. Use the book's **Full photograph** to check neighbouring lines.

The build checks the location register before publishing. If a location changes, compare a fresh candidate file against the saved register and inspect the affected ink. From the repository root, using an unused temporary filename, run

```sh
cd analysis/reading-book
python3 -c "from build import export; from pathlib import Path; from trials import publish; publish(export()['pages'], capture=Path('/tmp/new-anchors.tsv'))"
diff -u layout/anchors.tsv /tmp/new-anchors.tsv
```

Preserve the independent reports. Record reviewed corrections in the source decisions and accept a new register only after checking the differences. Follow the [rebuild and verification steps](../../../analysis/reading-book/README.md#rebuild-and-verify). The [all-pages test](../../../analysis/reading-book/all-pages.test.cjs) checks each visible and copied mark against the original gaps and saved positions.
