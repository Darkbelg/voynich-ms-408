# Can the following four locations recover the initial?

**Keep G7 and G3 distinct. Search for the following four locations on their own as well.** They can recur after either initial and after a gap. They do little to recover which initial the book gives. Dropping the initial sometimes helps distinguish entry openings from ordinary wraps. The evidence is too weak to mark a statement start or infer a meaning.

## One continuation, three ways to find it

The [working assignments](../../../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv) give these examples, selected after scoring. No new visual judgments. Coordinates are original pixels.

* [f80v row 23](../../../../analysis/reading-book/index.html#146/146023001/0) starts with G7m at 146023001–005, x889–1058 y1777–1876. [Row 38](../../../../analysis/reading-book/index.html#146/146038001/0) has G7b at 146038001–005, x821–976 y2717–2786. [Local](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219)
* [f99r row 13](../../../../analysis/reading-book/index.html#175/175013001/0) starts with G3b at 175013001–005, x352–550 y2982–3121. The next four group numbers agree with both examples on f80v. The fourth location here carries a G3a tag, absent on f80v. [Local](../../../../images/175_99r_1006246.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006246)
* [f103r row 45](../../../../analysis/reading-book/index.html#183/183045039/0) has the four after G75 and a 29 px box gap at 183045039–043, x1802–2000 y2600–2705. They span two indexed runs in all four cases. [Local](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254)

For those four locations, [training matches](../../../../analysis/reading-book/evidence/firsttail/reserve-cases.tsv#L78) are 3/823 after G7, 11/9,537 after G3 and 113/14,971 after a gap. Equalising opportunities favours G7 over G3 for all three openings. It necessarily misses f99r. An intact initial plus a frequent continuation could explain all three.

## What transfers

Hide the first location at eligible entry starts and choose the better matching interior initial. Development recovered 127 of 191 G7s with four more ties, and 51 of 133 G3s. Reserve recovered 34 of 53 G7s and 11 of 29 G3s with one more tie. Giving ties half credit and weighting the two classes equally gives **52.9% and 51.9%**. Always guessing G7 would recover more total initials in each set.

Compare every opening with each ordinary wrap on its scan starting with that same initial. Choose the opening by the larger improvement over keeping the initial. Pairs share rows. Counts are wins / ties / losses.

| Rule | Development | Reused reserve |
|---|---:|---:|
| Swap initial | 114 / 2 / 105 | 60 / 0 / 34 |
| Drop initial | 127 / 1 / 93 | 73 / 0 / 21 |
| Drop, use first follower frequency alone | 102 / 55 / 64 | 49 / 22 / 23 |
| Swap, also match first follower | 23 / 2 / 30 | 10 / 0 / 12 |
| Drop, also match first follower | 28 / 1 / 26 | 14 / 0 / 8 |
| Drop, match first follower, predict margin star instead | 14 / 0 / 16 | 10 / 0 / 12 |

The strongest case for dropping is the 73 wins, with more wins than losses on eight of ten scans. Requiring a wide gap before the two interior initials still gives 67 wins. Yet dropping beats keeping outright on only 46/82 openings and 23/44 ordinary starts. A relative improvement can occur even when keeping wins both comparisons. With the next sign fixed, evidence for a longer pattern is sparse and inconsistent across the two targets. I would reconsider if the longer continuation predicted independently marked restarts on more pages after that control.

## Reproduce

From `analysis/reading-book` run `python3 -m evidence.firsttail.test` and repeat with `--reserve`. [Plan and recorded development adjustment](../../../../analysis/reading-book/evidence/firsttail/plan.md) · [Code](../../../../analysis/reading-book/evidence/firsttail/test.py) · [Development](../../../../analysis/reading-book/evidence/firsttail/development.tsv) · [Cases](../../../../analysis/reading-book/evidence/firsttail/development-cases.tsv) · [Reserve](../../../../analysis/reading-book/evidence/firsttail/reserve.tsv) · [Cases](../../../../analysis/reading-book/evidence/firsttail/reserve-cases.tsv)

Use [book data](../../../../analysis/reading-book/readings.js), [earlier star alignments](../../../../analysis/sentences/endings.tsv) and the [existing split](../../../../analysis/reading-book/evidence/design.md). Layout readers could see initials. Stars can be misaligned. Reserve pages were used in previous work. Count each firm physical location once per window with G13 expanded inside it and variants pooled. Overlapping windows are allowed. Each pool supplies as many draws with replacement as the smallest pool. For each of four prefix lengths sum the chance of at least one match, giving an expected best length out of four. Score differences within 1e-10 tie. Case examples show one longest match per pool including the preceding location. The [earlier comparison with Bouchard](../../../../analysis/reading-book/evidence/prior.md) describes the related deletion test on transcribed groups. [Image sources and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)
