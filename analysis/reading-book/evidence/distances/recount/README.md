# Which pairs stand alone in alternating runs?

**Try a division after G75 when there is room between the low strokes. Leave a longer group possible when that room is missing.** The recount gives us a way to compare passages. It establishes no word or translation.

I used the [ninth edition](../../../../../analysis/reading-book/readings.js) and existing reader records only, without interpreting the photographs afresh. From the project root run `python3 analysis/reading-book/evidence/distances/recount/audit.py` and compare the output with [the saved summary](../../../../../analysis/reading-book/evidence/distances/recount/summary.txt). The [script](../../../../../analysis/reading-book/evidence/distances/recount/audit.py) independently cuts the published order into maximal alternating runs of at least four sites. It drops the ten overlapping or excluded scans listed in the script, detached rows, rows with inside breaks and all except straight lines. It never crosses fragments. G13 is expanded in the book. All parts of one physical site stay together. Only firm single sites in the book qualify. The script checks all [published run results](../../../../../analysis/reading-book/evidence/distances/series-results.tsv) and the [merged readings](../../../../../analysis/reading-book/evidence/distances/series-observations.tsv) against the original packets, 310 positions for each reader across 38 scans. The [source register](../../../../../analysis/reading-book/evidence/distances/series-sources.tsv) supplies photograph metadata and checksums.

## The space on both sides

In the [pair table](../../../../../analysis/reading-book/evidence/distances/recount/pairs.tsv), 18 of 105 pairs starting with G64 have clear space before and after according to both readers. Sixteen also have a close interval inside, in 16 runs on 13 scans. Both readers identified both sites firmly in all 16. At 24006007 and 175017013 the interior spacing remains open. None of the 66 reverse pairs has both flanks clear. These are counts of overlapping windows. Only 82 and 65 respectively have all three intervals available without crossing a drawing or an edge. Restricting to flanks within the alternating run leaves four close pairs with clear space on each side among 14 starting with G64 and none among 53 in reverse. No maximal run has both outer flanks clear. An edge never counts as clear.

For example, on [f83v row 7](../../../../../analysis/reading-book/index.html#152/152007023/0), both readers measured 54 px before 152007023, 7 px between it and 152007024 and 26 px after the latter. See x1487–1675 y653–730 on the [local photograph](../../../../../images/152_83v_1006225.tif) or [Yale original](https://collections.library.yale.edu/download/tiff/1006225).

## A relative difference can hide a missing division

The [chain table](../../../../../analysis/reading-book/evidence/distances/recount/chains.tsv) uses internal intervals only. For each column both readers must separately meet the condition. Positive means a larger median after G75. Ordered means every internal interval after G75 exceeds every one after G64. Categorical means every internal interval after G75 is called clear and every one after G64 close. The numerical bands, applied here as a sensitivity check, require 20–150 px and 0–6 px respectively. These bands came from box distances, a different measurement.

| Selection | Runs | Positive | Ordered | Categorical | Numerical bands |
|---|---:|---:|---:|---:|---:|
| All | 52 | 50 | 47 | 32 | 11 |
| No internal drawing over 150 px | 51 | 49 | 46 | 32 | 11 |
| Also firm identifications throughout | 34 | 33 | 31 | 24 | 9 |
| Also in agreement on a definite spacing category throughout | 28 | 27 | 25 | 24 | 9 |
| Same criteria, at least five sites | 5 | 5 | 3 | 3 | 0 |

The drawing at 90006021 interrupts the run. The drawing at 96008031 is outside its run. A span over 150 px never contributes a clear flank. Among the 28 firm runs with definite spacing, 25 share no positions with the [earlier paired study](../../../../../analysis/reading-book/evidence/distances/observations.tsv). Of those 25, 23 meet the categorical test. This is a retrospective check.

The strongest counterexample to **always dividing between pairs** is [f39r row 6](../../../../../analysis/reading-book/index.html#77/77006025/0), x1235–1457 y732–807. The [first](../../../../../analysis/reading-book/evidence/distances/bud/1.tsv) and [second](../../../../../analysis/reading-book/evidence/distances/bud/2.tsv) readers give 29 px before 77006025 and 41 after 77006028. The three interiors are 6, 10, 6 px and 7, 9, 7 px. Both call all three close. Of [67 four-site windows](../../../../../analysis/reading-book/evidence/distances/recount/fours.tsv), this is the only one with two clear outer spaces and no drawing inside. No two consecutive pairs are both visibly isolated. [Local photograph](../../../../../images/077_39r_1006150.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006150)

On [f108r row 1](../../../../../analysis/reading-book/index.html#193/193001058/0), 193001058–061 at x2127–2250 y229–304, both readers give 9, 9, 13 px. Even the median goes the other way. The earlier [first](../../../../../analysis/reading-book/evidence/distances/birch/1.tsv) and [second](../../../../../analysis/reading-book/evidence/distances/birch/2.tsv) records give 10, 9, 13 and 1, 9, 14 px with the final interval doubtful for the second reader. All four call the central 9 px close. [Local photograph](../../../../../images/193_108r_1006264.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006264)

A variable ending on a longer group could produce the same preference. A recurring clear break **inside** a proposed pair with close flanks, or firm reverse pairs isolated on both sides in new passages, would weaken the preference itself. To support two independently repeated words, look for adjacent pairs with clear room before the first, between them and after the second, then test whether the same pair can replace a complete group elsewhere.
