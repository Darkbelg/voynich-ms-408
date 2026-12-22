# Can the triangle be removed without the ring?

**Photographic review.** At 119011028 both readers see a fine link from the triangle to the ring. [Decision and photographs](../../../../analysis/reading-book/evidence/carry17/README.md)

**Try the space before the triangle. For a second search remove just the triangle and retain the ring.** The ring alone supplies roughly as many exact continuations as the two together. Omitting both costs more. A close spelling convention or a short particle written against its neighbour could give the same result. This helps locate parallels in familiar material. It has not recovered an unknown word or established a productive prefix.

These are [edition 16 assignments](../../../../analysis/reading-book/readings.js). I made no new visual identifications. The [plan](../../../../analysis/reading-book/evidence/prefix17/plan.md) builds on the [earlier left context test](../../../../analysis/reading-book/evidence/morph/README.md) and [full group comparison](../../../../analysis/reading-book/evidence/attachment/README.md). The latter already showed that the same neighbours can occur with or without the triangle.

## Two parallel sets on one page

On [f78v](../../../../analysis/reading-book/index.html?divisions#142/142002027/0) look for the four places assigned paired shafts, free cup, double loop and pocket. All six copies follow a pocket. The left tips have no variant tag in these readings. The head of the group varies in the same three ways before **two different following forms**.

| Next after group | No head | Ring alone | Triangle and ring |
|---|---|---|---|
| Double loop | 142002027–030 | 142003018–022 | 142018008–013 |
| Triangle | 142015027–030 | 142008007–011 | 142013011–016 |

All twelve outer box intervals reach 21 px. [Rows and exact rectangles including adjacent forms](../../../../analysis/reading-book/evidence/prefix17/frames.tsv) · [Local f78v](../../../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215). A different shaft tip could undo the match. The six come from one frequent remainder on one face. They were found by searching for this very recurrence.

At 15 px, require all three openings before the same remainder, with identical outside neighbours, on different rows of one scan. Only one more set qualifies, on [f111v](../../../../images/196_111v_1006267.tif) at 196023033–036, 196043028–030 or 196050006–008 and 196048021–022. [Yale](https://collections.library.yale.edu/download/tiff/1006267). It disappears at 20 px. At 10 px there are 12 sets and with trial dots 22. None of the three at 15 px also matches line third. Compare only triangle plus ring against ring. We find 151 sets across 52 scans, or 71 across 35 with line third fixed. The latter involve just 20 different remainders. These are counts of opportunities for comparison. Unequal frequencies alone could change these counts. [Matched sets by rule](../../../../analysis/reading-book/evidence/prefix17/matches.tsv)

## The strongest spacing challenge

Without first cutting at gaps, there are 4,315 internal triangle–ring pairs with both outer neighbours assigned. At 15 px, 3,773 have a wide gap only before the triangle, 511 have none of the three gaps wide and 26 have wide gaps before and after the pair. Four have a wide gap only after the pair. **Just one has a wide gap inside.** On [f66r](../../../../analysis/reading-book/index.html?divisions#119/119011028/0) at 119011028 compare 53 px before the triangle, 18 after it and 12 px of overlap after the ring. On the same row 119011023 gives 29, 10 and 29 px overlap respectively. Neither has a trial space inside. At a 10 px threshold 11 pairs have a wide gap inside. At 20 none do. The boxes can include high returns and conceal low intervals. Repeated examples with independently verified room on both sides of the triangle would weaken my reading. [Sites and pixel rectangles](../../../../analysis/reading-book/evidence/prefix17/triples.tsv) · [Local f66r](../../../../images/119_66r_1006192.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006192)

## Which comparisons recover hidden signs?

Hide the remainder after a triangle and ring. Supply its length in physical sites, width and the first site. Count exact restorations, sharing credit across ties and scoring unavailable answers zero. Keep the candidate list fixed across the columns, changing which openings supply the training counts. Match both outer neighbours, adding five observations distributed like each source opening across the candidates without flank restrictions.

| [Training and test cut](../../../../analysis/reading-book/evidence/prefix17/scores.tsv) | Reused reserve | Bare | Ring | Triangle and ring | Pool both ring forms |
|---|---:|---:|---:|---:|---:|
| 15 px | 483 | 158.50 | 206.92 | 211.40 | 211.25 |
| 10 px | 500 | 158.00 | 209.33 | 220.75 | 217.00 |
| 20 px | 416 | 126.00 | 163.03 | 173.50 | 174.20 |
| Trial dots | 536 | 196.17 | 238.50 | 246.50 | 243.83 |

The critical limit is novelty. At 15 px 76 test combinations have no example with that head in training. Only 17 answers even occur among the candidates. Bare counts score 2, ring counts 1.25. For the reverse prediction on 582 groups headed by a ring, bare scores 157.67, ring 202.33 and triangle plus ring 197.88. Hiding the first site too on the 483 reduces the three scores to 4, 124 and 140. This larger difference could reflect just which site typically follows a ring.

Most of the gain comes from remainders beginning with untagged G3. Among 366 such queries the two ring forms tie at 133 against 85.5 bare. A follow-up checks contested pools with at least two candidates, each seen with all three openings. The ring still beats bare 182.67 to 162.5 in 413 trials. On the 79 cases from scans through 120 the scores are 21.5 and 21. Pooling variant tips changes which ring opening wins, so I would keep both available. [Follow-up controls](../../../../analysis/reading-book/evidence/prefix17/controls.tsv)

## Method and files

Use straight segments only, excluding uncertain rows, detached groups, partial duplicate views and scans 129–130. Development fits omit the test band, reserve and related views. Reserve predictions use development only. Each [group](../../../../analysis/reading-book/evidence/prefix17/groups.tsv) and both flanks need assigned sites, with gaps from −25 through 150 px including the two external intervals. G13 expands inside one physical site. Exact comparisons retain tags. Head codes 0, 1, 2 stand for bare, ring and triangle plus ring. Require two or more sites remaining, starting with neither triangle nor ring. Line thirds use the midpoint in site order. A candidate needs at least one training occurrence of the remainder within 15 px of the test width under any head. Rank by full training frequencies across widths. The task supplies more information than a reader normally has. The follow-up pooled controls discard tip tags from the retained groups and flanks.

Run the following scripts from the reading book directory. [Inputs and checksums](../../../../analysis/reading-book/evidence/prefix17/sources.tsv) · [Every prediction](../../../../analysis/reading-book/evidence/prefix17/trials.tsv)

```sh
cd ./analysis/reading-book
python3 -B -m evidence.prefix17.find
python3 -B -m evidence.prefix17.test
python3 -B -m evidence.prefix17.check
```
