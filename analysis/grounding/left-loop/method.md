# How the left loop was tested

[Findings](README.md) · [Photographs](index.html) · [First plan](plan.md) · [Extension](followup.md) · [Earlier work](prior.md)

## Material

The entry point is the [current visual index](../../parallel/index.html). Its [existing export](../bull-test/ranking/runs.tsv) is described [here](../bull-test/ranking/method.md). A fresh [display projection](../display.cjs) supplies the ink boxes. The export excludes unassigned or tentative groups, through-hole duplicates, flagged features, extra material and spans. All counts concern indexed candidates, including the provisional word divisions. Forms missed by that inventory have no chance of entering this comparison. Crossed shafts remain separate. No EVA label or word establishes an identification.

The [source register](register.tsv) contains 138 ordinary Yale colour photographs with local paths, original URLs, dates, institution and SHA-256 values. The [first register](sources.tsv) and [additional register](additional-sources.tsv) overlap. The original scans are unchanged.

* The continuous sample includes every eligible uncrossed ■ on scans 10–13, 47–49, 78–79, 115, 141, 175–176, 189 and 201. Its two page sets have 550 and 484 sites. No loop rating was used to select these pages. They were chosen to span sections, not to represent the book in proportion to page count. Four positions also occur in the [earlier matched-cup sample](../../interchange/heads/scored.tsv).
* The first group A is ▲■✦▼▼▷, the second B is ▲■◆▲◈. DA and DB add ◇ at the front. The full index has 326 A, 339 DA, 34 B and 26 DB outside scans 127–134. The 15-page comparison already has 26, 22, 3 and 0 respectively. The 674 additional cases are 300, 317, 31 and 26. They are analysed separately when asking whether the same pattern holds on other pages. The [first shuffled set](key.tsv) contains 1,365 sites, including 331 additional A or B. The [extension](additional.tsv) contains the other 343 with a drop. The extension followed selection of the first batch and preceded merging of the ratings.
* Two readers rated each detail. Nine pairs of agents had separate contexts. They used the [same instructions](read-first.md), the [guide](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png) and the [later guide](../../parallel/review/late-guide/key.png) with the source details from the start. Batches 8 and 9 have 172 and 171 tiles, the others 195 each. The same models, evidence, selection and guide can give common errors.
* For horizontal passages the upper detail starts 14 pixels above the indexed top, spans 116 pixels horizontally and ends about 60% down the box subject to a 76 pixel crop limit. Twelve angled cases use a centred 230 px square turned upright and the first 54 rows of a centred 116 by 102 px detail. Shuffled sheets enlarge the samples 2.45 times. This reduces exposure to low neighbours without masking all intruding strokes. [Larger passages](gallery.tsv) use the same centres or a shift at a page edge. The twelve rotated passages have blank padding outside the source bounds. Individual [locations and scores](sites.tsv) include the batch, plate, tile, scan, folio, segment, ink number and original box. Sheet coordinates count across four columns, then down.
* Each line in the [raw records](readings/) gives plate number, then left and right judgements as one two-character code per tile. R means a visible outward return around a pale centre, allowing a small break. N means a bare tip. P preserves filled or projecting shapes without a secure return. A question mark means unresolved. The [merged table](merged.tsv) uses a dash for any disagreement on a side. For the left, 1,064 are agreed bare, 550 agreed returns, 20 agreed projections, 37 agreed unresolved and 37 disagreements. Only one disagreement pits R directly against N. The full one-versus-two comparison requires an agreed right return and agreed N or R at left. That leaves 918 bare and 461 looped. The other 329 stay unresolved under this rule. This deliberately enriched sample cannot estimate book-wide frequencies.
* A further pair of readers checked [14 continuous passages](contexts/sites.tsv) selected without the upper judgements, including all eight pairs in the 15-scan sample with firm edges, matching suffix on one line and the two different openings. [Notes A](contexts/a.md) · [Notes B](contexts/b.md). After tallying, another pair reviewed every adjacent AA case in context, without the votes. [Sites](pairs/sites.tsv) · [Notes A](pairs/a.md) · [Notes B](pairs/b.md). Their observations are kept separate from the plate scores. The earlier bull readers' uncertainty about f69r is retained [here](../bull-test/ranking/readers/sky-a.md) and [here](../bull-test/ranking/readers/sky-b.md).

## Comparisons

[Counts](counts.tsv) · [Matched comparisons](comparisons.tsv) · [All adjacent pairs of the four target patterns](pairs.tsv)

In the first plan, keep any agreed N or R at left. The result is 138/332 after ▲ versus 63/253 after ◇▲. The two readers separately give 139/334 versus 63/253 and 138/337 versus 63/253. Even assigning all nondefinite lefts against the result gives 138/351 versus 66/256. The main report shows the closer physical comparison with an agreed right return. The stricter requirement costs precision.

In the comparisons table, “left” keeps both clear left readings, “right” additionally requires R on the right, “firm” requires no possible gap at either edge, and “both” requires that and R on the right. Segment edges are accepted. X and Y counts use all cases passing each rule. Only matched strata contribute to the adjusted difference. For each stratum weight the difference in loop fractions by the product of the two group sizes divided by their sum. Calculate the weighted average in percentage points. The direction columns count matched strata with higher X, higher Y and equality.

For a conditional comparison fix both opening counts and the total loop count in each matched stratum. Assign the loops across those positions in all possible ways. Convolve the hypergeometric distributions of X loop totals, then sum the probability of totals at least as far from expectation in either direction. A small tail means the observed difference is unusual under that specific exchange of positions. Shared rows, omitted ink, reader effects and choices of strata can make positions nonexchangeable. The comparisons are exploratory, overlap, and have no correction for multiple tests. These tails are not probabilities of different letters.

## Checks on the interpretation

* **Same direction on different pages.** With a visible right return the two preselected page sets give 68/147 versus 36/103 and 47/130 versus 21/121. The difference adjusted within scans is 18.6 percentage points overall, conditional two-sided tail 0.0000152. Of 14 scans with comparisons, nine favour this direction and five go the other way. Matching the complete suffix too leaves 252 sites and a 26.3 point difference. Matching scan and segment gives 19.0 points. Matching scan, segment and suffix simultaneously reduces this to 32 sites with a tail of 0.254. Small sets should not receive much weight.
* **Readers.** On the 15 pages each of the seven independent pairs gives the same direction after adjustment for page. The extra examples have different reader pairs for the two openings. The independent repetition for A should therefore be treated with more caution. With the additional firm-edge requirement those extra cases give 38/85 versus 11/89.
* **Spaces.** With firm edges and a clear right return the 15 pages give 49/113 versus 23/96. Ignoring gaps within a segment, look for the nearest two indexed shapes before the shafts, without crossing unknown shapes. This gives 127/326 versus 59/226. A lone preceding oval here includes ovals inside longer groups. This checks dependence on spaces, not character boundaries.
* **Writing conditions.** Among 860 comparable tips on the 15 scans there are 61/120 returns in first groups of segments versus 227/740 later. Where an oval precedes, an approximate overlap test takes the oval's lower right corner as origin. Using the scan's median tall-box height H, test the preceding segment's indexed boxes from 0.4H left to 0.35H right, with a bottom no farther than 1.12H above. This is a coarse indication of crowding, not a tracing of actual contact. There are 116/374 returns with overlap and 76/186 without it. The opening difference persists after matching position, following outline and overhead category. But horizontal room before the oval and the dropping stroke are tightly linked. Matching scan and whether the distance between the right edges of the oval and preceding mark exceeds 0.65H leaves only ten oval-only cases versus 120 with a drop. That comparison is inconclusive.
* **Other contexts.** Right after □, the upright low loop with a tail, only 3/55 have both returns, compared to 189/546 right after any ▲ inside a group. The result favours fewer after □ in all seven comparable scans. The low marks here are index assignments and require independent review before a more specific interpretation. The later comparison of linked and unlinked cups likewise depends on how tightly one matches the rest of the ending. The study distinguishes forms, not sounds.

## Reproduction

Run in this directory with Python 3, Node, libvips and the project files. All reading files are fixed inputs. Check the checksums before rebuilding. The optional gallery smoke checks use headless Chrome.

```sh
python3 verify.py
python3 prepare.py
python3 merge.py
python3 surroundings.py
python3 stats.py
python3 context.py
python3 repeats.py
python3 row.py
python3 gallery.py
python3 verify.py
python3 browser_test.py
```
