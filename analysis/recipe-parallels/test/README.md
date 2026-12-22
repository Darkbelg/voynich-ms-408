# Does an entire list fit one canister?

**No list with two or more botanical ingredients matches an entire group of drawings.** The main limitation is that the [historical atlas](../../../Historical%20plant%20matches.csv) offers very few of the plants needed. We can test proposed identifications this way. We cannot exclude a book of recipes.

There are 392 [list records](lists.tsv). Five have open or uncertain boundaries (trotula-01, 02, 09 and eastern-56, 58). Of the other 387, 287 name two or more botanical ingredients, 74 name one and 26 name none. These are comparison records. Several preserve alternatives or successive phases from the same source. The [older eleven lists](../audit/README.md) overlap them. No claim of independent sampling follows.

## What was possible?

[All counts](summary.tsv) · [All comparisons](comparisons.tsv) · [Every candidate for the fully covered combinations](opportunities.tsv)

| Reading of the atlas | Plant entries with any candidate among all 238 drawings | Lists with enough distinct drawings anywhere | Complete sets at one canister |
|---|---:|---:|---:|
| First choice | 181 of 2,109 | 0 of 287 | 0 |
| Either choice | 283 of 2,109 | 2 of 287 | 0 |
| Either choice and broader or doubtful names | 481 of 2,109 | 4 of 287 | 0 |

All 45 positions are retained. The [working layout](../formulas/slots.tsv) assigns drawings to 44. No. 31 has no secure set. Among 12,628 comparisons with those 44, the plant counts agree 1,188 times and total ingredient counts agree 889 times. These counts can overlap. The [14 alternative groupings](../formulas/variants.tsv), including two proposals for no. 31, also yield no whole combination.

### The two lists with candidates for every plant under the narrower rule

* **Agrimony leaves + olive leaves**, with white wine. [Lylye, Data Set S1, p. 39 rows 15–17](../english/originals/ingredients.pdf#page=39) · [original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=39) · [english-150](../english/recipes.tsv#L61). Drawing 145 at no. 30 offers agrimony. Drawings 136 and 172 at nos. 29 and 32 offer olive. Each has visible leaves and each identification is a second choice. The two plants never share a group.
* **Mint juice + wormwood juice**, with egg yolk. [S1, p. 74 rows 4–6](../english/originals/ingredients.pdf#page=74) · [original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=74) · [english-280](../english/recipes.tsv#L120). Mint leads at 156, 159 and 196, beside nos. 32, 30 and 35. Wormwood is an alternative at 220 and 226, both beside no. 42. Neither organ is specified. We cannot identify juice from a drawing of foliage.

### Two more when doubtful names count

* [Trutmann f15v, no. 68, Leidig p. 333](../german/originals/LeidigFrauenheilkunde.pdf#page=334) · [original](https://opus.bibliothek.uni-wuerzburg.de/files/1310/LeidigFrauenheilkunde.pdf#page=334) · [german-15](../german/recipes.tsv#L16). A possible turnip at nos. 7 and 13 is separate from all candidates for bay at nos. 32 and 33. A pictured head cannot verify a berry. The bay powder is inferred from the preceding entry.
* [Trutmann f104v, no. 612, Leidig p. 342](../german/originals/LeidigFrauenheilkunde.pdf#page=343) · [original](https://opus.bibliothek.uni-wuerzburg.de/files/1310/LeidigFrauenheilkunde.pdf#page=343) · [german-26](../german/recipes.tsv#L27). This was a targeted follow-up. At [no. 8](../formulas/slots.tsv#L27) drawing 27 has tormentil as second choice. Drawing 29 offers bistort, a disputed reading of the second name. Drawing 28, between them, remains unexplained. No organ is specified. We cannot drop the intervening drawing to make a pair.

## Where the count alone can mislead

Among combinations with the same plant count, the strongest narrower overlap is [no. 30](../formulas/slots.tsv#L143) with [english-015, S1 p. 4 rows 9–20](../english/originals/ingredients.pdf#page=4) ([original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=4)). Both have ten slots. Only polypody (146) and borage (148) fit. A head is visible on 148 but the required flowers are unverified. A disputed agrimony gloss adds 145 on the broad test. Seven plant entries still lack a drawing, and the formula also has two other materials.

The [closest examples](nearest.tsv) below use both ranks and require the same botanical count. No. 21's boundaries are uncertain.

| No. | Drawings | Lists of this length | Most terms matched | One comparison |
|---|---:|---:|---:|---|
| 20 | 7 | 30 | 1 | Lily root at 83, english-059 |
| 21 | 7 | 30 | 1 | Lily root at 90, english-059 |
| 23 | 8 | 12 | 0 | All 12 fail |
| 24 | 6 | 30 | 1 | Lily at 103, english-264 |
| 25 | 5 | 25 | 1 | Mandrake at 110 or 112, salerno-21 |

[English-059, S1 pp. 14–15](../english/originals/ingredients.pdf#page=14) ([original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=14)) contains no mandrake for the first drawings of the two rows. All six remaining plant names lack candidates there. Compare [english-264, S1 p. 68](../english/originals/ingredients.pdf#page=68) ([original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=68)) and [salerno-21, Dorveaux p. 21 §46](../salerno/originals/dorveaux.pdf#page=41) ([original](https://archive.org/download/BIUSante_63370/BIUSante_63370.pdf#page=41)). Both include one extra material. Two possible mandrake drawings still fill only one mandrake entry.

Only a [single-plant coincidence](agreements.tsv) survives the broad test. The [Luminare maius, I.cxxiii.0, f29vB](../targeted/originals/luminare-maius.pdf#page=176) ([edition](https://www.pluteus.it/wp-content/uploads/2013/10/luminare-maius.pdf#page=176)) gives sugar and iris root. At no. 36, drawing 201 includes a root and bearded iris is the second suggestion. The text does not specify that species. Sugar has no corresponding slot. This selected case cannot establish the drawing's identity or translate its inscription.

## Replication and limits

Run `python3 compare.py` in this folder. [Checksums](inputs.tsv) cover each input. Recipe rows supply the source location, file relative to the source directory and original URL. The [drawing register](../formulas/slots.tsv) supplies coordinates and Yale files. Each list record keeps the botanical count distinct from the total. Entries are those counted in each source table. A processed oil or named juice can supply a plant name. A match for the plant alone cannot establish the process. A repeated name in two positions must have two drawings.

* [All plant terms](terms.tsv) retain the original English and lookup key. Lowercase, spacing, hyphens and apostrophes are standardized for comparison. Specified preparation and part words are removed for lookup. [Extra names](aliases.tsv) list the explicit equivalences and broader comparisons. The narrow test uses the same English name or an equivalent. Scientific names identify atlas choices only. One common name can correspond to several such choices. The broad test allows marked uncertainty, generic names and some related taxa. It does not conflate marsh mallow with mallow. No plant candidate was added to any drawing.
* Each term is an independent position in a bipartite graph. Maximum matching assigns distinct drawings without using order. This favors a match. For coverage we allow any of 238 drawings, even those outside the working assignments. Then we require a single group with the same size, once against botanical entries only and once including all named materials. The latter requires no extra materials. Blank no. 31 cannot match a list of zero plants.
* The organ test gives a second maximum after removing explicit root and leaf conflicts. An unrecorded organ need not be absent from the actual plant. Flower or fruit heads, seeds and bark remain unresolved. The displayed assignment is a maximum, possibly one of several. Nearest examples maximize matched positions, then minimize unmatched positions, then other ingredients, with ties broken by list ID. Rows with zero overlap are placeholders for the count only.
