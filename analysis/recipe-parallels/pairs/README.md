# Does a pair of seven-item lists fit f99r?

**I found no persuasive pair.** Two consecutive lists repeat the first and fourth names, but both start with flowers and the second ends with a mineral. The strongest candidate with seven botanical entries on each side aligns three resins where we would expect two root designs. Neither gives us a plant name to read from the manuscript.

## What the drawings predict

On [f99r, scan 175](../../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)), [reader A](../reader-a/counts.tsv) and [reader B](../reader-b/tiers.tsv) give J20 and J21 seven drawings each. [Set reader A](../../vessel-comparison/identification/sets-a.md) and [set reader B](../../vessel-comparison/identification/sets-b.md) chose the repeats without species names or captions. The [slot table](../formulas/slots.tsv) gives full original pixel boxes.

| Position | J20, drawings 80–86 | J21, drawings 87–93 | How strong? |
|---|---|---|---|
| 1 | #80 near 590,1240 | #87 near 680,1910 | A loop over a crossing. Two tips against three, and only the latter has dotted tracks. |
| 4 | #83 near 1180,1270 | #90 near 1380,1920 | Stronger. Three hatched intervals between bands. One stack slopes, one is nearly level. |

Test **A + ? + ? + B + ? + ? + ?** twice, with A and B different. The unknowns can overlap. As a stricter check, allow no other shared name. The third drawings in particular look different. Both [plant reader A](../../vessel-comparison/identification/plants-a.md) and [plant reader B](../../vessel-comparison/identification/plants-b.md) picked #78 with #91. This predicts another link from J19 position 11 to J21 position 5 if J19's two tiers form one list. The [nearby captions](../../vessel-comparison/identification/picture-check.tsv) differ at both main pairs, with placement uncertain at #90. Repeated design need not mean repeated ingredient.

## What survived in 392 rows

| Criterion | Eligible lists | Pairs | Share any two distinct entries | Repeat distinct entries first and fourth | Only those links |
|---|---:|---:|---:|---:|---:|
| Seven botanical entries, omitting other constituents | 31 | 465 | 34 | 5 | 0 |
| Same, one per related family or identical list | 25 | 300 | 21 | 1 | 0 |
| Seven total constituents | 33 | 528 | 16 | 2 | 0 |
| Seven total, all botanical | 5 | 10 | 3 | 0 | 0 |

- **Botanical lists.** Four hits repeat entire lists within Florentine variants. Three pairings come from roots-04/05/09 and one from roots-16/18. See [f. 43v B](../roots/originals/florence.pdf#page=96) ([online](https://www.pluteus.it/wp-content/uploads/2014/01/nuovo%20ricettario.pdf#page=96)) and [f. 65r A–B](../roots/originals/florence.pdf#page=123) ([online](https://www.pluteus.it/wp-content/uploads/2014/01/nuovo%20ricettario.pdf#page=123)). [Barcelona, ff. LXXVIv–LXXVIIr](../roots/originals/barcelona.pdf#page=162) ([online](https://archive.org/download/BIUSante_pharma_res217882/BIUSante_pharma_res217882.pdf#page=162)) is a related witness. Its fourth gloss was inferred from Florence. In [Trotula §223](../../figures/fertility/comparison/originals/green.pdf#page=175) ([online](https://ndl.ethernet.edu.et/server/api/core/bitstreams/b73a9967-44d7-4f68-9290-173bd2c90cd4/content#page=175)) a reference reuses the same herbs. Two Latin mallow terms share one English gloss, so that pair fails the two-distinct-names check.
- **The remaining botanical hit** is [Lylye Data Set S1, p. 33 rows 13–21](../english/originals/ingredients.pdf#page=33) ([online](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=33)) and [p. 52 rows 14–22](../english/originals/ingredients.pdf#page=52) ([online](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=52)). Both have nine entries. Filtering to seven aligns storax (tentative) first, mastic third and frankincense fourth. Labdanum moves from second to fifth. None of the eight twelve-botanical lists supplies the predicted J19 link in either orientation.
- **All constituents.** In [S1 pp. 72–73, english-277/278](../english/originals/ingredients.pdf#page=72) ([online](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=72)), borage flowers and licorice align, raisins shift from third to fifth and Armenian stone concludes the second list. Ignoring the difference between wormwood and its leaves, and between Indian myrobalan and its rind, raises the overlap from three to five. This is the only consecutive seven/seven pair among all 421 S1 groups. The other hit, [Hoki table 1, p. 67, AT mild red and white](../eastern/originals/genizah.pdf#page=9) ([online](https://www.jstage.jst.go.jp/article/orient/52/0/52_59/_pdf#page=9)), repeats the first **four** entries, including lead white, and counts just three botanicals each.

## What changes the result?

If touching #89 and #90 count once, the second list has six positions and the fourth design falls in slot three. No botanical pair fits in 930 comparisons. Three full-list pairs fit first and fourth-to-third. Only english-278/013 has just those two links, with the mineral in one and goat whey in the other, in reverse source order. See [S1 pp. 3–4](../english/originals/ingredients.pdf#page=3) ([online](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=3)).

Among 300 reduced botanical pairs, five share the first name and five the fourth. Reversing both rows tests seventh and fourth and gives zero. Four pairs agree in first and second. The one first-and-fourth hit belongs to the same work, among 157 such pairs. These are frequencies in a selected sample. Formula families, editorial groupings and conventional order make a random shuffle a poor historical model. No evidence here separates a recurring drawing convention from a recipe. A useful next test would be an independently identified pair of roots whose names and positions also predict #78/#91.

## Audit

Run `python3 compare.py` here. [Inputs and hashes](inputs.tsv) identify the exact selection. [Locations](locations.tsv) links eligible rows to originals. [Counts](counts.tsv), [all 21 position pairs](positions.tsv) and [individual overlaps](matches.tsv) include the sensitivity checks. The last file retains any pair sharing the first slot, the designated fourth or at least two distinct entries anywhere. Numerals around > are one-based positions. Each seven/seven pair counts once. Seven/six is directional.

[Code](compare.py) preserves each source table's order, part words and question marks, folding case and normalizing curly apostrophes. No species assignments or synonym matching enter. Botanical categories vary, especially for oils and waters. The reduced comparison keeps the first eligible member per explicitly grouped family or identical list. The parts_dropped check removes selected trailing part terms and doubts, retaining all slots. S1_raw restores the untranslated groups using the published editorial names. S1 adjacency means consecutive identifiers in the table, with gaps preserved. The last count column gives the expected number of hits if each list is independently shuffled, summing over each pair the probability of two distinct matches in the target slots. It is a descriptive benchmark only.

[Source metadata](sources.tsv) refer to existing local editions. [English selection and normalization](../english/README.md), [root variants](../roots/README.md) and [Trotula alternatives](../trotula/README.md) document major dependencies. S1 order is that of a normalized supplement. No manuscript collation or new visual reading was made here.

