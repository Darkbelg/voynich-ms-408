# Methods and audit trail

[Report](README.md) · [Evidence gallery](index.html) · [Original protocol](protocol.md) · [Raw returns](votes/) · [Files and hashes](sources.csv)

## Which score was tested?

The [original instructions](../template.html), lines 13–14, prioritize leaf and reproductive arrangement, then habit and roots, downweighting colour and size. The [builder](../build.py), lines 15–16 and 23–42, reads supplied integers, checks descending order and attaches a search-pool tag. The [revision](../historical/template.html), lines 18–20, asks for comparison with historically plausible forms, including how the parts join. Its [builder](../historical/build.py), lines 9–10, 26–30 and 64–83, takes candidates in the original atlas order, substitutes revised integers in that order, then sorts by historical eligibility and descending score. Access is a separate filter.

| Page | Original input order and scores | Revised input in that same order | Revised lead |
|---|---|---|---|
| f29r | Aloe 50, Phytolacca 46, Digitalis 40 | 38, 36, 44 | Digitalis 44 |
| f41v | Aconitum 69, Dactylorhiza 44, Daucus 43 | 67, 40, 39 | Aconitum 67 |

Check scan 57, line 55 of [early](../early.psv) and [revised early](../historical/early.psv), then scan 82, line 25 of [middle](../middle.psv) and [revised middle](../historical/middle.psv). [First CSV](../../Plant%20matches.csv) lines 164–166 and 242–244, [historical CSV](../../Historical%20plant%20matches.csv) lines 170–172 and 252–254. Foxglove moved up by four points and its competitors fell by twelve and ten. No mechanical conversion of organ features to percentages appears in either path. I traced these rows and did not rerun or alter the atlas builders. See also the [earlier audit](../medieval-plant-calibration/methods.md).

The new test uses the same four descriptive bands and broad priorities. It is a **genus proxy**, with fresh judges, candidate sets, a refusal option, separate trait ratings and no geographic ranking. Scores measure resemblance. They neither sum to 100 nor supply odds. The [first test](../medieval-plant-calibration/README.md) used different books, differently selected subjects and separate groups for inclusion versus omission. I adapted its [rating prompts](../medieval-plant-calibration/rating.md), separated direction and number from structure, added a genuine naming decision, and balanced omissions within judge. No drawing from its keyed panel or earlier reader vote was reused. The two requested unkeyed pages use the original TIFFs and new rivals. Do not pool the studies or attribute their differences to the skill of medieval artists.

## Key, sampling and independence

The [Purdue overview](https://tulip.hort.purdue.edu/herbalimages/index.php) ([copy](originals/index.html)) and [database](https://tulip.hort.purdue.edu/herbalimages/results.php?manuscript=M.652) ([raw HTML](originals/m652.html), [offline table](catalogue.csv)) cover the Morgan set. In their [2013 paper](https://www.hort.purdue.edu/newcrop/pdfs/9242-JANICK.pdf#page=2) ([local](originals/janick.pdf#page=2), p. 2, Database), Janick, Whipkey and Stolarczyk describe a Morgan Library spreadsheet as the source for M.652 names. They grouped across books by names even where pictures differed. Their main comparison used 433 Book I images. The current website has 453 Morgan records. K14, 244r bottom, lies outside their Book I study. We used the website. We did not independently obtain the spreadsheet. Neither Current and Source Binomial agreement nor agreement with another copy establishes the correct biological identity. The adjacent 4v and 5r names show why a Greek stem alone cannot serve as a genus key.

I found the set through alxbouchard's [study 138 methods](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-feuilles-et-ombelles/METHODS.md) ([offline](../bouchard-overlap/originals/research/2026-12-15-feuilles-et-ombelles/METHODS.md), Evidence and selection) and [study 90](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-manuscrits-apparentes/BOTANIQUE.md) ([offline](../bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/BOTANIQUE.md), opening examples). The former tests leaf and head shapes separately with family-enriched controls. The latter examines image correspondence and order. Our endpoint is recovery of a named genus under omission. Those studies and the Purdue catalogue share source material. Their conclusions are not extra votes.

I selected names after seeing catalogue fields, including adverse comments, before making the [first contact sheet](selection.png). This is a challenge sample, including two M.652 labels sharing an *akoniton* stem, spike and bell comparisons, and pairs likely to test stability. No representativeness claim. [Set numbers](protocol.md) were fixed before returns. The implementation uses positive set numbers, 0 for scan 57 and −1 for scan 82. In [options](options.txt) the first two names after the number are shared alternatives, the third replaces the key. I knew the answers and saw the pictures when designing alternatives. Some are related plants, others are plausible on one organ alone. A close rival can be visibly more appropriate than the catalogue plant. For example, 105r suggested cabbage. This deliberately tests difficult lists. Adding a third rival also changes list composition.

## What was hidden

Eight fresh AI contexts, with no inherited conversation, comparisons, other readers' judgments or web references supplied. This separates judgments, while shared model training and familiarity can still correlate errors. No generated evidence, EVA, text clustering, or putative Voynich readings were used. This is not a test of human experts.

* [Picture masks](masked.png) follow [key.csv](key.csv), in original Purdue JPEG pixels, origin upper left, rectangles left/top included and right/bottom excluded. Grey covers lettering and some adjacent ink. Some edge marks remain. No scoring or open reader flagged a legible Morgan name or recognized Morgan page. [Cards](cards/) retain supplied resolution, including very small images (244r bottom is 185 × 128). K21 combines the two stems on 84r as one catalogue entry. The [label views](labels/) enlarge the complementary windows threefold and can contain bits of art. K16 and K26 are whole-page reductions with surrounding writing intact. C called K16 f30r. The [Yale index](../../index.csv), orders 57 and 82, supplies the keys for page identity only.
* Greek readers in ascending and descending order were asked to transcribe visible letters with uncertainty, avoiding botanical inference. [First](votes/greek1.tsv) and [second](votes/greek2.tsv) returns, [decisions](corroborated.txt). Both readings were adjudicated before opening the visual scores. The subset checks the main stem only. Unresolved catalogue keys remain in the primary analysis as specified.
* The two unaided picture readers in opposite orders received [open instructions](open.md). [First](votes/open1.tsv) and [second](votes/open2.tsv) responses preserve differences in what was counted as a head, flower or fruit. They saw whole plants. A change in dominant code does not prove a specific transformation. Four pairs lack comparable flower or fruit information. Neither unknown nor missing counts as agreement.
* The four list readers received [scoring instructions](task.md) with one of [A](A.txt), [B](B.txt), [C](C.txt), [D](D.txt). Each of the six possible pairs saw four keyed lists together. Every card had its own shuffle. No quotas on naming or declining. [A](votes/A.tsv), [B](votes/B.tsv), [C](votes/C.tsv), [D](votes/D.tsv) preserve decisions, scores, reasons and flags. No labels shown back to readers. The record in [design.sha256](design.sha256) covers the test and images before returns, [open.sha256](open.sha256) the separate unaided prompt before its readers, [labels.sha256](labels.sha256) the transcription check, and [readers.sha256](readers.sha256) the responses. Hashes preserve contents, not an external timestamp.

## Counts and reproducibility

| Reader | Correct / wrong / NONE with key | Wrong / NONE without key |
|---|---:|---:|
| A | 4 / 2 / 6 | 1 / 11 |
| B | 2 / 2 / 8 | 6 / 6 |
| C | 4 / 0 / 8 | 4 / 8 |
| D | 3 / 2 / 7 | 3 / 9 |

| Highest mean | Key offered, correct / wrong / tied | Withheld, wrong / tied |
|---|---:|---:|
| Below 40 | 0 / 3 / 0 | 3 / 0 |
| 40–59 | 2 / 2 / 0 | 3 / 0 |
| 60–79 | 3 / 5 / 1 | 11 / 1 |
| 80–100 | 6 / 2 / 0 | 6 / 0 |

| Subset | Agreed with key, correct / wrong / abstained | Agreed without key, wrong / abstained | Highest mean with key, correct / wrong / tied |
|---|---:|---:|---:|
| 12 targeted | 2 / 1 / 9 | 2 / 10 | 4 / 8 / 0 |
| 12 in six further pairs | 4 / 1 / 7 | 4 / 8 | 7 / 4 / 1 |
| 20 corroborated Greek stems, overlapping both | 6 / 0 / 14 | 5 / 15 | 10 / 9 / 1 |

[Results](results.csv) include best score, lead over second, each decision in reader order and two unaided choices (repeated for convenience, count once). Agreement NONE includes disagreement. The strict field adds the predeclared score and margin conditions. [Means](means.csv) omit missing trait ratings from averages. The paired open colour code is reproductive only, the scored colour can include other visible pigment. The structural prompt excludes number, hue and direction but not every individual judgment respects these boundaries. For example D assigned structure +2 to the tight leafy head on K25 without visible flowers. This single available vote supplies its absent-list *Brassica* structure mean. No correction was made. Trait comparisons use key-present lists only. The equal-sum diagnostic gives zero to missing means and does not reproduce the whole score. [Summary](summary.txt) includes pairwise points against two alternatives per usable card (half for ties), band counts, subsets and the omission analysis. No fitted cutoffs, causal claims or independent replication through repeated drawings.

All 453 Morgan JPEGs and the full results page match the earlier repository digests. The [ledger](sources.csv) links sources, archival versions, retrieval dates, locations and SHA-256 values. Complete Purdue Morgan illustration set, not a complete scan of the codex. Raw pages may call external styles or scripts. The [gallery](index.html), [catalogue](catalogue.csv), source images and PDF work without them. The original catalogue refers to a data/images subfolder, while the gallery links to the archived JPEGs directly. Modern comparison pages and photos are existing project copies. Only the cited text and individual figures were used. The existing Wisconsin archive reports a missing Foxy cultivar picture, unused here.

From this directory, Python 3.9.6 and Pillow 11.3.0. No new reader calls needed. The following reproduce the responses analysis and gallery offline.

```sh
shasum -a 256 -c design.sha256 labels.sha256 open.sha256 readers.sha256
python3 score.py > summary.txt
python3 gallery.py
python3 check.py
```

For reconstruction in a copy, [catalogue.py](catalogue.py) extracts the table, [view.py](view.py) makes the first sheet, [prepare.py](prepare.py) renders masks and cards and [panels.py](panels.py) assigns readers. [sources.py](sources.py) reconstructs the ledger against the surrounding project. [fetch.py](fetch.py) is only for missing online JPEGs. The two Yale details are native unscaled crops at the report coordinates, right and bottom exclusive. The paper page was rendered with pdftoppm at 2400 pixels on the long side, detail rectangle (240,990,1580,1300). [Text extraction](janick.txt) is for lookup, use the [PDF](originals/janick.pdf) for columns.

Setup issues were resolved. An initial undotted M652 lookup [returned no records](originals/no-results.html). The documented M.652 form worked. Three connection resets and a timeout appear in [retrieval.log](retrieval.log). Retrying recovered all missing files. An optional parser check gave `ModuleNotFoundError: No module named 'bs4'`, so extraction uses the standard library. The first ledger build gave `AssertionError` on URL equality at index 14. The register sorts 8r bottom ahead of 8v. Matching by its catalogue index instead of its page-order field fixed that join. Cards use the catalogue directly. Git status was unavailable (`fatal: not a git repository`). All outputs are confined to this directory.
