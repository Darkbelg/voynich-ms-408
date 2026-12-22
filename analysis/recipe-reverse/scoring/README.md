# How the five-way comparison was scored

The [protocol](../protocol.md) fixes the rules. The [description table](../predictions/descriptions.tsv) identifies each predicted combination by a single letter. The panel and drawing identifiers in the two [first](../reader-a/scores.tsv) and [second](../reader-b/scores.tsv) reader tables join to the [key](../panels/crosswalk.tsv). The [panel notes](../panels/README.md) link the photographs and describe ambiguous attachments. The scoring script uses the literal letter at the head of each score column, irrespective of its position.

[Ratings](ratings.tsv) count distinctive evidence (2), partial resemblance (1), insufficient evidence (?) and visible conflict (0) for each reader. The [joint counts](agreement.tsv) retain all 16 combinations. The [paired scores](pairs.tsv) record each of the 175 comparisons individually. A question mark cannot contribute a match, and remains distinguishable from a conflict.

The [summary](summary.tsv) evaluates every panel under both criteria. The code `2` accepts distinctive evidence alone and `12` includes partial resemblance. Reader `ab` requires both readers to accept the very same drawing for the same description. Each of the 120 possible orders of the five descriptions was tested once for that panel and criterion. No assignment reuses a description or a drawing. A complete order counts in `full_permutations` only if all five pairs are accepted. The counts measure flexibility within the drawings. They are neither probabilities nor numbers of independent experiments.

For an incomplete fit, retain only the accepted pairs from each order, deduplicate identical partial assignments and count the largest number of pairs reached. Every partial assignment can be extended to a permutation, so this covers every maximum. In the [list of tied solutions](assignments.tsv), read the letters from left to right in drawing order. A dash means no assignment to that drawing. When nothing qualifies the only result is the empty assignment. The summary distinguishes the total number of acceptable pairs from the number that can fit together. A missing description or drawing in the summary has no acceptable partner at all. Even when every description has a possible partner, several may require the same drawing.

Run `python3 score.py` here to check the pre-existing protocol and packet hashes and regenerate the tables and [input digests](inputs.sha256). Then run `python3 -B check.py` to validate all 42 answers independently by adding one slot at a time, keeping all partial possibilities at every step.

## Results

Neither reader assigned a 2 in 175 comparisons. Reader A found 59 partial resemblances and reader B found 60. They shared 48 of these. Both recorded 33 unknowns, with 24 on the same pair. They agreed on 71 visible conflicts. No panel supported the complete set jointly, even when partial resemblance counted.

| Canister | Folio | Reader A | Reader B | Shared | Tied shared solutions |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | f88r | 4 | 4 | 4 | 6 |
| 14 | f89v2 | 5 | 4 | 4 | 2 |
| 25 | f99v | 4 | 4 | 4 | 2 |
| 28 | f100r | 4 | 4 | 3 | 4 |
| 40 | f102r2 | 4 | 4 | 4 | 2 |
| 43 | f102v2 | 3 | 3 | 2 | 2 |
| 44 | f102v1 | 3 | 4 | 3 | 6 |

The table shows the largest number of drawings that can fit together when partial resemblance counts. Only reader A reached five, in two orders on [P514](../panels/blind/P514.png), a group whose membership the earlier study marked uncertain. In slot order these are `NLMKP` and `NMLKP`. The two middle candidates exchange places on drawings 51 and 52. Both readers saw the stripes bending across the fold at drawing 51 (D679, x1186–1871, y232–983 on [f89v2](../../../images/163_89v_part_1006234.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006234)). Reader A allowed L, M or N there. Reader B allowed only K and left the other four unknown. B also gave drawing 53 only K, so assigning both would require the same description twice. The shared solutions `N-LKP` and `N-MKP` leave drawing 51 without a match.

The result gives no reliable identification with which to read a label. A drawing that omits the diagnostic part could still depict the intended source. This test cannot exclude such a recipe or decide whether the page describes ingredients at all.
