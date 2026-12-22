# How far does the seven repeat?

**Try the next ring and paired shafts as a new opening. Leave the ending open.** Both full triples occur on f108. The stronger lead on that leaf is two lines with eight successive openings. Each of the first seven groups ends in a descending pocket. The eighth changes at the line end. This helps locate possible divisions, but gives no translation or general sentence rule. All observations below are from edition 21 assignments and boxes. No new photograph readings.

## Two lines worth comparing

Search for G87 followed by G3, including a preceding G1 where present. Allow one to four firm locations after G3 before the next opening. Use no spaces or ending conditions. The [search](../../../../analysis/reading-book/evidence/echo22/chains.tsv) gives only two chains of eight, none longer. Both reach the right edge. Each drops one G1, in different places.

* [f108v, line 40](../../../../analysis/reading-book/index.html?divisions#194/194040008/0), 194040008–054, x955–2439 y2447–2572. After the opening, the first three have two cups, double loop and pocket. The fourth has G2 and pocket. The next two have two cups and pocket. The seventh lacks G1 and has one cup, double loop and pocket. The last ends with the expanded G13 location. The seven intervening box gaps are 22, 13, 12, 18, 9, 23 and −4 px. [Local scan](../../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265)
* [f108r, line 31](../../../../analysis/reading-book/index.html?divisions#193/193031010/0), 193031010–055, x638–2154 y1971–2107. The fifth lacks G1. The eighth ends with G57 and G54. Gaps are 18, 16, 27, 33, 25, 17 and 16 px. [Local scan](../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264)

**Photograph test.** Check for a low separation after 194040050 despite overlapping boxes at x2254–2258, y2475–2571. Predict a wider interval there than within 194040046–050. Compare the corresponding last gap after 193031050 at x1980–1996, y1997–2104. A continuous low connection would weaken the proposed cut. Check separately for a double loop before the pocket in the first three groups on f108v and its absence in the fifth and sixth. The [earlier triple review](../../../../analysis/reading-book/evidence/flanks/README.md) questioned the cup count on the other side at 193048034–035.

Outside f108, the gap after a pocket before another opening exceeds all gaps inside the preceding stretch in 1,159/1,193 cases. The first such stretch already gives 807/833 and later stretches 352/360. Repetition adds little. After at least three successive pocket endings, another pocket occurs in 7/10 before another opening and 5/10 at an eligible row end. For row ends use the same length and certainty requirements through the last location. On [f77r](../../../../images/139_77r_1006212.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006212), 139034001–031, x864–2180 y1903–2059, all five stretches end with a pocket, even the last. On [f80v](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219), 146024006–025, x1103–1801 y1878–1988, the first three have two, one and zero cups before the pocket. The fourth has G57 and G54 even though another opening follows.

## Does doubling predict a third copy?

The [earlier 24 overlapping pairs](../../../../analysis/reading-book/evidence/flanks/turns/sevens.tsv) reduce to 22 starts on ten leaves. Two reach the line edge. Among the 20 testable pairs, 12 restart with G1, G87 and G3. Only two reproduce the remaining two G296, G64 and G75. Both are on f108, starting at 193048030 and 194040008.

| After two copies of the seven | Observed | Expected from first copies on other rows of each scan |
|---|---:|---:|
| Same three opening locations | 12/20 | 8.62 |
| One or two cups, double loop and pocket after G87 and G3, with or without G1 | 5/20 | 4.45 |
| Full seven | 2/20 | 1.91 |
| Full seven with seven firm places available in both samples | 2/18 | 2.00 |

All five testable pairs on f77r restart with the same three locations. Removing f77 and f108 leaves three restarts in nine against 3.56 expected. Predicting a restart by majority among pairs on other leaves scores 7/20. Predicting a full repeat the same way always says no and misses both triples. Two copies of the shorter one-cup form with G1 produce three full thirds in 15 against 1.01 expected. Matching the second G3 tag gives three in 14 against 2.63. These small, overlapping comparisons allow a local copying habit.

All three near returns to the seven that retain the loop and pocket have only one cup. Check 135078015–020 on [f75r](../../../../images/135_75r_1006208.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006208), x921–1128 y2683–2777, 139019015–020 on f77r, x880–1068 y1022–1127, and 204022037–042 on [f115v](../../../../images/204_115v_1006275.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006275), x2140–2320 y1459–1561. On f75r the full run at 135078001–033, x411–1595 y2660–2777, predicts two, two, one, one and two cups. See the [earlier G1 comparison](../../../../analysis/reading-book/evidence/leadone/README.md) for variable openings.

## Reproduce

From the reading book folder run `python3 -B -m evidence.echo22.test`. The [script](../../../../analysis/reading-book/evidence/echo22/test.py) verifies the [book](../../../../analysis/reading-book/readings.js) SHA-256 `0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84` or restores edition 21. Use [shared inventory](../../../../analysis/parallel/inventory.cjs) order through the book, joined locations once, G13 expanded at one location. Use firm assignments in straight fragments excluding partial scans, 129–130, open layouts, inside stops and detached rows. Match base G numbers and retain tip tags separately. Plain G3 leaves its tip unreviewed. A mismatch decides a failure immediately. An uncertain site or edge before a decision leaves the outcome blank.

[Copies](../../../../analysis/reading-book/evidence/echo22/copies.tsv) count consecutive identical base sequences from one, restarting on any change. [Controls](../../../../analysis/reading-book/evidence/echo22/matched.tsv) average outcomes after first copies of the same form on other rows of that scan, allowing them to start doubles too. Sum these averages once per matched second copy. [Scores](../../../../analysis/reading-book/evidence/echo22/scores.tsv) include controls restricted to a preceding pocket, same tip tag or seven firm places ahead. Ties in other-leaf voting predict no. These searches were chosen after inspecting the assignments. [Yale source register and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)
