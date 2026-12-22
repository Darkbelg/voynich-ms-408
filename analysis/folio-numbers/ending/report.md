# Does the 9-like curl mark an ending?

19 December 2026 · [Four examples in context](../index.html#ending) · [Test design](test.md) · [Measurements](matched.csv) · [Counts](counts.csv)

**I would use the curl as a clue to a break in the writing. I would leave its sound open.** Both readers saw a substantially wider opening on the right at the same 34 of 36 places. An ordinary final letter, an abbreviation and a flourish that closes a group all remain possible. A break need not delimit a spoken word.

## What we measured

Two readers separately located the small left curl with a right stroke falling below the line. They saw neither a proposed function nor a transcription. They estimated horizontal clearances at the height of the low writing, ignoring overhanging high strokes and tails. A value of zero means apparent contact. Measurements can differ by several pixels, especially on faint ground. The three consecutive rows on each leaf were chosen before examining the curls. On 77r these are the first three rows of the sloping block below the openings, skipping the isolated labels.

I matched head centres within eight original pixels on both axes in the same row. The [first reader](reader-a.tsv) retained 41 clear examples. The [second](reader-b.tsv) retained 35 clear and eight likely. They shared 41 locations. Five meet a picture or row end, so 36 have writing on both sides. The readers examined the same ink. Their counts cannot be added as independent instances.

| First three main rows | Shared | With neighbours on both sides | Both saw ≥10 px more space on the right |
|---|---:|---:|---:|
| [35r](../../../images/069_35r_1006142.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006142) | 7 | 5 | 5 |
| [77r](../../../images/139_77r_1006212.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006212) | 14 | 13 | 13 |
| [108r](../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) | 20 | 18 | 16 |

At 77r (1343,608) one reader estimated 5 px left and 41 right, the other 5 and 40. Across the 36 locations the median left and right gaps were 6 and 35 for A, 5 and 34 for B. At a 5 px difference both counted 34, at 15 both counted 29. Requiring at most 5 on the left and at least 15 on the right gave 17 for A and 19 for B. Neither found the reverse at that stricter cutoff.

The readers differed on the split heads at 77r (1080,589) and (1767,756). A doubted them and B considered them likely. Including all doubtful forms raises the flanked totals to 39 and 41. The count with at least 10 more pixels on the right becomes 36 and 37. The count with that much more on the left becomes one and two. A possible line from an illustration near (999,590) accounts for one of B’s reversals.

## A comparison and two exceptions

After seeing the pattern, I asked another reader to take the first three clear low single rings with no falling tail in each of the same rows, allowing contact. One row yielded two. Only **5 of 26** [rings](rings.tsv) met the 10 px rightward test. Four met the reverse test. Limiting the curls to the first three shared examples per row left 23 flanked examples, all 23 meeting the rightward test. That restriction drops both exceptions. The full set is more informative. This comparison checks whether plain rings show the same tendency. The samples differ in location, shape and reader. In particular a tail may be easier to see beside a gap.

The two exceptions are on [108r](../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264), first row. Near (1650,256) a small oval sits immediately to the right. A saw 18 px left and 8 right, B saw 13 and 8. Near (2170,253) the curl sits between two double loops with about 9 px on either side. Just outside the sample, at (401,410), a similar curl opens row four. Its return is shorter and heavier and approaches the tall form below. It may be a different form. Even if it is the same, a line break could fall within a word.

## Implication for reading

The 9-shaped ending in Latin gathering marks has independent support from their ordinal sequence. See [Zandbergen on gatherings](https://www.voynich.nu/descr.html#sign) · [offline](../originals/descr.html#sign), and [other possible uses](https://www.voynich.nu/writing.html#abbr) · [offline](../originals/writing.html#abbr). Transferring that reading to the body text requires a second piece of evidence. A repeated passage with the curl in one copy and an independently readable expanded ending in another would be persuasive. The spacing alone recovers no pronunciation or translation. It gives a place to check proposed divisions when comparing recurrent groups.

Run `python3 compare.py` in this directory to reproduce the two CSV tables. The [scan records](sources.csv) give the coordinates of the surrounding views as left, top, right, bottom. The [historical source records](../sources.csv) include the saved pages and figures. The visual readers used ordinary Yale TIFFs throughout.
