# Do the same alternatives fit between unchanged neighbours?

I compared three consecutive complete runs of any length within the same indexed line segment. A **frame** is the ordered pair of outer runs. A variable frame has at least two different middle runs on different [leaf groups](../../cup-audit/design/folds.tsv). The comparison concerns possible reading units. The [visual book](../../parallel/README.md) supplies the shapes. I have made no fresh ink judgments.

**The same alternatives do recur. Shuffles that retain the adjacent pairs produce as many such substitutions on average.** In 22,453 eligible triples, 1,772 frames occur on more than one leaf group. Of these, 1,736 admit a change in the middle. Simply shuffling the interior runs within each segment gives 1,733 on average. A repeated frame alone is weak evidence for a grammatical slot.

| Test with the indexed divisions | Observed | Shuffle segment | Match scan, length and gaps | Keep adjacent pairs |
|---|---:|---:|---:|---:|
| Frames with a different middle on another leaf group | 1,736 | 1,733.17 | 1,708.38 | 1,706.71 |
| Two middles each seen twice within one frame across four groups | 6 | 3.60 | 1.87 | 10.61 |
| Same test with all four forms distinct | 4 | 1.16 | 0.75 | 4.80 |
| Pairs of middles sharing two different frames across four groups | 356 | 375.50 | 327.02 | 365.46 |
| Frames with an exact triple recurring across groups | 144 | 66.01 | 54.07 | 130.87 |
| Exact recurrence with three distinct runs | 120 | 46.43 | 40.63 | 102.12 |

The middle pairs in row four are unordered. Each alternative must differ from both neighbours, and left must differ from right in each frame. A frame can admit both exact recurrence and variation. The last three columns are means.

**The best competing evidence is the return of whole triples.** Even preserving adjacent pairs, just four of 496 draws reached 120 exact recurrences with distinct runs. But requiring clear gaps on both sides of the middle gives six versus 6.22 on that test. The four frames with two replicated alternatives also look interesting until the control preserves adjacent pairs. No such frame survives the clear-gap restriction, which cuts coverage to 5,962 triples. Joining all possible gaps leaves 7,466 triples with 118 variable frames against 119.82 in shuffled segments. Excluding disputed cups alone leaves 1,528 against 1,531.67.

I would test a proposed reading on complete repeated triples first. One with two clear internal gaps is ◆▲◈ · ★✦▼▼▷ · ◆◣✚ on [f7r row 10](../../parallel/index.html?lines#15/0/15015004/1), ink 15015004–011, x830–1391 y2503–2594 ([offline](../../../images/015_7r_1006088.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006088)), and [f32v row 3](../../parallel/index.html?lines#64/0/64005001/1), ink 64005001–008, x716–1288 y621–716 ([offline](../../../images/064_32v_1006137.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006137)). A reliable class of substitutes would have to predict new combinations on fresh leaves beyond what the two adjacent pairs already predict. This survey supplies no translation or evidence that two alternatives have the same meaning.

## A candidate to inspect

Two pairs of middle runs recur in two different frames across four leaf groups when both internal gaps must be marked clear. Here is the pair that also survives the [cup exclusions](../../cup-audit/corpus.py). The display changes just ◣ to ★. The outer boundaries of the three runs can still be doubtful.

| Left | Middle | Right | Mapped row and middle ink | Middle box in original pixels | Colour scan |
|---|---|---|---|---|---|
| ■✦□ | ◆●◣✚ | ◇▲■✦▼▼▷ | [f80r 42, 145032009–012](../../parallel/index.html?lines#145/0/145032009/1) | 876 2382 1063 2479 | [Offline](../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218) |
| ■✦□ | ◆●★✚ | ◇▲■✦▼▼▷ | [f107r 25, 191025011–014](../../parallel/index.html?lines#191/0/191025011/1) | 882 1628 1012 1704 | [Offline](../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262) |
| ◈✦▼▷ | ◆●◣✚ | ◇▲■✦▼▷ | [f78r 33, 141039004–007](../../parallel/index.html?lines#141/0/141039004/1) | 583 2548 809 2643 | [Offline](../../../images/141_78r_1006214.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006214) |
| ◈✦▼▷ | ◆●★✚ | ◇▲■✦▼▷ | [f77v 22, 140022026–029](../../parallel/index.html?lines#140/0/140022026/1) | 2077 2076 2226 2145 | [Offline](../../../images/140_77v_1006213.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006213) |

The two right neighbours differ by one recorded slant within a single outline. Treating these as unrelated contexts would exaggerate the evidence. And **two** is routine in shuffled line segments, with 274 of 496 draws reaching at least two. The examples give places to check the readings before proposing a role for either middle.

## Method and records

Run `python3 analysis/interchange/frames/test.py` on Linux with Node. The [program](test.py) reads the [display](../../grounding/display.cjs) with slants separate, ignoring variant suffixes. Its SHA-256 was `11f0d742c04e3d0b55e12265b40ad761f77885a0ce122c99e56d847a4544e0dc`. The [run table](../../dictionary/10-review/visual/symbols/words.tsv) supplies original IDs and gaps. Of 34,916 [mapped positions](../../parallel/lines/README.md), 43 on scan 206 have no run record. The other 34,873 form 4,772 segments. The [exclusion log](excluded.tsv) keeps 309 runs with links or flagged edges, 304 without every original ID in the display (including conservative exclusions of joins), one absent run and 1,312 with tentative, unknown or feature marks as barriers. The stricter cup test excludes 1,660 more. Nothing bridges a barrier, segment or row. Joining across every ordinary possible gap masks an entire joined unit if any part is barred.

For each rule, 496 draws per control use four batches of 124 with seeds 408–411. The first two controls shuffle eligible interiors, fixing masks and both segment ends. One keeps each segment's inventory, the other keeps the scan, guide count and surrounding gap flags. The third permutes the right neighbours of eligible triples within each scan and identical middle. It preserves both adjacent pair inventories exactly but treats overlapping triples as records and need not produce consistent rows. All counts are exploratory, including the follow-up checks for distinct forms and adjacent pairs.

[Counts, central 95% of draws and tail counts](summary.tsv) · [Six replicated frames and clear-gap examples](examples.tsv) · [All recurring frame locations](locations.tsv) · [Photographs, Yale links and checksums](../../grounding/sources.tsv). Flags describe whole frames except `reused_example`, which marks the first four qualifying locations found for each middle pair. Ink IDs repeat when several guides use one outline. Boxes give left, top, right, bottom. Gap labels include both exterior boundaries. Pixel gaps use the adjacent guides.
