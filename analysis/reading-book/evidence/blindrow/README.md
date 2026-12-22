# Can either line restore a whole opening?

**Keep both readings of the turn open.** The previous four locations failed to recover whole openings more reliably across ordinary turns than across proposed stops. The following context often raised the probability of the right answer on ordinary lines. Its advantage disappeared when the comparison lines shared the nearest sign. Use such matches to look for parallel passages. They cannot yet supply a lost opening or settle where a sentence ends.

## Where the same clue gives different answers

* On f107v both [row 29](../../../../analysis/reading-book/index.html#192/192029001/0) and [row 43](../../../../analysis/reading-book/index.html#192/192043001/0) follow strong ¶ proposals. The four locations after the first recorded group agree, a pair of shafts and three additional cups. The model picks the same opening for both. It succeeds on 192043001–003 (x517–641 y2690–2792) but fails on 192029001–003 (x533–637 y1808–1888). Only the first assignment differs, G7b on 43 and G3 on 29. The trial spaces after both groups are tentative. [Local](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263)
* After ordinary turns on f81r, the next four locations agree at 147013005–008, 147025004–007 and 147031004–007. Three different openings precede them. The guess succeeds on [row 31](../../../../analysis/reading-book/index.html#147/147031001/0) (x382–516 y2560–2619), fails on [25](../../../../analysis/reading-book/index.html#147/147025001/0) (x393–551 y2211–2259) and [13](../../../../analysis/reading-book/index.html#147/147013001/0) (x467–621 y1479–1538). [Local](../../../../images/147_81r_1006220.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006220)
* Looking back on f113v, 200015047–050 and 200045047–050 agree. The forecast fits [200016001–002](../../../../analysis/reading-book/index.html#200/200016001/0) (x460–568 y1094–1134), misses [200046001–004](../../../../analysis/reading-book/index.html#200/200046001/0) (x549–757 y2881–2957). The first turn has an open division, the second a tentative dot. Neither has a proposed stop. [Local](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271)

These are selected book matches after scoring, without new photograph judgments. The successes and failures above survive distinguishing tags and separately using the trial cuts.

## Complete first runs recovered

Hide the first original run up to a recorded clear or possible space. Supply no width, length or coordinates. Learn separately from openings of the same kind on other scans. Each cell counts exact first choices over the entire sample. A previously unseen run always misses.

| Sample | Cases | Seen in training | Most common | Previous four | Following one | Following four | Both fours averaged |
|---|---:|---:|---:|---:|---:|---:|---:|
| Development turns | 2,259 | 1,522 | 106 | 44 | 95 | 62 | 64 |
| Development ¶ | 387 | 99 | 0 | 1 | 2 | 1 | 1 |
| Reused reserve turns | 428 | 315 | 22 | 7 | 25 | 12 | 13 |
| Reused reserve ¶ | 87 | 34 | 8 | 0 | 1 | 3 | 0 |

**Previous line.** Replace its last four locations with those of every other eligible line pair of the same kind on that scan sharing neither row. On 13 reserve scans with both kinds, real endings give 5/305 exact ordinary openings against 5.57 expected, and 0/81 after ¶ against zero expected. For the actual answer, compare log probabilities in bits against the average across replacements. Weight scans equally. Gain at turns minus gain at ¶ was −0.142 bits in development and −0.113 on reserve (descriptive 95% range −0.504 to +0.303 from 10,000 resamples of eight leaf clusters, seed 408). We cannot rule out a link. The training sample for stops is particularly small.

**Same line.** Apply the same control to the four sites after the gap. On seven reserve scans with a control matching the nearest following site in both classes, ordinary openings give 7/171 exact against 3.65 expected using any replacement, but 8.83 expected matching that site. After ¶ the corresponding counts are 2/53 against 0.67 and 2.00. Turn minus ¶ gain on these same targets falls from +0.496 to −0.123 bits. In development it falls from +0.722 to essentially zero. The comparison holding the subset fixed was added after scoring. An editorial cut or a recurrent edge pairing could produce this effect.

## Reproduction

Run `python3 -B analysis/reading-book/evidence/blindrow/test.py` and `python3 -B analysis/reading-book/evidence/blindrow/follow.py` from the repository root. See the [plan and edition 12 checksum](../../../../analysis/reading-book/evidence/blindrow/plan.md), [book](../../../../analysis/reading-book/readings.js), [rows](../../../../analysis/reading-book/evidence/model.py), [split](../../../../analysis/reading-book/evidence/design.md) and [source records](../../../../analysis/dictionary/10-review/corpus/sources.csv). Six bands rotate out of training. Reserve uses all eligible development scans. Require firm sites in the target and both windows. G13 expands inside one ink location. Keep both stop strengths and pool turns with and without dots. The trial-cut sensitivity check depends partly on earlier fits. No earlier study or scan was blind to all prior work.

[Predictions and original boxes](../../../../analysis/reading-book/evidence/blindrow/cases.tsv) identify guesses by a training occurrence. Unseen groups share an unknown probability for the bit score alone. [Scores](../../../../analysis/reading-book/evidence/blindrow/scores.tsv) · [Contrasts](../../../../analysis/reading-book/evidence/blindrow/contrast.tsv) · [Script](../../../../analysis/reading-book/evidence/blindrow/test.py) · [Follow-up](../../../../analysis/reading-book/evidence/blindrow/follow.py) · [Fixed subsets](../../../../analysis/reading-book/evidence/blindrow/follow.tsv)
