# Can a detached label restore a missing group?

**Use a detached label to find a passage for comparison. Requiring a match makes restoration worse.** On the reused reserve the neighbours recovered 163 of 1,754 whole groups, compared with 99 by frequency alone. Restricting the answers to complete detached inscriptions recovered 110. Lists with the same lengths and frequencies predict 107.7. Only 283 answers even occurred in both training sets. This gives no new translation or secure restoration.

| Hidden contents | Cases | Frequency | Neighbours | Label and frequency | Label and neighbours | Matched lists and neighbours |
|---|---:|---:|---:|---:|---:|---:|
| Whole group, six bands pooled | 8,693 | 530 | 679 | 314 | 280 | 276.4 |
| Whole group, reserve | 1,754 | 99 | 163 | 94 | 110 | 107.7 |
| One site, six bands pooled | 41,567 | 20,666 | 19,776 | 3,574 | 3,528 | 3,443.6 |
| One site, reserve | 8,356 | 4,708 | 4,562 | 1,066 | 1,066 | 1,071.9 |

The table counts exact agreements with the book. An absent prediction counts as a miss. Even where both methods proposed **different** answers for one site on reserve, the label won 87 times and the unrestricted prediction 219 times in 425 trials. The other 119 missed both ways. Neighbours themselves hurt the single-site prediction relative to simple frequency. The masks on one group are dependent.

## Two rows that give opposite answers

On [f80r](../../../../images/145_80r_1006218.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006218)), the same pocket and ring flank four sites on consecutive rows. [Row 37](../../../../analysis/reading-book/index.html#145/145027011/0), 145027011–014 at x609–741 y2058–2116, matches the detached inscription on [f82r](../../../../images/149_82r_1006222.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006222)), 149103001–004 at x469–556 y2659–2738. [Row 38](../../../../analysis/reading-book/index.html#145/145028042/0), 145028042–045 at x1905–2093 y2074–2185, instead matches the unrestricted prediction, as do rows 12 and 18. The last site on row 38 contains three parts. The same number of ink locations need not mean the same number of signs. [Contrasts](../../../../analysis/reading-book/evidence/blindlabel/contrasts.tsv#L1950)

## Leads for inspection

Of [324 groups with one question mark](../../../../analysis/reading-book/evidence/blindlabel/open.tsv), 57 have a compatible label also found in straight training text. The predictions agree at 37. Eleven further cases fit a label only outside the training vocabulary. The table separately marks 11 tentative cases. [Another 38 groups](../../../../analysis/reading-book/evidence/blindlabel/multiple.tsv) have multiple uncertain sites. These are numerical leads from published assignments and boxes. No photograph was assessed for this test.

* The label prediction has the most support from exact matches with both neighbours and the remaining sites at [f80v](../../../../images/146_80v_1006219.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006219)), row 33 ink 146033012 at x1185–1213 y2468–2494. [Of 25 matches](../../../../analysis/reading-book/evidence/blindlabel/comparisons.tsv#L489), 14 end with G54, ten with G63 and one with G75. Compare the final site of [f75v](../../../../images/136_75v_1006209.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006209)), 136030001–005. A clear distinction between the competing endings in the ink would matter more than the small majority.
* Strongest disagreement by the number of exact matches for the label occurs at [f21r](../../../../images/041_21r_1006114.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006114)), row 8 ink 41008011 at x826–888 y1304–1363. [Three matches each](../../../../analysis/reading-book/evidence/blindlabel/comparisons.tsv#L80) support G2 and G5. The unrestricted score favours G2 after smoothing. The label on [f89v](../../../../images/163_89v_part_1006234.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006234)), 163105001–004, suggests G5. Check the raised mark independently. Leave both sites open.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/blindlabel/test.py` from the repository root. [Plan](../../../../analysis/reading-book/evidence/blindlabel/plan.md) · [Code](../../../../analysis/reading-book/evidence/blindlabel/test.py) · [Scores](../../../../analysis/reading-book/evidence/blindlabel/scores.tsv) · [Book](../../../../analysis/reading-book/readings.js), SHA-256 `441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4`. References in the tables use scan/row/first ink/last ink. Numeric arrays are group IDs within a single physical site. G13 stays expanded, variants pooled and joined locations counted once.

Use groups of three to eight sites in one straight segment between two gaps of 20–150 px, with −25 to 19 px internally. Hold out the [test band and reserve](../../../../analysis/reading-book/evidence/design.md) from both training sets. Count training examples between the two neighbours. Add five times the mean of the left and right conditional frequencies, each smoothed with five examples drawn from the overall frequency for that length. Break ties by frequency then numeric order. Restrict to answers compatible with any surviving sites.

The matched score sums the exact probability that the true answer is the first ranked string selected when assigning label membership without replacement within each length and exact frequency. Only 457 of 1,754 whole-group predictions could change in this control. As a follow-up, [2,000 reserve shuffles](../../../../analysis/reading-book/evidence/blindlabel/shuffles.tsv) reused each list across all targets. The middle 95% gave 104–111 whole-group hits and 1,017–1,136 single-site hits. This narrow comparison leaves open whether particular kinds of detached inscriptions identify specific things.
