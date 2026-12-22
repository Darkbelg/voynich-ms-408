# Does an apparent opening predict the group before it?

**Leave internal sentence breaks open.** Given two possible word spaces on a scan with the same signs immediately before and after each, the stronger opening picked out the stronger closing about half the time. A twelve-site parallel does give us a place to try a space and read on across a line turn.

## Read through the turn

On [f81v row 18](../../../../analysis/reading-book/index.html#148/148018021/0), ink 148018016–027 spans x1553–1940 y1468–1558. The 21 px box interval after 021 corresponds to an ordinary wrap on [f82v](../../../../analysis/reading-book/index.html#150/150001049/0). Follow 150001044–049 at x2325–2488 y587–654 into 150002001–006 at x917–1083 y693–773. Both six-site halves appear at proposed entry boundaries elsewhere, but at different ones. [Witnesses](../../../../analysis/reading-book/evidence/insideentry/witnesses.tsv#L211-L222) · [f81v local](../../../../images/148_81v_1006221.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006221) · [f82v local](../../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223)

A [follow-up search ignoring gaps](../../../../analysis/reading-book/evidence/insideentry/parallel.tsv) finds this stretch twelve times within a straight fragment and once across an ordinary turn. Eight match the target's variant tags, all blank. Each of the twelve internal copies has a recorded division after site six. Eleven have their widest box interval there. Try a second division after site two too. Ten internal copies and the wrap have a recorded space there. On [f76r row 5](../../../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210), ink 137005030–041 at x1176–1586 y525–626 has 31 px after two and 19 after six. The two f78v copies lack the earlier division. These are index leads, without fresh readings of the photographs.

[Exchanging the halves](../../../../analysis/reading-book/evidence/insideentry/pattern.tsv) within scans gives 7.03 expected matches among 2,817 firm twelve-site windows preserving the facing signs. Fixing three sites either side gives 8.26 among 1,029. At the latter sites, exchanging which windows have the largest gap in the middle predicts 7.38 of twelve. Overlap and selection after seeing this repeat make the excess a lead only.

## Which closing goes with which opening?

Use independently learned entry odds for each side at proposed entry turns versus ordinary wraps. At two disjoint internal gaps on the same scan, give the higher scoring opening the higher scoring closing. Exclude opening ties. Give half credit for closing ties and equal weight to scans. Comparisons reuse sites.

| Matched comparison | Development | Reused reserve |
|---|---:|---:|
| Same facing sites | 49.1% of 14,746 | 48.7% of 3,932 |
| Also same group lengths | 48.8% of 554 | 51.5% of 151 |
| Also same two sites on each side instead | 49.6% of 4,493 | 49.1% of 988 |
| Only one opening doubles baseline odds or better | 52.1% of 2,415 | 42.4% of 247 |
| Earlier group available, actual preceding group | 44.7% of 5,664 | 50.6% of 1,804 |
| Same comparisons, one group farther back | 48.4% | 52.9% |
| Close central interval instead of wide | 49.8% of 239,143 | 49.2% of 54,397 |

The primary reserve comparison won on nine scans and lost on nine with three ties. [Omitting scans 183–206 from training](../../../../analysis/reading-book/evidence/insideentry/earlier-training.tsv) gives 49.0% and 51.4%. At actual turns, openings rank entry above wrap in 81.1% and 98.2%, closings in 63.0% and 50.3%. Only nine eligible reserve entry ends were available. Layout labels may reflect prominent initials and available space. This limits what the turn comparison tells us.

For a [reversal on f113v](../../../../analysis/reading-book/evidence/insideentry/choices.tsv#L18296) compare row 2 after 200002027, x1331–1632 y262–344, with row 17 after 200017011, x677–994 y1150–1235. Both have four sites before and five after the gap. Row 2 has the higher scoring opening but the lower scoring closing. Its full left group occurs at three training wraps and no entry ends. Row 17 has one wrap and three entry ends. Neither full opening occurs at a training turn. [Local](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271)

[Require exact groups instead](../../../../analysis/reading-book/evidence/insideentry/complete.tsv). Among 1,271 eligible reserve gaps, 15 have complete groups each witnessed at a training entry in its respective role. Exchanging right groups within scan and both facing sites, including self, predicts 13.73. No pair occurs together at a training entry. Only the f81v pair among those fifteen occurs together at a training wrap. Keeping tags gives the same counts. Repeated pairs concentrated at entries and also predicting each other inside lines on other leaves would change the verdict.

## Reproduce

From the repository root run `python3 -B analysis/reading-book/evidence/insideentry/test.py`, then the same command with `follow.py`, `parallel.py` and `pattern.py`. [Plan](../../../../analysis/reading-book/evidence/insideentry/plan.md) · [Training counts](../../../../analysis/reading-book/evidence/insideentry/training.tsv) · [Sites](../../../../analysis/reading-book/evidence/insideentry/sites.tsv) · [Scans](../../../../analysis/reading-book/evidence/insideentry/scans.tsv) · [Totals](../../../../analysis/reading-book/evidence/insideentry/totals.tsv) · [Source records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

[Edition ten](../../../../analysis/reading-book/readings.js), SHA-256 `cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210`. Follow the [common split](../../../../analysis/reading-book/evidence/design.md) and [transition filter](../../../../analysis/reading-book/evidence/model.py), excluding parts and 129–130. Count joined locations once with all parts, G13 expanded, variants pooled unless specified. Take one to eight firm locations each side delimited by 20–150 px intervals, −25 to 19 px inside. Close controls replace only the middle interval with −25 to 6 px. Learn from sign tuples alone. Starting at the training entry fraction, update from the facing site outwards at each matching length, then once for the exact group. Add five prior observations at the preceding fraction at each step. Scores are log base two odds relative to the training baseline. Repeated counts can exaggerate differences, so use ranks. The exact matches, variant checks, training restriction and twelve-site search are exploratory.
