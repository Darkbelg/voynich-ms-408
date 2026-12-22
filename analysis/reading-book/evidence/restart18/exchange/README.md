# Do the same two groups change places?

**Keep the two middle spaces on f15r available for reading.** They let us search for the same two groups in either order. The neighbours agree only one position deep. This kind of reversal is scarce, but the controls give at least as many on average. It cannot establish independent words or an ending.

## Check these passages

On [f15r](../../../../../images/029_15r_1006102.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006102)) compare [29018001–005](../../../../../analysis/reading-book/index.html?divisions#29/29018001/0) (1141,728)–(1457,810) and [29014008–012](../../../../../analysis/reading-book/index.html?divisions#29/29014008/0) (674,1621)–(994,1684). The first two then three places on row 3 reappear as three then two on row 14. The central box gaps are 32 and 41 px. The preceding pocket and following crossed pair match. Row 3 starts this stretch across an interruption. The site before the pocket differs, as does the one after the crossed pair. Neither interval overlaps earlier boundary packets. The row 14 sites overlap earlier masks. This lead was selected in the book before the test.

The strongest longer frame on [f76r](../../../../../images/137_76r_1006210.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006210)) matches three places to the left and four to the right of 137014029–037 (1234,1025)–(1537,1118) and 137022010–018 (652,1439)–(954,1529). But compare **137014029–041 and 137022001–013**. All thirteen assignments match in order. The five-place group is followed by two copies of the four-place group. The second row then repeats the first two groups of this run. A shift within repeated material therefore creates the apparent order change. The box gaps after each five-place group are just 9, 10 and 9 px. Inspect the joins after 137014033, 137022005 and 137022018 before accepting a five-place word. This is a stronger test than the reversal alone.

The other match with at least two positions on each side occurs on [f111r](../../../../../images/195_111r_1006266.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006266)). Compare 195045042–052 (1837,2575)–(2139,2664) with 195049037–047 (1624,2821)–(1985,2906). The two central gaps after 195045046 and 195049042 are both 8 px. Neither wider example survives 15 px cuts. [Contexts and coordinates](../../../../../analysis/reading-book/evidence/restart18/exchange/context.tsv) · [Extent of the matching surroundings](../../../../../analysis/reading-book/evidence/restart18/exchange/wider.tsv)

## Whole manuscript check

I used the [book pairs](../../../../../analysis/reading-book/evidence/restart18/book.tsv) and [15 px pairs](../../../../../analysis/reading-book/evidence/restart18/px.tsv) from edition 17. These are numerical leads only. I made no new visual identifications. Keep variants, retain expanded G13 parts within one physical site, exclude unassigned flanks, and count only different rows of one scan with both external neighbours identical and the order of the lengths reversed. A match requires two different groups exchanged exactly. The main table requires both lengths at least two. The 15 px test shares the assignments with the book.

| Eligible comparisons | Tested | Reversed | Page and lengths | Also one outer neighbour per group | Intact pairs |
|---|---:|---:|---:|---:|---:|
| Book | 2,697 | 11 | 14.31 | 13.16 | 20.33 |
| 15 px | 1,291 | 6 | 7.44 | 6.98 | 10.81 |
| Same cuts under both, book pools | 1,008 | 6 | 5.54 | 5.47 | 7.91 |
| Both inside segments, book | 2,222 | 9 | 11.18 | 10.33 | 15.57 |
| Neither in earlier packets, book | 1,949 | 9 | 10.50 | 9.68 | 13.73 |
| Reserve scans, book | 444 | 1 | 1.70 | 1.55 | 2.84 |

The last three columns are exact expectations. Keep the two outside positions fixed for each question. First exchange first groups across windows of that first length on the scan, and independently exchange second groups of that second length. Then restrict the first exchange by the left neighbour and the second by the right neighbour. Finally exchange intact pairs within each ordered length combination on each scan. This last control retains the actual joint occurrences. All draws from a shared pool are without replacement. On f15r the respective chances for this one question are 0.0052, 0.020 and 0.083. These apply to a specified position, while thousands of comparisons were available. Under the intact control only 1,234 of 2,697 book comparisons could vary between match and miss. The controls apply to fixed windows which can overlap. They do not generate coherent pages or independent trials.

No full comparison avoids all earlier masks. Removing the external-neighbour condition yields 214 book reversals and 91 at 15 px. Matching lengths in the same order gives 39 repetitions among 2,880 book comparisons, and 14 among 1,362 at 15 px. There are no matching reversals involving a one-site group among the 26 book or seven pixel comparisons. An independently predicted reversal with the same two entire outside groups and clear divisions in the photographs would justify more weight.

[Plan](../../../../../analysis/reading-book/evidence/restart18/exchange/plan.md) · [Results and controls](../../../../../analysis/reading-book/evidence/restart18/exchange/scores.tsv) · [Book questions](../../../../../analysis/reading-book/evidence/restart18/exchange/book-questions.tsv) · [15 px questions](../../../../../analysis/reading-book/evidence/restart18/exchange/px-questions.tsv) · [All book reversals](../../../../../analysis/reading-book/evidence/restart18/exchange/book-reversals.tsv) · [All 15 px reversals](../../../../../analysis/reading-book/evidence/restart18/exchange/px-reversals.tsv) · [Earlier exposure](../../../../../analysis/reading-book/evidence/fresh18/sites.tsv) · [Verified Yale source register](../../../../../analysis/reading-book/evidence/restart18/exchange/sources.tsv)

Run the [calculation](../../../../../analysis/reading-book/evidence/restart18/exchange/test.py) and [small-pool checks](../../../../../analysis/reading-book/evidence/restart18/exchange/check.py) with these commands.

```sh
python3 -B ./analysis/reading-book/evidence/restart18/exchange/test.py
python3 -B ./analysis/reading-book/evidence/restart18/exchange/check.py
```
