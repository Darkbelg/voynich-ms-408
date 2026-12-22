# How many stems reach the line?

On [f20v](../index.html#40) a high eye sits several low marks to the right of a single tall stem. The stroke below that eye bends back to the left above the writing. On [f21r](../index.html#41) the return crosses the one long stem and curls on its left. Compare the compact example at 37001001. I would keep these wide forms with G7, preserving their width and the individual marks underneath.

![Openings of eight consecutive pages and the wide form within the first line of f21v](arms.png)

The orange line marks the indexed width. Magnification varies. The second example on f21v is particularly useful. Its long arm extends to the left **and** right above low pairs. Neither pair crosses the tall stem. On the very same line, the opening shape has two shafts that reach body height, the feature used for G3. A wide [high link](links.md) can also have two shafts. Width alone cannot distinguish them.

The middle of the left shaft at 38001001 is extremely faint. Its lower length is aligned with the left side of the upper figure and the return passes through that alignment. An independent shaft descending from the high right loop would change the reading. No such line is visible here. This lets us compare the opening sequences without folding the low marks underneath into the tall shape. It leaves the function of the long arms unknown.

## Selection and coordinates

This comparison arose while examining f19v through f21v. I took the first indexed non-feature below y300 on each of scans 035–042 in run and ink order and included all other such boxes wider than 146 pixels. I chose this range and cutoff after seeing the pages. The images test a proposed distinction and give no estimate of its frequency. Five examples already had labels in the index. The four recorded as questions also appear in the independent [f19v–f20v](f19v-20v/compare.tsv) and [f21r–f21v](f21r-21v/compare.tsv) comparisons.

| Folio | Ink | Original x · y | Stems at body height | Earlier index |
| --- | --- | --- | --- | --- |
| f18r | 35001001 | 238–556 · 344–510 | One | G7 |
| f18v | 131701 | 1431–1508 · 445–538 | Two | G3 |
| f19r | 37001001 | 353–426 · 437–523 | One | G7 |
| f19v | 38001001 | 906–994 · 388–532 | One, pale | ? |
| f20r | 39001001 | 500–547 · 555–690 | Two | G3 |
| f20v | 40001001 | 803–1071 · 518–700 | One, pale | ? |
| f21r | 41001001 | 330–561 · 580–744 | One | G7 |
| f21v | 42001001 | 847–904 · 481–582 | Two | G3 |
| f21v | 42001009 | 1174–1346 · 457–569 | One | ? |

See the [local colour scans, Yale originals and source records](progress.md#ordinary-yale-colour-originals). Run `python3 review/arms.py` from `analysis/parallel` to check the file hashes and reproduce the plate.
