# What follows the double loop between two wide gaps?

Try the arch with two free slants and bowl first when a close pair begins with the double loop and has a wide space on each side. If the preceding site sits close and the following space stays wide, try the descending pocket first. **The same outside neighbours can support either completion.** The surrounding forms together gave no dependable improvement over two local triples between wide gaps. We have a way to rank comparisons, with no translation or proof that the pair is a word.

These are predictions of the [tenth reading book](../../../../analysis/reading-book/readings.js). All gaps below are horizontal distances between location boxes in pixels. Negative values mean the boxes overlap horizontally. No new photographic judgments were made. In particular a pair can look close by this measure because a stroke extends below a neighbour.

## Three rows on f19r

On [scan 37](../../../../images/037_19r_1006110.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006110), G63 precedes the double loop G64 and a further G64 follows the hidden site. All three rows agree even on the recorded variants of these neighbours. This was the only reserve scan with the same outside forms and G64 in both positions below.

| Row and four ink numbers | Gaps | Hidden box x and y | Book reading | First choice of all three models |
|---|---|---|---|---|
| [2, 37002021–024](../../../../analysis/reading-book/index.html#37/37002023/0) | 0, −16, 35 | 1385–1424, 576–641 | pocket G75 | pocket |
| [9, 37009006–009](../../../../analysis/reading-book/index.html#37/37009008/0) | 26, −8, 44 | 663–703, 1086–1142 | pocket G75 | arch, two free slants and bowl |
| [12, 37012008–011](../../../../analysis/reading-book/index.html#37/37012010/0) | 31, 1, 27 | 820–929, 1289–1329 | arch, two free slants and bowl | arch, two free slants and bowl |

Rows 9 and 12 defeat a deterministic reading from these three visible sites and broad gap classes. [All matches](../../../../analysis/reading-book/evidence/outward/matched.tsv) were sought after scoring. Another example on [f81v, scan 148](../../../../images/148_81v_1006221.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006221) has G75 on the left and G87 on the right. Row 4, 148004012–015, gaps 36, 1, 22, gives the pocket at 148004014 (x1615–1648 y602–652). Row 14, 148014016–019, gaps 46, −2, 37, gives the arch with two free slants and bowl at 148014018 (x1581–1681 y1265–1309). Of 27 training examples with those visible sites and spacing classes, 24 had the latter completion and only one had the pocket.

## What the spacing predicts

[Counts by first and second site](../../../../analysis/reading-book/evidence/outward/counts.tsv) keep the four parts G57, two G8 and G9 together as one location. The book has other slant counts too.

| G64 followed closely by a hidden site, then a wide gap | Development | Reserve |
|---|---|---|
| Wide before G64 | 211 arch with two slants and bowl, 17 pocket in 271 | 37 arch with two slants and bowl, 6 pocket in 50 |
| Close before G64 | 186 arch with two slants and bowl, 2,888 pocket in 3,169 | 43 arch with two slants and bowl, 454 pocket in 507 |

Other starts differ. Between wide spaces, 35 of 39 reserved G87 starts end with G54, compared with 93 of 152 in development. On [f80v, scan 146](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) G63 precedes G87 and G2 follows the hidden site. Row 20 at 146020010–013 gives G54 at 146020012 (x1328–1362 y1612–1648). Row 40 at 146040023–026 gives G799 at 146040025 (x1867–1900 y2878–2929). The intervals are 38, −2, 20 and 35, −2, 22. Similar distances do not resolve this difference.

## Can both outside sites together restore the hidden site?

Each model knows the first site and the three gap classes. The triples model adds the two outside neighbours, treating them as independent once the pair and gap classes are given. The full model also learns which combinations of neighbours go together. Results below give the percentage of first choices matching the book, then the gain in log probability of the actual reading. Positive bits favour the full model over triples.

| Sample | Pairs | First site | Triples | Full | Bits | 95% scan bootstrap |
|---|---:|---:|---:|---:|---:|---:|
| Development, both wide | 831 | 62.9% | 60.0% | 60.0% | −0.032 | −0.050 to −0.015 |
| Reused reserve, both wide | 156 | 67.3% | 66.7% | 66.0% | −0.017 | −0.077 to +0.039 |
| Reserve, both wide, G64 | 50 | 74.0% | 76.0% | 76.0% | +0.041 | −0.118 to +0.195 |
| Reserve, close only on left flank | 2,202 | 67.3% | 71.9% | 72.5% | −0.042 | −0.062 to −0.022 |
| Reserve, close only on right flank | 2,061 | 69.9% | 80.3% | 79.5% | −0.023 | −0.036 to −0.009 |
| Reserve, close on both flanks | 4,904 | 45.3% | 68.8% | 69.0% | −0.040 | −0.057 to −0.026 |

The only full-model change in first choice among the 156 between wide gaps was a mistake. On [f113v, scan 200](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271), row 21 at 200021027–030, the full model dropped one of the two free slants at 200021029 (x1573–1665 y1382–1424). Only three training cases matched the visible sites and gap pattern. Sparse counts can make a model worse even if a longer pattern exists.

**Preserving both triples.** Exchange the right neighbour only among test windows with the same true pair, spacing pattern and scan. This preserves both triples at their respective positions. Average over all partners including self. Only 77 of 156 windows between wide gaps belonged to sets with variation on both sides. The observed full-model gain exceeded the exchange expectation by 0.008 bits (95% scan bootstrap −0.005 to +0.023). In development it fell short by 0.003. Exchanges within larger scan bands gave excesses of +0.019 and −0.002 respectively.

Among the 9,167 attached reserve windows the excess over within-scan exchange was +0.009 bits (+0.005 to +0.013), with the clearest consistency across samples when all three gaps were close. There the excess was +0.012 bits in development and +0.014 in reserve. Thus some longer associations may survive inside close runs even though the full model predicts less accurately in bits than the triples model. This control preserves triples in the sampled windows only. Windows can overlap.

**Same pairs.** Restricting to pairs seen both attached and isolated in training left 151 isolated reserve cases with −0.010 bits gain. A [further comparison after scoring](../../../../analysis/reading-book/evidence/outward/balance.tsv) matched the true pair within each test scan and gave each matching set equal weight. The 59 reserve sets on 19 scans averaged −0.077 bits isolated and −0.042 attached. The order reversed over 356 development sets (−0.032 and −0.092). Widening the close limit from 6 to 12 pixels gave −0.021 bits for all 164 isolated reserve cases. Stronger evidence would require repeated improvement over triples specifically between independently confirmed spaces, replicated on other pages.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/outward/test.py` from the repository root with the [planned](../../../../analysis/reading-book/evidence/outward/plan.md) tenth edition checksum. [Script](../../../../analysis/reading-book/evidence/outward/test.py) · [All results](../../../../analysis/reading-book/evidence/outward/results.tsv) · [Every isolated case](../../../../analysis/reading-book/evidence/outward/sites.tsv) · [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv).

Follow the [common scan split](../../../../analysis/reading-book/evidence/design.md). Exclude reserve scans from training throughout. Omit a further full band for each development fold. Use firm windows in straight fragments with one extra site on each side. Exclude row one, detached rows, internal breaks and possible overlaps including 129–130. G13 stays expanded with all parts kept at one location. Count joined locations once. Pool variants for prediction. Save variant tags and boxes for inspection. W denotes 20–150 px and C denotes −25 to 6 px in reading order. Shared means that the true pair occurs in both positions in training.

Smooth the first-site distribution with five observations from overall training frequencies with one added per outcome, including a catch-all for unseen outcomes. Multiply by left and right conditional frequencies each smoothed with five observations from that side given the first site and gap pattern, then normalize. Smooth the full four-site counts with ten observations from this triple prediction. Each test window has equal weight unless indicated. Intervals use 2,000 resamples of whole scans with the fitted models held fixed. These scans have been studied before.
