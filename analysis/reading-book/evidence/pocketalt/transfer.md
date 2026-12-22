# Does G13 recur in the same position on other pages?

**The prediction failed.** After G3, two separate G296 and G64 on f113r–v I expected at least one G13 close to G64 with room after it. There was no G13 even without the spacing requirement. G75 followed 16 of the 18 matches, 11 with the specified spacing. The other successors were G87 and G57, with respectively 0 and −4 px after them. Neither looks like a clear replacement ending on this measure.

Use G75 as the first guess when comparing damage. Keep G13 for comparisons on pages such as [f114r](../../../../analysis/reading-book/evidence/pocketalt/README.md), where the longer match is recorded. Neither result decides whether the whole group is one word.

## What shortening changes

Each row retains that many locations from the right of the six ending in G64. Counts include all assigned successors. The fraction and 95% Wilson limits apply only to the choice between G13 and G75. Sites recur within pages, so the intervals can understate uncertainty.

| Retained | All reserve successors | G75 | G13 | G13 among the two | G75 and G13 on f113r–v, out of all |
|---:|---:|---:|---:|---:|---:|
| 1 | 1,337 | 713 | 234 | 24.7% (22.1–27.6) | 157 and 24 of 230 |
| 2 | 446 | 396 | 12 | 2.9% (1.7–5.1) | 93 and 2 of 108 |
| 3 | 109 | 98 | 1 | 1.0% (0.2–5.5) | 25 and 0 of 28 |
| 4 | 72 | 64 | 0 | 0% (0–5.7) | 16 and 0 of 18 |
| 5 | 49 | 42 | 0 | 0% (0–8.4) | 10 and 0 of 12 |
| 6 | 31 | 25 | 0 | 0% (0–13.3) | 4 and 0 of 6 |

On [f113r line 17](../../../../analysis/reading-book/index.html#199/199017024/0), 199017022–024, x1083–1289 y1142–1213, G13 follows just the final two with −2 px before it and 23 px after. On line 34, 199034038–044, x1788–2021 y2140–2242, all six precede G75 with −8 and 22 px. [Local](../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270)

The longest reserve match before G13 retains three locations on [f107r line 10](../../../../analysis/reading-book/index.html#191/191010040/0), 191010037–040, x1621–1883 y712–757, with 0 px before G13 and 49 px after. These are book measurements for checking, without new photograph review. [Local](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262)

## Is there a wider shift?

In development, from scans 183–194 to 195 onward, G13 among the two choices rose from 1.0% to 10.2% after the four. The increase was smaller after other G64 sites (18.3% to 20.7%), after the matching two without the four (7.5% to 11.1%) and after any assigned location (24.9% to 27.9%). The full six gave 5/51 in the later region, similar to the shorter control there.

On the corresponding reserve faces, f107r–v to f113r–v, the four stayed at zero. The controls **fell** from 20.8% to 14.5%, 8.5% to 2.5% and 37.5% to 33.1%. The difference in changes appears positive solely because the controls fell. The closer control reverses in one of four individual scan comparisons. There is no replicated increase. At f113r–v alone, 0/16 still gives an upper limit of 19.4%, compatible with 15/147 in late development. Only two faces per region entered this comparison.

For the same 64 reserve choices after four, predicting the G13 fraction from pooled development gave mean squared errors 0.04518, 0.00217, 0.00121 and 0.00064 for lengths one through four. Fitting four by region worsened the error to 0.00294. On all 25 choices after six, pooled lengths two and six scored 0.00217 and 0.00035. Every choice in both tests was G75. Always assigning it probability one would score zero. This cannot show skill at picking out a rare G13.

## Method and files

[Prediction recorded first](../../../../analysis/reading-book/evidence/pocketalt/prediction.md) · [Script](../../../../analysis/reading-book/evidence/pocketalt/transfer.py) · [Frequencies and intervals](../../../../analysis/reading-book/evidence/pocketalt/frequencies.tsv) · [Locations](../../../../analysis/reading-book/evidence/pocketalt/reserve-sites.tsv) · [Scores](../../../../analysis/reading-book/evidence/pocketalt/transfer.txt)

From `analysis/reading-book` run `python3 -B -m evidence.pocketalt.transfer > evidence/pocketalt/transfer.txt`. Group 0 runs through 182, group 1 through 194, group 2 covers the remainder. The site table includes every reserve match of at least four and all G13 after two or more. Outcome 0 denotes another assigned successor. Strict means −25 to 6 px before and 20–150 px after the successor.

Use straight segments from the [reading book](../../../../analysis/reading-book/readings.js), collapsing shared ink IDs via [Site](../../../../analysis/reading-book/evidence/model.py), pooling variants and keeping expanded G13 inside one location. Ignore every proposed division, including row flags derived from them. This admits some additional rows compared with the development study. Omit partial scans and 129, 130, 140, 146 and 152. The [reserve](../../../../analysis/reading-book/evidence/design.md) has appeared in [other comparisons](../../../../analysis/reading-book/evidence/frames/README.md). Only this prediction was set aside here. [Source register](../../../../analysis/dictionary/10-review/corpus/sources.csv)
