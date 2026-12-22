# What can we divide at a visible gap?

**Keep competing cuts.** The ink does show repeated pairs across gaps. In these rows the shape on one side did little to distinguish what faced it once the common shapes on each sheet were taken into account. I would use the pairs to find longer comparable passages, and would leave the units and reading direction open. No text has been recovered.

## The most tempting cut

On [77v](../../../../images/140_77v_1006213.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006213)), row 3, a small loop with a descending curve faces an angular head on a long shaft three times. See x1132–1174, 1363–1391 and 1608–1642 near y1030. A small ring follows each angular head. The first ring appears separate and the next two look linked. A cut before the angle would produce successive pieces beginning much alike. On [84r](../../../../images/153_84r_1006226.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006226)), row 3, x685–712, 873–902 and 1105–1135 near y1000, the arrangement recurs. Here lines falling from above come very close to the first two angles. The opening could also fall inside a longer repeated stretch, or leave room for nearby strokes.

The strongest check is in the very same rows. On 77v x955–1018 a descending loop faces linked cups. On 84r x422–461 it faces stacked loops. All five shared observations on row 3 of 77v have a descending left flank in B's descriptions. Any rearrangement of their right sides leaves the three apparent tail–angle combinations intact. Across all shared openings 11 of the 14 angular heads face tails, against 9.54 expected from the page counts or 10.37 from row counts. Ten of those eleven pairs come from these two sheets. I selected this particular pair after seeing the descriptions. It is an illustration of the selection problem.

## Other cuts that remain open

- [2v](../../../../images/006_2v_1006079.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006079)), row 1, near x1087 y715. A recorded two 23 px clearances, ring to shaft and shaft to linked cups. B marked the first at 25 px, describing an arch at left, and omitted the second. Cutting both isolates the shaft. Cutting one attaches it either to the cups or to the rounded shape. The raised work overhangs both sides.
- [47r](../../../../images/093_47r_1006166.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006166)), row 3, y826. A crossing, a falling loop and a turn after slants face linked cups at x528–579, 676–717 and 889–937 respectively. The last bar crosses uprights. Treating every bar as the same start would erase this difference.
- [96v](../../../../images/174_96v_1006245.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006245)), row 2, x918–1006 y500. Both readers counted one large opening from curled foot to ring even though a shaft from above enters it. The two sides of that shaft can be seen as separate clearances. At 77v x1578–1640 y898 A counted a gap from a crossed loop to stacked loops. B excluded it as possible clearance for a pendant. Agreement about low bodies cannot decide whether a gap was reserved for a drawing.

[Entries](entries.tsv) and [16 targeted inspection rectangles](sites.tsv) give further contrasts. The [Yale index](../../../../index.csv) has the local TIFFs, download URLs and SHA-256 values by scan number for all examples.

## Comparing the two lists

[A's notes](a/notes.md) and [raw list](a/intervals.tsv) and [B's notes](b/notes.md) and [raw list](b/intervals.tsv) were recorded separately on the same first three prose rows of scans 6, 11, 45, 93, 140, 153, 165, 174, 190 and 202. Each worked from geometric left and stopped at five conspicuous intervals per row. A's working threshold was about 16 native px and B's 25. B recorded fewer on some rows. The comparison was devised afterwards by A. This is exploratory. The two readers share the same images and sampling instruction. While checking the file format after scoring, I saw six earlier TSV descriptions from outside this sample (38–41, 84, 85). No images or data from those scans entered this work. I would not use this reader for a fresh test on them.

I required the same scan and row and bounded the absolute differences in **both** facing x coordinates and in local y. Ranks need not agree. The middle choice allows several pixels of edge uncertainty and about half a low body's height vertically. No competing matches occurred at these tolerances.

|Maximum error per x edge|y within 5|y within 12|Same row, ignore y|
|---:|---:|---:|---:|
|2|87|94|96|
|5|94|101|103|
|8|98|105|107|
|10|99|106|108|
|15|99|106|108|

At 8 and 12 px there were 105 shared openings, 45 A-only and 36 B-only. Of the 45, 36 were narrower than 25 by A's estimate. Of the 36, 32 lay beyond A's fifth opening. These unmatched counts mix stopping rules, different edge judgments, coordinate mistakes and decisions about illustrations. They do not measure error rates. For instance on 23r row 2 B placed the start of an opening at x550 and A at x560. Both put its end at x606. On 84r row 3 near x540 A judged the gap at 30 px and B below 25.

**Correction to A's coordinates.** On 2v row 2 A's y estimates sit roughly 30 px too high. The low bodies are near y785–815. The second interval at x940–978 points into joined ink. The described falling loop and paired cups fit x1015–1053 near y788. The original observation stays in place and the proposed correction earns no match. A's third and fourth agree closely with B horizontally but fail the y test. No 2v row 2 sites enter the 105. [Alignment](alignment.tsv) gives both sets of unmodified coordinates and source line numbers counting the header as line 1.

## Does knowing one side narrow the other?

I used B's recorded local shape words as given. A's free descriptions remain alongside by line number. Agreement on position is no certification of shape identity. Within each sheet count every unordered pair of openings with the same left description **and** the same right description. Three identical pairs of flanks contribute three comparisons. Under a random rearrangement of the right descriptions the expected count per sheet is the number of comparisons sharing a left description multiplied by the fraction of all comparisons sharing a right description. Sum over sheets. This accounts for unequal frequencies without privileging a direction.

|Sample and comparison group|Openings|Repeated pairs|Expected|Middle 95% of shuffles|
|---|---:|---:|---:|---:|
|Shared, sheet|105|45|39.40|32–48|
|Shared, row within sheet|105|13|13.07|10–16|
|Shared, sheet and B width below 40 or at least 40|105|21|21.06|15–27|
|Both widths at least 35, sheet|66|11|12.95|9–17|
|Both edge and y differences at most 5, sheet|94|42|38.05|31–47|
|Edges within 15, ignoring y, sheet|108|45|39.74|32–49|
|All B selections, sheet|141|67|61.05|51–73|

The modest excess on whole sheets was concentrated on 77v (16 versus 11.21 expected). On 90r there was only one repeat versus 3.35 expected. Grouping by row or approximate gap width leaves almost exactly the expected count. Those narrower comparisons have fewer possible rearrangements. The shuffles assume exchangeability inside each group and do not preserve neighbouring repetitions. Their ranges describe this rival model only. The observations are sparse, selected from the left, and cannot rule out a dependence in other passages or finer distinctions. A useful next test would compare longer continuations after angular heads against equally common alternatives on the same row, carrying both proposed divisions through the comparison.

Run `python3 compare.py` in this folder to rebuild [alignment.tsv](alignment.tsv) and [comparison.tsv](comparison.tsv) and print the tolerance grid. [The script](compare.py) uses 10,000 right-side permutations per sample with seed 20261218. Source TSVs are read only.
