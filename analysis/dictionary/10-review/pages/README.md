# First leaf · 44 lines indexed individually

The [manuscript viewer](../corpus/README.md) now includes f1r and f1v along with the later scan search. The editor keeps each line separate. [View the comparisons](../corpus/dictionary.png).

## f1v · 20 lines

[Original colour TIFF](../../../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077) · [Original crop](../corpus/readings/all.png) · [Independent A](../corpus/readings/a.md) · [Independent B](../corpus/readings/b.md)

Locations 754–1067 cover four upper left, four upper right, six lower left and six lower right rows. See [line 1](004-01.json), [line 5](004-05.json), [line 9](004-09.json) and [line 15](004-15.json) for the start of each block. This pass has 300 provisional matches and 14 traces held aside. The [group comparisons](../corpus/README.md) explain the tail at 799 and 813 and the low open cups at 835–836 and 899–900.

## f1r · 24 lines of running text

[Open comparison at 337](003-10.png) · [Detail without guides](readings/inside.png) · [Five groups in order](readings/repeat.png) · [Original colour TIFF](../../../../images/003_1r_1006076.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006076) · [Yale source record and checksum](sources.csv)

The first pass covers 682 locations, numbered 72–753. After comparing f1v, ten low cups joined working Group 296. This leaves 602 locations in groups and 80 held aside. Held traces can include several indistinct strokes. These totals count locations. The number of letters is unknown. The editor keeps prior decisions and displays provisional matches alongside them. The 556 new locations begin at 198. At 337 the whole form stays in Group 13. The small inner arch was filed unresolved at revision 14.

Treat each line separately. An overlap can make a contour harder to follow. I attach no reading to contact across rows. The [lookup script](../sequences.py) starts afresh on every line, keeps the original gaps in the images and makes no decision about word spaces. It searches consecutive index locations and cannot recover unindexed strokes. Counts depend on the working groups.

## Line 10 · Filed for later

[337 on the page](003-10.json) · [Continuous detail](readings/inner.png) · [Close comparisons](readings/inside.png) · [Positions](readings/inside.csv) · [All 49 Group 13 locations](readings/slants.png) · [Reader A](readings/inside-a.md) · [Reader B](readings/inside-b.md)

The overall match at C2.4 (1081,1557,1235,1628) is Group 13 under the reviewer's grouping of 13, 59 and 60. The unresolved detail is the small arch at (1148,1573,1176,1602). It sits inside the large curve over the second clear slant. Reader A saw a gap. Reader B saw a fine line approaching the slant on the right, with contact unresolved. Both saw a possible extra slant just to the right. The centres around x1138, 1162, 1184 and 1206 would be regularly spaced if the faint patch is ink. Its outline remains uncertain. The parts list includes its candidate box.

I lean toward recording an extra arch on Group 13. The dark slant sits where a plain slant occurs in 364. Its upper left corner looks like the corner of its neighbour. A small Group 63 is plausible here. In 108 and 178 the high curve turns back toward a low foot, and we accepted an interruption in 106. The gap alone cannot decide this. I would look for the small arch and one slant recurring together elsewhere inside a wider sweep, particularly where their contact is clear. No equally clear second example stood out in the 49 crops. Resolving this would tell us whether to search for Group 63 inside this family. It supplies no sound or translation. The three choices record variants under Group 13 and change only 337.

## What the index retrieves

Run these commands from analysis/dictionary/10-review. Each query uses current decisions ahead of proposals.

- `python3 sequences.py 75 3 13 Marked 87` finds [83–87, 147–151 and 313–317](readings/repeat.png) on lines 1, 3 and 9. [Original rectangles](readings/repeat.csv). In the middle group, 85 and 149 have two distinct intervening slants. Only one is clear at 315. This is a useful test of whether slant count matters within the same surrounding forms. Requiring two slants would lose the third match. The group sequence does not establish a repeated word.
- `python3 sequences.py 3 87 63` finds [99–101, 276–278, 435–437 and 731–733](readings/arc.png) on lines 1, 7, 13 and 23. [Original rectangles](readings/arc.csv). At [B2.12](003-07.json) the oval stands clear of both neighbours. A single enclosing form remains possible because the upper stroke appears to reach the tall loop near (2303,1133). In 99–101 the high sweep ends free. I kept three lookup locations. Two independent readers agreed on the working division. [Reader A](readings/focus-a.md) saw the [comparison sheet](readings/nine.png) alone. [Reader B](readings/focus-b.md) first inspected the continuous rows. The [panels](readings/nine.csv) share selected evidence.
- Twelve locations have a provisional **Crossed return** group. In [207 and 210](003-05.json) the shorter right side turns left above the bar between low hooks. One long upright crosses that bar. Two uprights cross it at 205 and [358](003-11.json). A Group 7 form combined with a bare bar could account for the shape. The index keeps the whole visible arrangement available for comparison with both. This does not establish a separate letter.

## Coverage and independent observations

The [earlier map](../../09-structures/boxes.csv) supplies addresses. The [earlier dictionary](../../09-structures/occurrences.csv) locates overlaps, including bands-06 in B2.8 and early-05 in B3.4 and B3.8. Those are earlier selections of the same ink. Separate visual readers used unlabelled strips of the Yale image. The indexing pass used the visual dictionary. No transcription supplied the units. The following rectangles reproduce the readers’ inputs from the local original, with exclusive right and bottom edges.

| Lines | Files | Locations | Original strip coordinates | Observations |
| --- | --- | --- | --- | --- |
| 5 | [A5](003-05.json) | 198–218 | r (400,675,2680,1180) | [A](readings/r-a.md) · [B](readings/r-b.md) |
| 6–8 | [B1](003-06.json) through [B3](003-08.json) | 219–299 | s (400,845,2680,1405) | [A](readings/s-a.md) · [B](readings/s-b.md) |
| 9–18 | [C1](003-09.json) through [C10](003-18.json) | 300–575 | t (400,1310,2680,1870) and u (400,1680,2680,2360) | [A](readings/c-a.md) · [B](readings/c-b.md) |
| 19–24 | [D1](003-19.json) through [D6](003-24.json) | 576–753 | v (400,2270,2680,3110) | [A](readings/d-a.md) · [B](readings/d-b.md) |

The two readers at the end both saw an extra low hook near x1446–1467 on line 24 in 746–750, compared with 742–745. Its counterpart might have faded. The hook remains individually indexed as 749. The next continuous passage is f1v. The original notes for lines 1–4 follow in order.

# f1r · Line 1

[First comparison](003-01.png) · [34 indexed locations and guides](003-01.json) · [Reader A](003-01-a.md) · [Reader B](003-01-b.md) · [Yale TIFF on disk](../../../../images/003_1r_1006076.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006076) · [Source record and SHA-256](sources.csv)

Start with the first running text after the covers, scan 003. Left to right is an indexing convention. The two independent readers saw the top of the original, x 0–2972 and y 0–772, in opposite inspection orders. B also saw an overview. The viewer shows x 455–2590, y 300–718. Original coordinates have an exclusive right and bottom edge. The earlier [page map](../../09-structures/boxes.csv) groups much of the row in A1.1–15. We retain those addresses while separating smaller units from the photograph. The earlier [dictionary](../../09-structures/occurrences.csv) lists two overlapping passages under labels-05/1 and labels-05/2. Neither prior entry is an independent reader. No transcription supplied the units.

## First lookup

72 follows the high return of Group 7 despite a pale join. The paired uprights in 78 and 99 follow a descending loop in both places (77–78 at x 847–955 and 98–99 at x 1996–2107). Both readers saw the underlying shapes. B called out the repeat. The following marks differ. A right leg is clearer after the first pair and a plain ring after the second. This gives us a sequence to search for without assuming either end is a word break. It gives no translation.

Positions 75, 77, 83 and 98 make a working family of hanging loops. Group 87 indexes rounds without a clear projecting leg. Both are provisional and leave 56 and 66–68 untouched. The compound lookup at 85 keeps four component boxes in parts, including the two short slants. Their overlap with the arc leaves its boundary open. A saw a gap under the raised arch at 86. B found its right contact unclear. The surface around 93 prevents a reliable decision on the lower crossing. Six locations with weak evidence are held individually. The red bands and detached marks are recorded separately.

## First doubt

76 at (747,489,794,565) turns to the right like 63. The diagonal feet in 82 and 101 are closest to the previously unresolved 53. One rival explanation is that the foot varies with the preceding stroke. The thin line from the oval in 101 approaches it, but a comparable line is less clear in 82. The question concerns the three new examples only. Keep 63 and 64 distinct as directed. The next continuous passage is f1r line 2, starting with A2.1 near (556,601).

## Decision on line 1

The reviewer saw all five displayed forms as alike. Group 63 now includes 53, 63, 76, 82 and 101. This supersedes the proposed split by foot angle and the earlier hold on 53. Group 64 stays separate. Keep the angle in the observation, and do not reopen this question for angle alone.

# f1r · Line 2

[Comparison](003-02.png) · [32 locations](003-02.json) · [Reader A](003-02-a.md) · [Reader B](003-02-b.md) · [Original on disk](../../../../images/003_1r_1006076.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006076) · [Source record](sources.csv)

The readers inspected x 400–2700, y 375–850 independently in opposite directions. The original [page map](../../09-structures/boxes.csv) gives A2.1–15. The first map box includes 106, 107 and 108. The separate positions make it possible to find the low ring, high return and hanging loop at 107–109 again at 113–115. Seven returns fit Group 63 for lookup (108, 112, 114, 119, 125, 130, 133). This repeat gives a way to test longer sequences without assigning a sound or deciding where a word ends.

106 at (556,606,622,666) has a small apparent gap between the broad arc and the curl below its right tip. A saw a light interval and B located it near (610,636). I lean toward Group 63 since 108 also has an interruption near the foot. A separate mark above a single low bend is possible. The clearest raised mark in 123 has two linked bends below and roughly 18–20 px of separation. Both readers distinguished the bare pair at 120 from 123. No need to reopen that distinction. At 131 B could not trace the low line through both bases, so the Group 4 match is tentative. The next strip begins at A3.1.

## Decisions on line 2

The reviewer put 106 with 63. Keep a broad arc returning to one low foot in that group even if a small apparent gap interrupts the bend. The reviewer also grouped 89 with 123, confirming their existing Marked classification. The width of the raised arc and the gap above the linked bends stay in the individual notes. Use both decisions for subsequent lookup.

# f1r · Line 3

[Comparison](003-03.png) · [29 locations](003-03.json) · [Reader A](003-03-a.md) · [Reader B](003-03-b.md) · [Local scan](../../../../images/003_1r_1006076.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006076) · [Checksums and source](sources.csv)

The readers inspected x 400–2700, y 470–968 in opposite directions, independently of the [earlier map](../../09-structures/boxes.csv). The index preserves A3.1–13. Coordinates are original pixels, exclusive right and bottom. 138 at the left edge follows 106 into Group 63. 141 and 150 follow 89 and 123 into Marked. Reader A found a small apparent gap beneath the raised loop of 150 and B left contact unresolved. Both saw two short slants before the last bend at 140, 149 and 164. The arc extends farther over the slants at 149 and 164. The three lookup units retain component coordinates, leaving the number of characters open.

At 147 (1096,715,1161,779), the fine line curves left beneath the low loop. A saw a long left sweep. B recorded a trailing loop immediately before the two uprights. It repeats the setting of 77–78 and 98–99, supporting Group 75. Its greater reach recalls the faint trace beside 66 on [f104r](../../../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256). At 66 the intervening gaps make continuity less certain. See [the previous comparison](../comparisons-63-71.md#correction-and-decisions). Only 147 is open here. A shared lookup would let us test for a third instance of a loop before the paired uprights. No reading follows yet. Next row starts with A4.1.

## Decision on line 3

The reviewer put 147 in Group 75. This supplies a third instance of a descending loop before paired uprights in the first three lines (77–78, 98–99, 147–148). Tail length alone need not reopen the lookup. Neither held case 66 nor 67 was reassigned.

# f1r · Line 4

[Comparison](003-04.png) · [31 locations](003-04.json) · [Reader A](003-04-a.md) · [Reader B](003-04-b.md) · [Local scan](../../../../images/003_1r_1006076.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006076) · [Source record](sources.csv)

Independent readers inspected x 400–2700, y 565–1030 in opposite directions. The original [page map](../../09-structures/boxes.csv) gives A4.1–11. The [earlier dictionary](../../09-structures/occurrences.csv) includes 188–189 as bands-06/1. This is the same ink. Both readers saw six tall pairs and a low crossing at 184. Five pairs follow an oval, while the crossed pair follows a low curl. At 172 the fine tail extends left under two low bends, a useful comparison to 147 in a different setting. At 197 only one slant is clear and it may itself carry the pale return.

177 (1108,765,1148,830) has an almost enclosed upper curve. The sweep just above it is the tail of 147. On the same row 178 has an open top and 180 has a fine diagonal below the crossing. The top of 177 resembles the loop of 180, but I cannot see the same crossing or the fine diagonal below it. I lean towards Group 63 beside 178. The choice affects whether to retrieve a repeated curve at 177–178. It establishes no sound. Next row starts with A5.1.

## Second look at 177

[Working assignment](177/lookup.png) · [Reader at Max](177/max.md) · [Reader at Ultra](177/context.md) · [Comparison sheet](177/details.png) · [Continuous row](177/row.png) · [Position key and sources](177/positions.csv)

Two fresh readers had no dictionary labels or previous interpretations. The Max reader saw the sheet first and the Ultra reader saw the row first. The examples were selected from our dictionary, so the two readings share the same selection of ink. The row starts at (480,620) on f1r and ends at (2420,953). Details are 120 × 122 original pixels displayed at twice their original dimensions. The position key gives original rectangles and links for each. Source dates and checksums are in the [scan log](sources.csv) and [earlier source register](../../../opening-forms/loop-review/sources.csv).

Both placed 177 (I) in the family we call Group 63. Max favoured 53 (K) and 146 (O), with moderate confidence. Ultra picked 178 (D) on the row, then 146 on the sheet. The key distinction is the bend back left below the possible enclosure, before the dark foot. In 180 (A) the upper part meets the foot directly. The strongest alternative for Max was 55 (E) in Group 54. The short inward diagonal remains worth recording. We can now retrieve 177–178 as a possible repeated form. This does not establish a repeated letter. This is a working assignment by the editor and can be revised.
