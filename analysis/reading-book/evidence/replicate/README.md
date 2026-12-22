# Independent recount of the secondary tests

**Keep the space before G1 as a search option and try dividing after G75.** The row-order result transfers to other scans. No test here establishes a word, sentence or meaning. These are new calculations on the same book, with the original results known in advance. They supply no independent judgment of the ink.

## What to try when aligning passages

* [G1](../../../../analysis/reading-book/evidence/morph/README.md) precedes G87 in 672 of 694 reserved cases after the four selected predecessors. The recorded boxes leave at least 20 pixels before G1 in 540 of those 672 cases and after G1 in none. The G1 rate after G75 exceeds that after the other predecessors by 39.2 percentage points on 588 sites matched by scan and all five following signs including variants. Also requiring a gap of at least 20 pixels before either opening and matching the horizontal quarter containing the predecessor’s right edge leaves **+36.9 points on 337 sites**. We use the original weighting by product of group sizes divided by their sum. Compare [f81r row 8](../../../../analysis/reading-book/index.html#147), ink 147008005–011 and 147008019–024. The same context admits both choices. A short element written against its neighbour and a spelling convention both fit.
* In the [cup families](../../../../analysis/reading-book/evidence/frames/README.md) only 1/833 has an internal interval of at least 20 pixels and 610/808 have one after G75. Broaden the sample to all readable G75 triples at distinct ink numbers inside reserved straight fragments. Of 1,790, **1,283** have that much space only after G75, **72** only before, **3** on both sides and **432** on neither. Compare [f66r row 15](../../../../analysis/reading-book/index.html#119), ink 119015024–028, a reversal. Keep the alternative cut searchable.
* For [row order](../../../../analysis/reading-book/evidence/syntax/README.md), frequencies at locations 5–16 recover 74 of 97 first versus second pairs. Keeping variants separate gives 71. Pooling G7 with G3, G6 with G4 and G5 with G2 gives 54. Leaving one entire development band out at a time gives 344/453, 341/453 and 256/453 respectively. The original model still wins 44/65 reserved pairs containing neither G6 nor G7 in the samples and 26/41 when G5 counts also agree. Shifting that rule down one row gives 32/62. Matching openings to their own closings against a neighbouring swap gives 17/38. Row position remains a sufficient competing explanation.

## Do overlapping views matter?

The [plan](../../../../analysis/reading-book/evidence/design.md) excludes possible repeat views and adjoining foldout scans from final training. The original [morph](../../../../analysis/reading-book/evidence/morph/test_g1.py), [wrap](../../../../analysis/reading-book/evidence/wrap/test_wrap.py) and [label](../../../../analysis/reading-book/evidence/labels/measure.py) scripts retain eligible observations there. I repeated these comparisons omitting scans 128–130, 132, 156, 164–165, 171, 179 and 181 from training. The reserved straight sites stay the same except where the smaller label dictionary changes which strings match.

| Measure | Original selection | With exclusions |
|---|---:|---:|
| G1 prediction loss in bits by scan band, adding predecessor, adding continuation | 0.987 / 0.862 / 0.868 | 0.987 / 0.862 / 0.867 |
| Training labels for edge scores | 537 | 400 |
| Edge score against shifts at 475 wraps / 46 joins | 86.0% / 88.0% | 86.3% / 89.1% |
| Detached types repeated inside straight fragments | 171/445 | 145/340 |
| Both outside intervals wider than every inside interval | 656/2,205 | 637/2,104 |

On the **same 328** eligible matches after exclusions, 22.3% have wider positive intervals on both sides. Controls matched by scan, length, physical interval count and development frequency class give 9.2%. Adding identical endpoint signs raises the control rate to 18.9%. With the original sources the corresponding figures are 21.4%, 8.9% and 17.7% across 359 sites. Much of the advantage follows from the endpoint signs. Overlapping matches and reused controls preclude treating these as independent trials.

## Reproduction

Run both commands from the repository root with Python 3.10 or later.

```sh
python3 -B analysis/reading-book/evidence/replicate/check.py
python3 -B analysis/reading-book/evidence/replicate/edges.py
```

[Counts and order](../../../../analysis/reading-book/evidence/replicate/check.py) and [edges](../../../../analysis/reading-book/evidence/replicate/edges.py) used the pre-inspection [reading book](../../../../analysis/reading-book/readings.js), then SHA-256 `51d0b3ca061562f9d59764fc0e458768e37554b26d7b5c9c31d33c45e0ef9e71`. This differs from the [historical hash](../../../../analysis/reading-book/evidence/syntax/freeze.md). The central counts above reproduce on this version. G13 stays expanded. Cuts require separate ink numbers. Parts share one physical site in the row, cup and wrap tests. Aliases never add a site. Base signs pool variants unless stated. Open and tentative signs cannot match, and missing row features retain their positions. Examples come from the original reports with [source records](../../../../analysis/dictionary/10-review/corpus/sources.csv). See [f81r locally](../../../../images/147_81r_1006220.tif) or at [Yale](https://collections.library.yale.edu/download/tiff/1006220), and [f66r locally](../../../../images/119_66r_1006192.tif) or at [Yale](https://collections.library.yale.edu/download/tiff/1006192).
