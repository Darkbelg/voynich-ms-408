# How often does a passage like this recur?

**Yes, about a hundred by one natural definition.** I put too much weight on the [f88v and f113r comparison](../passage.md) before counting other examples of the same kind. The particular twelve shapes occur twice. The pattern of two matching stretches with a conspicuous break after five is common enough to study as a class.

[Browse all 95 comparisons beside the ink](examples.md) · [Counts](summary.tsv) · [Locations](five-seven.tsv) · [Yale photographs, offline files and checksums](../../grounding/sources.tsv) · [Original catalogue](https://collections.library.yale.edu/catalog/2002046)

## How the definition changes the answer

Each number counts **different twelve-shape sequences**. At least one pair of occurrences must qualify on two [separate leaf groups](../../cup-audit/design/folds.tsv). The right column additionally excludes disputed cups using the [previous audit](../../cup-audit/README.md). These are counts of the guide shapes in the visual book. We have not individually confirmed all these readings against the photographs.

| Required at both occurrences | Current index | Excluding disputed cups |
|---|---:|---:|
| Same twelve consecutive shapes in a mapped row, ignoring spaces | 2,948 | 2,651 |
| Also the uniquely widest internal gap after shape five | 281 | 253 |
| Also the only internal division made by the editors after five | **95** | **85** |
| Also a recorded division or row end just after the twelve | 86 | 77 |
| Also a division or row start immediately before them | 37 | 33 |

The original example drops out in the last row. On f113r it begins one shape inside a longer group. The two counts of 95 and 85 each include it. If the gaps must also be at least 24 pixels in the two copies, as in the original comparison, 58 of the 95 qualify. Pixels here measure space between the recorded boxes. These comparisons do not establish word boundaries.

The 95 sequences use **44 different beginnings and 28 different endings**. Just two endings account for 44 of the 95. In the 413 locations that qualify for these 95 patterns there is a great deal of reuse. It would be misleading to count every possible pairing as an independent example.

I also checked whether overlap by itself could explain the larger number of 281. Dropping the requirement about editorial divisions, I found [154 pairs](disjoint.tsv) with no shared ink numbers across any of the 308 sites. This selection excludes the two original leaf groups and disputed cups, requires gaps of at least 24 pixels after five and avoids cutting through multi-part ink numbers at either end. Of those pairs, 151 also stay in a single indexed segment at both sites. The selection uses just 36 different beginnings. It gives a lower bound under the spacing rule, without claiming that the 154 passages have independent meanings.

## How many share the illustrated setting?

Among the 95, just **four** connect a [panel containing vessels](../../vessel-comparison/canisters.tsv) to the late writing on f103r–116r. Three use the same seven-shape ending. The first four rows of the [list](examples.md) link to them. The third is the original example. The fourth includes the [short foot already questioned on f88v line 8](../passage.md) and fails the stricter check.

On f88v row 8 the index gives a different beginning before the very same seven, ink 162008002–013. The same twelve as that second example also occur on f100r row 3, 177003010–021, on f96r row 2, 173002015–026, and on f111r row 27, 195027009–020. That is a useful reason to compare the continuations separately. Neither a plant name nor an instruction has been established.

Only the original of the four also begins with one of the [previously selected isolated inscriptions near roots or vessels](../../readings-g7/results/inscriptions.tsv). The selection was how the original was discovered. Counting this property afterwards cannot validate the interpretation. The inscription is on f89r2, a different leaf from f88v.

## How many copies of these particular shapes?

The [segment search](parts.tsv) includes detached labels. It finds **129** occurrences of ◆●▲★✚, of which 79 occupy an entire indexed group, **45** occurrences of ◇▲■●▲★✚, all occupying entire groups, and **two** occurrences of the continuous twelve. The earlier [five-shape search](../../readings-g7/results/label-repeats.tsv) found 130 including 80 whole groups. After revisions to the display three earlier locations drop out and two enter. The [earlier account of 79](../runs.tsv) counted only whole groups. The two searches answer different questions.

## If we are comparing the plants instead

There are also [97 candidate pairs](plants.tsv) across different vessels. For 223 drawings in 40 provisional groups of at least two, I paired small drawings that had each been rated at least a partial match to the same part of the same large drawing. This joins the [visual comparisons](../../plant-label-index/index.csv) and [proposed placements](../../recipe-parallels/formulas/slots.tsv) without using species guesses or text readings. Filter the table to `at_least_partial=1`. Accepting weak resemblances too raises the count to 148.

The 97 reuse 118 drawings and 47 reference parts. All differ in at least one of the other assigned parts. Both captions have clear placements in 22 pairs. Only five pairs have two strong resemblances. Two achieve both conditions, #29 and #173 compared to the root on f14r, and #49 and #174 compared to the foliage on f37v. The shared comparator rule misses [#83 and #90](../../vessel-comparison/identification/README.md), a direct resemblance on f99r noticed by two readers. The 97 are leads, with no assurance of the same ingredient.

Seven pairs combine two clear caption placements and two internally inscribed vessels. In the [exterior register](../../vessel-comparison/identification/exterior.tsv) refreshed against the current visual book, five have different classified captions and two contain unresolved shapes. A difference in caption could reflect different plants, different roles or mistaken attachment.

## Reproduction

21 December 2026. Run `python3 analysis/session-review/repeats/count.py` and then `python3 analysis/session-review/repeats/list.py` with Node available. The [count](count.py) uses the [current display](../../grounding/display.cjs), separate short slants, shared G9 tip variants and the [physical row map](../../parallel/lines/README.md). Display SHA-256 was `1b2bff44dd6e4af038adfd86e751a292b54b226ac73b62fe6c171dc6d2e16522`. A separate count by an independent agent reproduced 2,948, 281, 95 and the corresponding stricter counts. Both used the same index.

The main search moves one guide at a time across 4,165 mapped rows on 194 scans. Unknowns, tentative readings, features and row ends interrupt a match. There are 102,194 eligible stretches, 95,359 distinct. This is a survey of mapped writing. Rotated rings and isolated captions generally lack a mapped row. The [full list of repeated locations](locations.tsv) retains within-leaf occurrences too. The separate search for the specific five, seven and twelve uses consecutive runs within the same segment across the book, omitting spans, features, segments numbered 900 and above and the known duplicate at scan 130 segment 79. Neither search wraps through a line break. Like the earlier study, the stricter count uses the [cup exclusions](../../cup-audit/corpus.py). Panel names use the largest overlap with [panel rectangles](../../../inventory/panels.csv). No transcription was changed.
