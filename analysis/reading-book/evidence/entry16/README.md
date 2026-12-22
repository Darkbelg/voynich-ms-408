# Do first groups pick their own closing groups?

**Photographic review.** Both readers confirmed the free left point in both groups on f79v. On f78v the two tips differ. [Decision and photographs](../../../../analysis/reading-book/evidence/slot16/README.md)

**Keep the last five places together for a first comparison on f79v. Leave a second possible cut after the descending loop.** No reliable rule emerged for choosing a sentence ending from the word that starts an entry. All examples below come from the book. I made no new photographic readings or changes to the marks.

## A group to test on f79v

Compare [the opening](../../../../analysis/reading-book/index.html?divisions#144/144023001/0) **144023001–006** (960, 1688)–(1145, 1789) and [the closing](../../../../analysis/reading-book/index.html?divisions#144/144027019/0) **144027019–023** (1799, 1948)–(1954, 2026). The opening adds a pair of tall shafts before all five closing sites. A ring, descending loop, paired shafts, free cup and pocket recur. The box gaps are 26 px after the first group and 40 before the last. Both survive divisions made at 15 or 20 px. At **144020026–030**, above this entry, the same five have only 4 px before them and 35 after. [Locations](../../../../analysis/reading-book/evidence/entry16/f79v.tsv) · [Local](../../../../images/144_79v_1006217.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006217)

Of [20 matches](../../../../analysis/reading-book/evidence/entry16/inside.tsv) outside duplicated panels, all end at a proposed space or stop. Five have an internal tentative space, always after the descending loop. On **146016003–007** the four internal gaps are −3, 26, −2 and −4 px, with 0 before and 29 after. Here I would try attaching the ring and descending loop to the writing on the left. The divisions measure book boxes, including overlapping strokes. [Local](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219)

Three of the four preceded by a free cup have that split, against two of the other 16. To see whether this extends beyond the selected ending, take [other ring, descending loop and shaft groups](../../../../analysis/reading-book/evidence/entry16/longer.tsv). Match each preceding cup with other assigned predecessors on different rows of this scan and a preceding gap within 5 px. Require both gaps between −25 and 150 px. A gap of at least 15 px after the descending loop occurs in 37 of 107 targets against 26.5 expected averaging [controls per target](../../../../analysis/reading-book/evidence/entry16/preceding.tsv). At 20 px this falls to 22 versus 19.5. Only eight targets precede scan 135 and three of those have 15 px against four expected. This is a weak lead.

A similar five-line pattern occurs **inside** a longer entry on f78v. Compare 142003001–006 with 142007036–040. Here the opening adds a triangle to another five. The [layout](../../../../analysis/reading-book/layout/anchors.tsv) continues until row 19. [Local](../../../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215)

These examples were selected after scoring. Among 248 unbroken layout entries, one opening and closing shared four or more final sites. Averaging over other windows on each scan gives 1.08 expected. The 126 star entries had none against 0.66 expected. Windows reuse lines and can cross entries. The repeated group helps locate counterparts. It cannot by itself justify ¶. [Suffix cases](../../../../analysis/reading-book/evidence/entry16/edge-cases.tsv) · [Controls](../../../../analysis/reading-book/evidence/entry16/edge-check.tsv)

## Swapping endings within scans

The [plan](../../../../analysis/reading-book/evidence/entry16/plan.md) tests stable consecutive margin stars. Take at least two consecutive eligible straight rows, all single segments. Use the first group on the first row and the last on the row immediately before the next star. Compare pairs of disjoint spans on one scan with equal closing site count. Score opening and closing by twice the number of shared sites counting repetitions to the smaller count, divided by total sites. The correct assignment wins if its two scores sum to more than the swapped scores. Mark ties separately.

| Whole groups | Pairs | Wins | Ties | Losses |
|---|---:|---:|---:|---:|
| Stable stars | 73 | 32 | 10 | 31 |
| No row reused across pairs | 33 | 14 | 5 | 14 |
| Closing widths within 20 px | 33 | 10 | 6 | 17 |
| Same number of lines and closing widths within 20 px | 10 | 4 | 0 | 6 |
| First and last line lengths both within five sites | 15 | 6 | 2 | 7 |
| No unresolved internal joins, repeated edge group or close cross-match | 39 | 15 | 6 | 18 |
| Unmarked turns with no row reuse | 18 | 5 | 7 | 6 |

Requiring exact identity gave 73 ties. Matching adjacent pairs gave 14 wins and 17 losses with 42 ties. The unmarked spans begin and end before geometrically stable unmarked turns and contain no stars. Of 1,321 unmarked pairs, 1,256 come from scan 205. The row-disjoint checks choose closest closing widths first. A [further comparison](../../../../analysis/reading-book/evidence/entry16/controls.tsv) matches star and unmarked pairs of the same closing length on the same scan, keeping four spans disjoint. Only six such comparisons survive. The stars give three wins and three losses.

On f114r compare **201019001–007** to **201021015–019**, then **201038001–006** to **201040049–053**. Both span three lines. The first opening and closing share arch, slant and projecting foot. The second share the loop and pocket ending. The last row of the first has 19 sites against 53 in the second. The geometry puts a star before row 41 but the book has a space after 201040053. [Local](../../../../images/201_114r_1006272.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006272)

On f116r the opposite pairing scores better. Compare **205005001–005** to **205007037–040** and **205016001–006** to **205018029–032**. Both span three lines starting with 52 sites. The two closing widths differ by 18 px. [Local](../../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276)

## The apparent gain from shorter groups

Following the earlier [row tests](../../../../analysis/reading-book/evidence/syntax/order.py), count changes in each sign between two openings and between their closings. Multiply every opening change by every closing change. Sum those products across fit pairs on other leaves, then use agreement with these totals to choose the pairing. Each cut trains separately. On the check scans this yielded 18 wins, nine losses and three ties using book groups. Removing the last opening site and the first closing site gave **20 wins, six losses and four ties**. This was an exploratory choice among many tests.

The [follow-up](../../../../analysis/reading-book/evidence/entry16/transfer.md) kept the training fixed. Outside the star scans on layout entries from scans 3–182, shortened groups gave 25 wins, 24 losses and six ties. Restricting to uninterrupted rows gave 17 wins, 18 losses and six ties. On pilot scans 202–203 it gave 20 wins, 17 losses and one tie. Even the promising direct overlap for whole groups on the pilot, 24 wins against six losses with eight ties, fell to four wins against three losses with three ties once rows could not recur. Keep the original boundaries.

## Reproduce

Use the [edition 15 book](../../../../analysis/reading-book/readings.js), the [direct margin records](../../../../analysis/reading-book/evidence/direct15/turns.tsv), the [stable subset](../../../../analysis/reading-book/evidence/succession/stable.tsv) and the [source manifest](../../../../analysis/dictionary/10-review/corpus/sources.csv). G13 stays expanded inside one physical site. All parts and recorded tip variants count toward site identity. Unknown or tentative signs exclude a target group. No EVA material enters. All samples have prior study exposure. The layout extension permits interrupted rows away from the target. An alternative closure untested here could link an opening with one of several sentences inside the entry.

```sh
cd ./analysis/reading-book/evidence/entry16
python3 test.py
python3 more.py
python3 reprise.py
python3 inside.py
python3 preceding.py
```

[Groups](../../../../analysis/reading-book/evidence/entry16/blocks.tsv) · [Matched swaps](../../../../analysis/reading-book/evidence/entry16/pairs.tsv) · [Disjoint swaps](../../../../analysis/reading-book/evidence/entry16/independent.tsv) · [Scores](../../../../analysis/reading-book/evidence/entry16/scores.tsv) · [Layout groups](../../../../analysis/reading-book/evidence/entry16/layout.tsv) · [Layout scores](../../../../analysis/reading-book/evidence/entry16/layout-scores.tsv)
