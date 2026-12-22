# How to check the readings

[Open the dictionary](index.html) · [Study contract](contract.md) · [Initial reservation](reservation.md) · [Earlier studies](prior.md)

## What is and is not independent

Everyone in the project has access to a manuscript that has already been studied. The new tests withhold passages from particular analyses and give fresh readers restricted assignments. They cannot erase what the coordinator or earlier work has seen. Page samples were chosen for section coverage. They are neither random samples of medieval writing nor independent copies. A page may contain several different folios. The [earlier exposure audit](../01-orientation/all/physical-repeats.csv) and [wheel audit](challenge/report.md) explain overlap.

The [reservation](reservation.md) set aside five blocks, using the outer scan on each side as a buffer. A separate team controlled six wheel scans. Earlier source titles and reports subsequently identified 41, 85, 146 and 147 as prior examples. In particular a prior pen study discussed an instance on 145 in a buffer and named 81r. The position and pair protocols exclude the four named test scans from primary results. All 20 appear separately. The [sealed scores](test/scored.sha256) preceded [release to the map readers](test/release.md). New map edits never entered either calculation. File digests preserve versions and cannot establish chronology on their own.

## First rows

[Rule](test/protocol.md) · [Locators](test/locate.md) · [Observation A](test/j1.tsv) · [Observation B](test/j2.tsv) · [Shuffled panels](test/blind.py) · [Key](test/key.csv) · [Scores](test/scores.csv) · [Outcomes by scan](test/positions.csv)

Three locators independently covered different ranges. Two additional readers each assessed the same 120 shuffled windows under the same [instructions](test/score-instructions.md). They agreed on 113 including shared uncertainty. The drawings can betray a margin or the blank above. The primary comparison discards a set of three when any member lacks a definite common answer. Each first left window covers 105 pixels from the first ink. The interior starts 240 pixels farther in. The two sets have different numbers of abstentions. Red ticks on the [first](test/positions1.jpg) and [second](test/positions2.jpg) contact sheets delimit positions, not signs.

On 13 complete primary scans, the fixed yes/no/no forecast got 29 of 39 right. Uniform yes got 21 and uniform no got 18. The first exceeded the mean of the next two on 12 scans, lost on one. The one-sided sign calculation gives 0.00171 under exchangeable independent scan signs. Shared layouts and hands weaken that assumption. Interior results were 8, 6, 4 positives on 11 complete scans, with 20 of 33 decisions correct against 18 for the majority. The direct left vs interior comparison for first rows had only four discordant pairs, three favouring the edge. The data support a first-row effect more clearly than a uniquely first-position effect. In the 20-scan sensitivity analysis, 17 left triples were complete, with 16, 4 and 10 positives. See [scoring code](test/score.py).

## Following one row into another

[First rule](restart/method.md) · [Left assignment](restart/l.md) · [Right assignment](restart/r.md) · [Unadjusted scores](restart/summary.tsv) · [Alignment notes](restart/alignment.md) · [Aligned scores](restart/aligned-summary.tsv) · [Aligned rows](restart/aligned-rows.csv)

Two pairs of readers saw opposite sides of the first 16 lines on twelve starred pages. Each side counted its own lines. The first result was 22 of 34 tall after early endings against 45 of 121 after other endings. A right-only reader could miss a line entirely when it ended in the left half. Overlaying the numbers on the full page exposed this on [190](restart/190.jpg), [191](restart/191.jpg), [192](restart/192.jpg), [193](restart/193.jpg), [199](restart/199.jpg) and [201](restart/201.jpg). A separate reader traced the correspondence without the scores. The adjusted analysis gives 35 of 38 against 32 of 117. The revision is post hoc. Right x equal to half the frame width for an absent line is a bound used for classification, not a measured endpoint. For 193 row 16 the ink just passes halfway. The discrepancy does not affect a forecast within those 16 rows. The [code](restart/score.py) keeps both alignments.

A [new fixed check](restart/check/lock.md) on 183–189 used a wider right crop, from original x725, overlapping the left crop but hiding the tested starts. Each reader saw only one side. Both crops were extended vertically to include all sixteen rows on 187. No changes were made to alignments. See [left observations](restart/check/l.tsv), [right observations](restart/check/r.tsv), [rows](restart/check/results.csv), [counts](restart/check/counts.tsv) and [code](restart/check/score.py). The association has the same sign on all seven scans. One left answer was uncertain. Scan 183 has stained ends. Scans 185 and 189 show why a line count tied to one horizontal slice can fail. The cutoff is a drop of 320 pixels relative to the longest of the sixteen rows at right, regardless of indentation at left. The stars and writing were assessed by the same left reader, so the star comparison has less separation.

The low curl suggested by 189 motivated [another test](restart/hook/lock.md) away from that page. Two fresh readers judged 270 shuffled details. Four cases did not enter the main comparison because of disagreement, ambiguity or uncertain previous shape. See [marks](restart/hook/results.csv) and [split results](restart/hook/summary.tsv). The pages were already known. Do not treat this as new blind material for the coordinator.

## Reconstruction and retrieval

[Two-hole forecast](test/pairs.md) · [Code](test/pairs.py) · [All trials](test/pairs.csv) · [Scores](test/pairs-summary.tsv) · [Visual check](test/pairs.png)

The experiment supplies the two possible fragments. It hides their assignment. A correct answer scores one, a tie half. The primary two-sided resemblance rule won on ten scans and lost on six. The right-only variant scored 144 of 256. Treat this as a possible lead because several alternatives were tested and some guide cuts sever tall forms. It cannot determine reading direction. The broader 20 scans gave 170 of 314 correct against 147 wins and 57 ties for width. See the [earlier failed whole-area test](../05-validation/scored.md). The new [image lookup](retrieval/notes.md) is independently implemented for navigation. Its ten suggestions per box remain outside the list of accepted observations unless explicitly discussed by a reader.

## Reproduction and limits

Keep the project folders together and open [index.html](index.html) locally. The previous map remains intact except for a navigation link. The four map teams delivered [early](maps-a/report.md), [later](maps-b/report.md), [post-test](maps-c/report.md) and [wheel](challenge/report.md) assessments. Original pixels start at top left, far edges excluded. Automatic boxes retain locally straightened views, including ring projections. Reader edits use quarter turns clockwise. No reading order follows from an ID or the order of the selector. The earlier transcription-free first-page layers remain [separate](../08-concordance/first-page/notes.md). The updated map omits each referenced prior box once and adds each drawn correction. This allows both merges and splits. Unresolved regions and omitted neighbouring exposures remain in the scan walk.

From this directory use Python 3 with local Pillow and NumPy. Run [build_maps.py](build_maps.py), [retrieval/build.py](retrieval/build.py), [entries/build.py](entries/build.py), then [dictionary.py](dictionary.py). [check.cjs](check.cjs) takes a local playwright-core path and Chrome executable. It checks files, lookup destinations and selected interactions. It cannot verify an interpretation. Each earlier entry retains its proposed analogy, local comparisons and cautions. For earlier observations where the exact paragraph is unknown, the page description and original location are provided instead of an invented paragraph assignment. Some descriptions cover a whole illustration or a block. Comparison counts include alternative, overlapping and contrary examples.

Yale University Library, Beinecke MS 408. [Local image index](../../../index.csv) · [Manifest](../../../manifest.json) · [Yale collection](https://collections.library.yale.edu/catalog/2002046). Existing local scans consulted 17 December 2026. The original acquisition date is absent from the source index. [Coverage](coverage.csv) and [occurrences](occurrences.csv) include direct TIFF links, Yale URLs and original checksums. No new external sources.

## Continuation on 18 December 2026

[Opening snapshot and assignment rules](ledger/report.md) · [Additional map inspection](revisions/report.md) · [Control surfaces](surfaces/report.md) · [Orientation transfer](transfer/report.md) · [Paired gaps](flanks/report.md) · [Shape retrieval and exchanges](trials/report.md) · [Repeated rows](doubles/report.md) · [Star and pool captions](meaning/report.md) · [Restoration](loss/report.md) · [Concealed strips](loss/hidden/report.md)

Run these scripts with Python 3 and the project’s existing Pillow and NumPy from this directory. The old reserved scores stay fixed. Do not select or retrain on those blocks. The newer investigations are new tasks on known development leaves. A fresh reader or a concealed strip does not make a whole page new.

* For the transfer use `transfer/score.py` with the original judgments. Run `compare.py` inside flanks for its two lists.
* For image trials use `trials/cards.py`, `trials/readers.py`, `trials/swap.py` and `trials/control.py`. The inputs include a frozen copy of the pre-revision maps and rankings. The continuous comparison uses [one reading](continuity/a/notes.md) and [the other reading](continuity/b/raw-notes.md) of the same two starred leaves. Their shared ink cannot count twice.
* For restoration run `loss/score.py`, `loss/score.py contrast`, `loss/hidden/panels.py` and `loss/hidden/score.py`. The original coordinate sheets, both context scores and both strip scores are inputs. Preserve these files.
* Assemble maps, retrieval and dictionary as above, followed by `ledger/build.py` then `ledger/suggest.py`. Run `trials/repeat.py` using the saved map and current warning list. The [file-only gate](check.cjs) covers both layers, old locations, interactive comparisons and the continuous walk. It does not check whether a proposed reading is correct.

The 18 December additions use existing Yale originals. No external material acquired. TIFF paths, SHA-256 values and original URLs are in [coverage.csv](coverage.csv). The dates above describe consultation, not original acquisition.

## Extending existing entries without changing addresses

The [first search](inspection/proposals.csv) and [input inventory](inspection/before.csv) were frozen before the [paired inspection](inspection/report.md). Run `inspection/make.py` to recreate the unmarked contexts with red corner guides from the TIFFs. The ten reader TSVs are human-readable observations. The dictionary builder calls [merge.py](inspection/merge.py) to append them after the earlier records in each entry. Rebuilding the ledger then removes the reviewed items from the unassigned list. The [suggestion code](ledger/suggest.py) uses the frozen template set. It cannot learn from the new readings. The [earlier checksums](inspection/before.sha256) refer to the prior assembly. Use [the current hashes](inventory.sha256) for this edition.

## From rings to rows

The [turned study](turns/report.md) follows the first paired inspection. Its [frozen inventory](turns/start.csv), [prior selections](turns/before.csv) and [first reader scores at sampling](turns/at-selection.csv) remain inputs. The build compares all three earlier selection inventories with the current addresses. The first map warnings missed two kinds of partial exposure. Use the combined register and the explicit notes in the current ledger. The additions do not intersect any of the four-window repeat trials, exchanges, 384 reviewed search hits or 127 remaining proposals.

* After the main build, run `python3 -B turns/make.py`, then `python3 -B turns/collect.py`. These recreate the 165 sheets, join the ten original reader TSVs and apply current exposure warnings. The preselection file keeps the earlier warning state. Redrawing a different sample after the second readings would invalidate the comparison.
* Run `python3 -B turns/follow.py panels` to recreate the concealed order, then `python3 -B turns/follow.py` to join the two original second reader TSVs, publish the final viewer data and write the per-scan summary. Use the same Python random generator with seed 40821. The reader texts are observations, not generated outputs. Run [the strip measurements](turns/strip/measure.py) from the project root.
* [The focused file-only check](turns/check.cjs) takes the same two arguments as the main check. It covers both directions of all turned links, the second readings, new arc selections, exclusions, map cautions, filters and the narrow display. The [previous digests](turns/before.sha256) precede those additions.

## Testing the continuation

The [bend test](bends/report.md) reuses the 125 published locations with their prior judgments, in accordance with the [recorded predictions](bends/lock.md). Run `python3 -B bends/panels.py`, `python3 -B bends/rows.py` and `python3 -B bends/score.py` with the original two reader TSVs. The scorer matches each right-side observation to the original selection by address and coordinates. It adds a second view to the same entry without counting it again. In the summary the first letter is cue presence, the second is exactly two open bends. The [focused browser check](bends/check.cjs) takes the same arguments as the main one.

## Stroke search, crossings and concealed shafts

[Findings and limitations](outlines/report.md) · [Frozen selection](outlines/lock.md) · [Reader codebook](outlines/read.md) · [Forecast details](outlines/scoring.md) · [Exposure-filtered work list](outlines/remaining.csv)

The [previous inventory](outlines/before.csv) and [previous ledger](outlines/start.csv) are fixed inputs. [Earlier hashes](outlines/before.sha256) refer to that assembly. The current build checks the old selection records at their original addresses. Keep the six original blocks and buffers out of this round. A held-out scan here is withheld only from fitting. The files capture repeated photographs, alternate views and uncertain boundaries. The profiles are new observations of earlier windows. A wide cut can substantially increase overlap without identifying further instances. A reader code names visible features only. No transcription was an input.

Run from this directory after the maps are built. These commands recreate products from the local originals and saved observations. They do not recreate the independence of the readings. The image builders use Pillow and the path search uses NumPy. Keep the earlier files from [reader sessions](outlines/readings/) with their names, including the resumed batches.

```sh
python3 -B outlines/make.py
python3 -B outlines/pairing.py
python3 -B outlines/collect.py
python3 -B outlines/predict.py
python3 -B outlines/check-angle.py
python3 -B outlines/cross.py
python3 -B outlines/contact/panels.py
python3 -B outlines/contact/score.py
python3 -B outlines/return/panels.py
python3 -B outlines/return/score.py
python3 -B outlines/sites.py
python3 -B dictionary.py
python3 -B ledger/build.py
python3 -B turns/collect.py
python3 -B turns/follow.py
python3 -B outlines/context.py
```

[Profile selection](outlines/lock.sha256), [pairing](outlines/pairing.sha256), [scorer](outlines/predict.sha256), [fixed primary results](outlines/results.sha256), [path selection](outlines/contact/lock.sha256) and [split-view rule](outlines/return/lock.sha256) use paths from here. Check the [panel key](outlines/return/panels.sha256) and [vote and result hashes](outlines/return/results.sha256) from inside outlines/return. The last two script outputs involving angles and per-scan transfer are descriptive follow-ups. Three further rows were chosen after scoring. [The offline check](outlines/check.cjs) takes the same browser arguments as the main one. It verifies the new pages, profile addresses, second readings, crossing links, forecasts, location order and mobile filters.

## Comparing neighbouring edges independently

The [within-row control](outlines/within.py) follows the earlier flank study. It calculates the mean number of matches under rearrangement within each guide and within guide and width class. This and [the angle contrast](outlines/check-angle.py) are follow-ups to the broader prediction. The [manual study](outlines/light/report.md) fixed a narrower forecast before independent readers located openings. Read the [selection and scoring contract](outlines/light/lock.md), [location rule](outlines/light/locate.md), [left](outlines/light/read-left.md) and [right](outlines/light/read-right.md) assignments and [scoring convention](outlines/light/scoring.md). The angle demonstration chooses its examples after the test. The [wheel and pool comparison](outlines/pool/report.md) has its own [criterion](outlines/pool/lock.md). Both sets of observations precede any comparison with actual Petersen entries.

To reproduce the last additions, use the saved TSVs and votes, the earlier map and the existing exposure flags. Run these from the dictionary directory. The classifications of openings use the exposure warnings only. The new overlapping selections do not feed back into the forecast, the search or the scoring. The row photographs come from the original TIFFs. The wheel and pool selections are hand written. The map builder checks stable addresses against [the preceding release](outlines/pool/before.csv).

```sh
python3 -B outlines/within.py
python3 -B outlines/light/panels.py
python3 -B outlines/light/score.py
python3 -B outlines/light/link.py
python3 -B outlines/light/sites.py
python3 -B outlines/light/sensitivity.py
python3 -B outlines/light/rows.py
python3 -B outlines/pool/rows.py
python3 -B dictionary.py
python3 -B ledger/build.py
python3 -B outlines/context.py
```

Check [initial digests](outlines/light/lock.sha256) and [the wheel rule](outlines/pool/lock.sha256) from this directory. The [scorer](outlines/light/scoring.sha256), [locations](outlines/light/selection.sha256) and [fixed outcomes](outlines/light/results.sha256) use paths from inside outlines/light. The [targeted offline check](outlines/light/check.cjs) accepts the same browser arguments as the main one. It covers the new openings, all six reveal examples, the eight linked comparisons, wheel and pool selections and narrow display.

## Wider views and a masked continuation

[Results, readers, sources and limitations](recuts/report.md) · [Window plan](recuts/lock.md) · [Search plan](recuts/match/lock.md) · [Continuation plan](recuts/angle/lock.md). From this directory use Python with NumPy and Pillow. No network access or transcriptions required. The sheets, keys, original votes and decisions are supplied. Work in a copy to regenerate images. Do not recruit a new blind panel on these materials and combine their results with the original votes.

```sh
python3 -B recuts/panels.py
python3 -B recuts/score.py --ink
python3 -B recuts/score.py
python3 -B recuts/results.py
python3 -B recuts/rank.py
python3 -B recuts/same.py
python3 -B recuts/context.py
python3 -B recuts/angle/select_rows.py
python3 -B recuts/angle/score.py
python3 -B dictionary.py
python3 -B ledger/build.py
python3 -B outlines/context.py
python3 -B recuts/publish.py
```

The left and right reader sheets in recuts/angle are shuffled independently. For a one-based position p, sheet number is 1 + floor((p−1)/20) and item number is 1 + ((p−1) modulo 20). Sheets 1–12 were read by a1 and b1, 13–24 by a2 and b2 in each directory. A dash in shared judgments preserves disagreement. The pair comparison uses the first left code and the right code. The longer ending comparison uses the second left code and the right code. The by-scan comparison multiplies the number of left-present cases with a pair at right by the number of left-absent cases without one, and reverses the outcomes for the rival.

Use recuts/check.cjs with the installed Playwright Core directory and Chromium executable as its two arguments. The pre-review register and original occurrence list are recuts/start.csv and recuts/before.csv. The current ledger builder requires every earlier link and observation to survive. The [projection data](recuts/observations.csv) retain local proposals, source footprints and both readers. [Passage corrections](recuts/corrections.tsv) use the same local coordinates. The map projects these through the original zone transform. Original exposure flags take precedence over a visual resemblance. Earlier scripts that read the frozen samples retain their old definitions.

For version checks use the paths as written in recuts/selection.sha256 and recuts/match/{plan,frozen}.sha256 from this directory. Use recuts/key.sha256, recuts/match/continuation.sha256 and recuts/same/{lock,output-fix}.sha256 from recuts, substituting match/context-at-selection.txt for context.py in the continuation freeze and same/original.py.txt for same.py in the original same-choice freeze. The later context script also produces the follow-up views. Check recuts/angle/{plan,selection}.sha256 from recuts/angle. The [current digest list](inventory.sha256) includes the new inventory and comparison results before any possible access to Petersen entries.

## Neighbouring shapes and prediction in either direction

From the same directory run `python3 -B echoes/build.py` for the index and frozen choices, `python3 -B echoes/publish.py` to score the supplied judgments and export the browser data and `python3 -B echoes/context.py` to reproduce the five original passages. Use echoes/check.cjs with the same two arguments as recuts/check.cjs. [Selection rules](echoes/lock.md) · [Reading guide](echoes/read.md) · [Interpretation](echoes/report.md).

The inputs in echoes/plan.sha256 and chosen sheets in echoes/selection.sha256 are relative to echoes. The index follows the earlier adjacent cuts in their recorded order. Only sites with both first profiles usable and fully specified and neither marked as a repeated exposure enter. Each visible-side feature vector uses the earlier contrast, gradient and size descriptor. Ties go to the first in the original order. Remove all six windows after each trial. The tested search operates on known-side rectangles only. Printouts of the full neighbouring profiles are for inspection after scoring. In scores.csv the three binary positions record agreement on the concealed left edge, high pair, right edge in that order. A value of 111 still leaves the middle untested. The visual grades provide that check. Preserve leading zeros when loading the file.

## Inner curves and complete edge search

[Passages and tests](middles/report.md) · [Frozen population](middles/start.csv) · [Old selections](middles/before.csv) · [Position key](middles/key.csv) · [Main rules](middles/lock.md) · [Follow-up rules](middles/unassigned/lock.md) · [Full row selection](middles/context.md).

The new work uses the original Yale files and existing orientation transforms. Red corners mark provisional windows. The [first generator](middles/panels_new.py) samples native colour near each guide, straightening rings and allowing surrounding ink outside earlier region crops. The displayed crop or page is never the sole source. Use the original rectangle, scan number and map links with the [Yale index](../../../index.csv). The [edge supplement](middles/outer_sheets.py) reorders the same local views without a further lossy encoding. Every 12th interior sheet beginning at six and every 10th supplementary edge sheet beginning at five were double read.

Run the following from this directory in a working copy. Stored judgments are inputs. Recreating contact sheets uses the local scans, NumPy and Pillow. No network is needed.

```sh
cd middles
python3 -B panels_new.py
python3 -B assemble.py
python3 -B agreement.py
python3 -B predict.py
python3 -B robust.py
python3 -B passages.py
python3 -B choose.py
python3 -B unassigned.py
python3 -B score_trials.py
python3 -B outer_sheets.py
cd ..
python3 -B dictionary.py
python3 -B middles/passages.py named
python3 -B ledger/build.py
python3 -B outlines/context.py
python3 -B recuts/publish.py
python3 -B middles/publish.py
python3 -B middles/wheel.py
python3 -B middles/review.py
python3 -B middles/verify.py
```

The [eleven entries](middles/entries.tsv) and [thirty-six selections](middles/sites.tsv) preserve local readings followed by a1 through a4 from middles/passages and the six comparisons from f84r. The latter preserve the intermediate register at middles/outer/start.csv and the 4,780 earlier addresses in middles/outer/before.csv. The eight trials also have independent longer readings b1 through b4. The a3 reader saw later position metadata for 27–31 but inspected only 20–25. The two comparisons from the single strict trial enter the original entry after the prior selections. Score files give paths to reader notes relative to the dictionary root. Use the printed sheet and item numbers in the raw files. Each comparison sheet has eight trials in numeric order except the single strict trial. Similarity uses the existing descriptor, rounded to six decimal places, with the highest score first. Only the displayed choices compete. They cannot establish the fraction of all instances recovered.

The original 4,748 links are checked against the new list in ledger/build.py. The opening version for echoes/build.py is now in middles/start.csv. For the original echoes/plan.sha256 and echoes/selection.sha256 substitute that register and middles/echoes-original.txt respectively. The interface reads current overlap flags. Earlier snapshots retain the original flags. Use middles/outer/initial/publish.py as the archived text of middles/publish.py. The three original tables and script data are alongside. Nothing in later edge judgments enters the forecasts or trial selection. A print statement in the first unassigned generator addressed the obsolete entry column and stopped with `KeyError: 'entry'`. The corrected diagnostic counts tasks. Selection is unchanged. Check the original plan against unassigned/initial.txt, the revision against unassigned/print-fix.sha256. Paths in the interior manifests are relative to middles. Use middles/check.cjs with the same two arguments as the earlier offline checks.

For the [repetition test](middles/sequences.md), run `python3 -B middles/sequences.py` and `python3 -B middles/three.py` after publication. The additional scripts use the current data and original guide crossings. For the supplement see [the selection rules](middles/outer/lock.md) and [the new visual reviews](middles/corrections.tsv). For the [pattern directory](index.html#patterns/all/0/0), the first example prefers an unflagged agreeing second interior judgment without a conflicting edge judgment, otherwise the first available. Its neighbour is the first on another scan. These are navigation choices. The ordering is by number of scans, with code order for ties. The supplementary offline checks are middles/outer.cjs and middles/patterns.cjs. They take the same two arguments as middles/check.cjs.
