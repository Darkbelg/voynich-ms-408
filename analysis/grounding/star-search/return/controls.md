# How surprising is the V40 pair?

**The order is worth checking, but one hit offers little evidence for a fixed expression.** The [concordance](../index.html#V40/12800603) gives A = ▲■●●★✚ and B = ◆●■✦□ at separate positions flanking the star on f68v2. At f70v1 A immediately precedes B in one indexed segment. The boundary after B is doubtful. Requiring a clear right boundary removes the only hit.

* f68v2, runs 12404001 and 12404101, ink 124040001–006 and 124041001–005. [Local scan](../../../../images/124_68v_1006197.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006197)
* f70v1, runs 12800603–04, ink 128006006–016. [Local scan](../../../../images/128_70v_part_1006201.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006201)

## What could have matched?

Excluding scan 124 leaves 29,842 consecutive pairs of usable groups within the same panel and segment. Of the [32 ordered searches](../pairs.tsv), only **four** have both parts attested. Only A of the four inner forms recurs (214 times). Of the outer forms only B and V32’s ◈✦◈✚ recur (11 times each). In a separate check, keeping the text fixed and assigning the four outer forms one-to-one to the four inner forms, 6 of 24 assignments retain the sole hit in either order. All six put B back beside A. This measures the limited discrimination of the source pairing alone.

## Local comparison

Keep A fixed. Randomly rearrange whole groups of equal displayed length within the indicated pools. Match each position on whether it has a usable predecessor and whether it has a usable successor, except in the last row. This preserves the opportunity to participate in either order. B and the other recurring outer form have lengths five and four, so neither competes with the other or moves A. For each pool of *n* positions with *m* copies of an outer form and *h* positions that give a hit, the fraction missing every hit is C(n−h,m)/C(n,m). Multiply across pools and subtract from one. The last column includes either order and either recurring outer form.

| Pool for exchanges | At least one A then B | At least one of the four orders |
|---|---:|---:|
| All other scans together | 8.49% | 20.20% |
| Same panel | 20.98% | 35.56% |
| Same panel and indexed site category, separating zodiac bands from each other and figures | 32.27% | 57.04% |
| Same panel and category, ignoring neighbour availability | 16.77% | 30.07% |

The local comparison conditions on B already occurring in the Aries outer band. There, just four five-component groups have two usable neighbours (12800502, 12800602, 12800604, 12800704). The middle two flank A. This alone gives one favourable position in four for the observed order and two in four for either order. The tighter match tests adjacency **given** the shared ring. It cannot assess how surprising that shared ring is. Actual writing may constrain neighbouring forms beyond these controls.

Omitting all of scan 128 as well leaves 213 A and 10 B, with **no** match in 29,785 pairs. The local comparison with neighbour matching then gives 9.69% for A then B and 14.08% for any of the four orders. A second hit is absent but was far from guaranteed. All scans already entered the discovery search. These are conditional comparisons after selection, without an independent test or adjustment for other inscriptions searched. They establish no reading.

Run [controls.py](controls.py) with `python3 -B controls.py` here. It uses [corpus.py](../corpus.py), the first [export digest](../projection.sha256), [site categories](../../lunar-actions/label_test.tsv) and the existing [group boundaries](../places.tsv). The comparison uses the visual book as indexed, without new readings of the ink. [Photograph provenance](../../sources.tsv)
