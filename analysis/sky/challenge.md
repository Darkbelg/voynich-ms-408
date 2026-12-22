# What survives a recount of f68r?

I was given the proposed counts before looking. This checks how to reproduce or break them. It is not a blind replication. I used only [Yale 123, f68r](../../images/123_68r_1006196.tif) ([Yale University Library original](https://collections.library.yale.edu/download/tiff/1006196), [index entry](../../index.csv#L124)) for the ink, plus the two protocols below. Inspection on 17 December 2026.

**The counts survive.** A pattern of deliberately ordered groups seems plausible. I cannot identify a named object, read a numeral, or infer what the author was counting from this sheet.

## What I counted

See the [whole sheet](challenge/sheet.jpg) and [list of approximate centres](challenge/centres.csv) in original pixels, origin upper left, x right and y down. I counted a radiating figure once whether its centre is filled, open, dark or pale. I excluded the faces and their rim decorations, detached dots without rays and rays of other figures. Directions below refer only to the page. I followed bands of writing and the spaces between arrays around the [central face](challenge/hub.jpg), without assuming equal angles or continuous ruled spokes.

- [Left](challenge/left.jpg) has 29. [Middle](challenge/middle.jpg) has 59. Using horizontal bands split at original y = 1000, 1300, 1625, 1960 and 2300 gives 2, 5, 7, 7, 5, 3 on the left and 3, 10, 11, 15, 12, 8 in the middle.
- [Right](challenge/right.jpg) has the following groups clockwise. The top and bottom dense groups lie largely to one side of the vertical through the face, so I name them by position in the sequence. The gap between 4 and 11 figures is large. There is also a visible difference in how the writing is placed.

| Group | Large figures | Check |
| --- | ---: | --- |
| Upper left (NW) | 1 | Also a separate compact group |
| Top (N) | 16 | Four along outer arc, one nearest face |
| Upper right (NE) | 2 | One closer to face |
| Right (E) | 18 | Rough rows of 2, 4, 6, 6 |
| Lower right (SE) | 3 | Triangle |
| Bottom (S) | 14 | From face out, 1, 2, 3, 4, 4 |
| Lower left (SW) | 4 | Four distinct short runs beside figures |
| Left (W) | 11 | Rough rows of 5, 4, 2 |

The [fold](challenge/fold.jpg) weakens two of the 18 near (6473,1595) and (6482,1743). Both retain multiple rays about their own centres. The lower is very close to a separate figure at (6407,1780). I would reject merging these. An isolated dot like that at (3653,1152) in the [middle](challenge/middle-detail.jpg) lacks such rays.

At [upper left](challenge/cluster.jpg) I see seven small radiating centres in x = 5212–5316, y = 1285–1388, arranged approximately 1 above 3 above 3. The lower middle one is particularly faint. A curved stroke runs between this group and the central ring. Writing sits beside the large figure, to the right of the small group, and under the curve. This supplies a visual reason to separate the small figures, but counting objects associated with text could instead add one group. Thus large figures alone give 69, treating the group as one gives 70, and including each miniature gives 76. Only the first gives the sparse sequence 1, 2, 3, 4. **All three give the same dense total.**

## How easy is it to match?

The four dense groups total 59. The opposite pairs give **18 + 11 = 29** and **16 + 14 = 30**. The second sum follows from the first and the total. Given these four sizes, only one of the three possible pairings gives this split. Given four distinct sparse counts 1 to 4, two of six orders around a circle put them in sequence if either direction is allowed. These statements condition on the sizes already seen. They do not measure the probability of those sizes or of deliberate construction. Space available for drawing and writing could also influence the sizes.

To see the cost of allowing arbitrary group selection, I enumerated all 255 nonempty subsets of the eight groups, each group used at most once.

| NW counted as | Ways to get 29 | Ways to get 30 | Ways to get 59 |
| --- | ---: | ---: | ---: |
| 1 | 4 | 6 | 1 |
| 2 | 6 | 4 | 2 |
| 8 | 6 | 4 | 3 |

With NW = 1, every total from 1 to 69 is possible. In ascending order, each size 1, 2, 3, 4, 11, 14, 16, 18 is at most one more than the sum already available. Only the four dense groups make 59 because all the sparse groups together fall short of even the smallest dense one. The alternating arrangement and different writing placements make this choice much more defensible than a search through arbitrary sums. A numerical chance estimate would require an independently justified model of how the page could have been filled and which totals were sought.

## What the writing can test

I find short adjacent runs at all 29 left figures and 24 middle ones. I recorded side in the CSV, treating the run ending against the left of M20 (3602,1467) separately from the shorter one to the right of M19 (3092,1547). See [both](challenge/middle-detail.jpg). The space between the two runs could also divide parts of one longer inscription. Positions supply candidate associations. A one-to-one claim that all 29 left figures remain individually inscribed in the middle fails on this grouping. The weaker claim that 24 are shared remains testable.

A numeral reading has an immediate obstacle. In [SW](challenge/sparse.jpg), four runs approach four separate figures from different sides, while several runs extend along the edges of the adjacent array. Which run would uniquely mean “four”? A serious test would specify in advance where the count is written, which marks express it, and how to distinguish a count from an object's own label. Then have a reader with the drawings masked recover counts at fresh locations with fixed rules. A consistent miss or equal success with shuffled group assignments would defeat the proposed rule. The current arithmetic alone gives no such rule.

## Protocol review

[Design](design.md) correctly separates picture identification from reading unfamiliar writing. [Lock](lock.md) explicitly discloses prior knowledge. Its later-page checks can assess consistency of the picture sequence and the dark hand. Prior exposure prevents treating a matching month as a fresh decipherment. I did not inspect those pages.

For f68r, the lock's two-face alignment tests a specific common layout. It cannot exclude a shared list in different arrangements. With the best of both face orderings and both reflections retained, rotations separated by 180 degrees supply the same set of maps. The 10-degree grid therefore yields 17 distinct nonzero offsets modulo 180 degrees. Nearby rotations are also correlated. Use the ranks descriptively. A high score should still have compatible inscriptions in the same fixed alignment, exceeding wrong pairings. Looking only at the closest attractive example would leave the strongest alternative open, namely incidental neighbours in two crowded circular fields.
