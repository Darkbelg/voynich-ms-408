# Independent six-position check

The input was the reading book, edition 18, with SHA-256 `bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d` for readings.js. The replication uses the shared input functions in link19/base.py. It independently constructs the windows and their spacing classifications, trains the forecasts, and scores them. G13 expands inside one physical position. The neutral run collapses G3a, G3b and G3u to G3 on flanks only. These are numerical checks. They do not establish that a space marks a word or that the working transcription is correct.

From this directory run

```sh
python3 -B replicate.py
python3 -B replicate.py --neutral
python3 -B compare.py
python3 -B groups.py
```

The compressed files are keyed by scan, row and ink. At each depth the numerator and denominator give the exact probability assigned to the recorded target. A zero numerator on an unresolved record is a placeholder. No unresolved record enters the scores. First choices use integer comparisons throughout. Scores use log base two after flooring probabilities at 0.000001. The totals tables give mean log scores, and changes compare depth four to depth two. Positive values favour four.

The comparison uses both directions with full and neutral flanks. It checks every location, band, book and box subgroup, recorded answer, first choice, support count and recorded-answer log score against the separate forecasts. The allowed log rounding error is half a unit at eight decimals plus floating-point tolerance. Agreement is recorded in agreement.tsv. The group check also compares the hit counts, gains, losses and score differences, each leaf's net gain, and the equally weighted matched results.

The matched tables average each condition within each common context. Uniform weighting gives every context equal weight. The additional minimum and pooled checks weight both conditions by the smaller and combined counts respectively.

The supplemental contrast.tsv gives the difference between the whole and split groups in the change in first-choice accuracy, as a fraction. It uses all windows in each of these groups, before context matching. The central 95% resampling range uses the same leaves for both groups on each of 10,000 draws with replacement. Forecasts stay fixed. The last columns remove one leaf at a time. The 14 reserve leaves limit precision. Mask 0 retains all variants and mask 1 uses neutral flanks.

## Which side of the visible sign?

Run `python3 -B divide.py` and `python3 -B divide_leaves.py` in this directory. The division test applies the same site, row, band and gap rules to fully known windows, with G3 tip variants collapsed in both targets and contexts. There are 101,063 five-site windows and 66,842 eleven-site windows. The smoothed baseline uses each direction's eligible training target counts plus one and adds 56 to the total (56 observed keys in the complete set of five-site windows). Four prior observations at each depth preserve the previous distribution.

Each proposed cut is scored by the average surprise in bits for predicting across it from either direction. A positive difference in division.tsv.gz indicates more surprise at the left cut. Ties within 1e-10 bits receive half credit. The table contains every eleven-site window. A reference marked with an equals sign has both cuts or neither and contributes no score. The book and 15-pixel criteria each supply separate reference labels. The agree subset requires both references to select the same single cut. Selecting the larger gap must succeed by definition against the pixel threshold and on that agreement subset.

In division-leaves.tsv, win1 and win4 are the additional correct choices by each method over the other, allowing half credit for ties. Delta is one minus four. Leaves use the grouping in base.py. The experiment evaluates proposed cuts, with no independent photographic judgments used here.

Run `python3 -B divide_compare.py` for the one-to-one comparison against the separate division run. The two score differences in division.tsv.gz have twelve significant digits. The comparison allows 1e-10 bits for rounding. The reference checks compare the chosen side or exclusion, collapsing the reasons for exclusion. The regional breakdown in division-bands.tsv is descriptive. It groups leaves by their first scan in the existing bands without changing reserve membership. For example, four sites outperform one on 16 of 18 development leaves from scans 3–42, while one wins on both reserve leaves in that range.
