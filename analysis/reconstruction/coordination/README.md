# MS 408 reconstruction

**Closed 17 December 2026.** [Findings and coverage](interpretation.md) · [Reading assignments](post-validation-pairs.csv) · [Release register](threads.json) · [Paused follow-up](schedule.json)

## Launch record · 17 December 2026

All ten leads were launched in the shared project with High reasoning. The [assignments](assignments.json) specify ten subagent roles per team, activated in stages. A role on that list does not imply a completed reading. The six reading teams begin with five pairs per team, each assigned the same material in opposing inspection orders. Readers record their own ink observations separately. Agreement among related models may reflect shared assumptions.

| Team | Responsibility | First stage |
|---|---|---|
| [MS 408 · 01 · Opening leaves](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:49ec2e5e2883c9f4de492b3854a76d7b8a9bd9dffcd3606475598dd6625c0d84) | Scans 001–060 · front covers and f1–30 | Paired reading |
| [MS 408 · 02 · Plant pages](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:6a5b53671a210e868d12680b69446e25ddfff19e7a0e353e66944e61bb4e3173) | Scans 061–104 · f31–52 | Paired reading |
| [MS 408 · 03 · Plants, wheels and zodiac](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:6da158b1ed4310806ecb29bd2105f7782e8954ada77f01a47e3f03f3ada69102) | Scans 105–134 · f53–73 | Paired reading |
| [MS 408 · 04 · Figures and foldouts](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:cf8bf7156bf951a515489173cadfd57b4a722d53d560e12c2ec997c0d34c18d2) | Scans 135–158 · f75–86 | Paired reading |
| [MS 408 · 05 · Roots, vessels and labels](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:09f0f7c5f2a222adceefe656c9a376fc9b1808bd27d9513fffc2f8740ef166e6) | Scans 159–182 · f87–102 | Paired reading |
| [MS 408 · 06 · Starred text and end matter](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:f7a0656edfc7d4a1d0ffaf215d9c97a5e3424edbe3faa867c0ecb392e173b077) | Scans 183–213 · f103–116 and binding | Paired reading |
| [MS 408 · 07 · Combinations of shapes](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:a49a6b5a9f019ab76e5f34d102a2ca446ba1bb01e342d4d238a7c6c70fd0eb1a) | Combination rules | Advance design only |
| [MS 408 · 08 · Distant context](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:49719f6ef9b277f84b424afd5002cd4a1f6618f9d36ff455c0a85460a5c67282) | Prediction from distant writing | Advance design only |
| [MS 408 · 09 · Pictures and meaning](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:89957eafa8ce72c86400851aa13ed9c9caeaaad647bbaec99ab222875e917e13) | Associations with pictures | Advance design only |
| [MS 408 · 10 · Independent validation](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:40fb5a39b567768fea27d37b88576dc23a4feea9f2911607b3a485a653b4c6c5) | Reserve and independent controls | Split released, controls underway |

## What the first test can cover

The [released split](../10-checks/split.csv) partitions [all 213 Yale records](../../../index.csv) into 185 development views and 28 reserved views from 14 whole leaves. The [selection protocol](../10-checks/protocol.md) keeps the earlier pilot, the earlier test and linked views out of this reserve. Only one eligible standalone leaf remained in scans 159–182. Whether there are useful labels on a reserved leaf is an open question. The test does not estimate a manuscript-wide frequency.

[Source photographs](../../../images/) · [Yale collection](https://collections.library.yale.edu/catalog/2002046) · [Panel index](../../../inventory/panels.csv) · [Split confirmation](../10-checks/READY.md) · [Release checksums](../10-checks/2026-12-17.sha256)

## Follow-up

The [handoff](followup.md) specifies how to move from each version of the readings to the independent checks without giving the answers to the analysis teams. The [thread register](threads.json) preserves the initial launches. The [follow-up schedule](schedule.json) runs every ten minutes in T3 until completion or cancellation. Timing depends on T3 being online and able to run the check.

### Progress

- 15:16 Brussels time · The validator released the split and all six reading teams started on development views.
- 15:17 · All three analysis leads started the advance designs without access to the readings. The main analyses remain pending.

- 15:19 · T3 showed all 60 visual readers started. The [assignment check](check_assignments.py) found 30 pairs with reversed scan sequences, exactly two assignments for each of the 185 development views, and no assignments for reserved images. This checks assigned work only. The six development counts in order are 52, 38, 26, 20, 22 and 27. The single-scan pair on the rosettes foldout received the six panels in [one order](../04-foldouts/readers/09/assignment.md) and [reverse order](../04-foldouts/readers/10/assignment.md).
- 15:19 · The [combination rules](../07-combinations/protocol.md) and [picture comparison](../09-pictures/protocol.md) have advance designs. For distant prediction, selection of an annotation box could give away its shape or measure how readers divide the writing. The lead has been asked to address this before opening the data.
- 15:19 · Some raw gaps precede an observation and others follow it. All leads were asked to preserve the original measurements and specify the reference side and direction in the handoff. Compare only aligned gaps. The uppermost runs are a first batch. Keep a separate account of middle and lower writing and incomplete surfaces.
- 15:26 · [Stage 1](../10-checks/stage1.md) is complete. Both readers recorded all 30 assigned windows. The initial check assumed that the saved rows retained inspection order. After one reader reported sorting the rows, the lead paired the two unchanged records by field ID. Seven roles completed. Coverage audit, independent scoring and reproduction remain pending. The six reading teams have yet to release their frozen data.
- The [distant context protocol](../08-context/protocol.md) now measures ink in fixed concealed strips. For scoring, lock the predictions before the target judges see the answer crops. The 30 initial windows do not automatically qualify as the new test sites.

### 15:26 Brussels check · 17 December

All six reading leads were running, each with ten readers. All 60 reader directories contained a first report, a first span table and a later batch table. This says nothing yet about the completeness of those tables. No development team had published its frozen release. The other four leads completed their due preparatory work. All three analyses, the full coverage audit and prediction scoring remain downstream. No replacement launches.

- Opening leaves · One report used incorrect folio labels. The reader confirmed selection by scan number. Check corrected labels in the eventual export.
- Plant pages · A navigation note suggested how to attribute ink visible through an opening. The lead removed the note and is documenting exposure. The same [navigation file](../../../inventory/panels.csv) includes earlier interpretations in other ranges. I asked the wheels and labels leads to omit free text from further inputs and document potential exposure. Do not treat agreement with a visible hint as independent evidence.
- Wheels · Longer continuations are under way. Preserve alternative groupings beside illustrations.
- Foldouts · A malformed coordinate on scan 153 and a duplicate line ID on 154 triggered corrections. The [reader correction](../04-foldouts/readers/06/correction.md) and [merge logic](../04-foldouts/build.py) retain their provenance.
- Labels · One span extended four pixels outside its image. The lead is recording a corrected export with the raw record preserved.
- End matter · Right edges had slipped into prose, affecting subsequent gaps. [Batch B](../06-text/readers/07/b/corrections.md) and [batch C](../06-text/readers/07/c/corrections.md) preserve repairs. I asked the lead to distinguish gaps inferred from restored bounds from direct measurements. Excluded small gaps cannot be read as zero.

Four file checks ran before material arrived. Opening batch 2 gave `zsh:1: no matches found: r??/batch2/spans.tsv` and the same for notes.md. Wheels gave `head: 03/notes3.md: No such file or directory`. Foldouts gave `zsh:1: no matches found: readers/06/corr*` and `grep: readers/07/report3.md: No such file or directory`. All those files have since appeared. No failed leads or unresolved missing-file checks. Two continuing interpretation risks to track are reader exposure to navigation comments and unlike gap conventions. The earlier validation pairing issue was resolved.

### 15:30 Brussels · First reading release

[Figures and foldouts](../04-foldouts/report.md) released [version 1](../04-foldouts/frozen.sha256). Ten readers in five pairs submitted 30 batches across 20 eligible scans and 28 panels. The 3,190 observations include more than one reading of some ink. They cannot be treated as counts of written signs. All 28 panels remain partial. The [gap record](../04-foldouts/gaps.md) refers to the previous span in each reader's inspection order. The [fold comparisons](../04-foldouts/folds.md) identify two secondary views to count only once. The original 153 and 154 records and documented corrections are preserved. Five reading releases are outstanding.

The same lead has started a separate continuation for missing rows, labels and curved passages using the existing pairs. The [register](threads.json) distinguishes the two runs. Keep the continuation outside the common development analysis.

### 15:31 Brussels · Second reading release

[Starred text and end matter](../06-text/report.md) released [version 1](../06-text/frozen.sha256). Five pairs submitted three batches each, covering 27 development scans at survey level. Each reader sampled ten rows per assigned dense face across 19 such surfaces. The export contains 4,985 observations. The first link check ran before the manifest existed and the lead subsequently verified the files. Four reading releases are outstanding.

The [handoff](../06-text/handoff.md) separates 233 reconstructed distances from measured gaps. For [f112v, scan 198](../06-text/lead/198.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006269)), see x1210–1255, y1560–1580. Ink falls inside the supposed 99-pixel space. Exclude the disputed value from clear-gap analysis. Reader 08 recorded 53 pixels, which remains an estimate.

The same lead and paired readers have resumed work on intervening rows separately. The 669 unmatched central landmarks are navigation aids, not an unread line count. Keep the continuation outside the common development release.

### 15:33 Brussels · Third reading release

[Plants, wheels and zodiac](../03-wheels/report.md) released [version 1](../03-wheels/frozen.sha256). Five pairs submitted 34 batches, including four targeted follow-ups where counterparts were missing. The 2,892 observations describe 556 sampled runs across 26 development scans and 38 panels. All scans remain partial. The [gap handoff](../03-wheels/gaps.md) records 394 visual estimates to the following span in inspection order, including three approximate values and an axis tie. None of the projected distances measures the length of a circular path.

The lead saw earlier interpretations in navigation notes. Individual reader exposure is uncertain. [Exposure notes](../03-wheels/exposure.md) identify possible shared strips and openings. Use [coordinates only](../03-wheels/navigation.csv) going forward. A separate continuation with the same lead and pairs has started for remaining straight and circular writing. Three initial releases are still outstanding.

### 15:33 Brussels · Fourth reading release

[Opening leaves](../01-opening/report.md) released [version 1](../01-opening/frozen.sha256). All ten readers supplied three batches and two revisited a disputed passage, yielding 3,616 exported observations across 52 development views. Four pairs of middle selections shared no image area. The lead retained the panel name corrections in the [change log](../01-opening/changes.csv). The same lead is following up separately on missing paired passages, including 005, 023, 038 and 053. Two reading releases are outstanding.

### 15:34 Brussels · Fifth reading release

[Roots, vessels and labels](../05-labels/report.md) released [version 1](../05-labels/frozen.sha256). Five pairs submitted 3,356 observations and the lead added 73, for 3,429 on the 22 eligible scans and 32 panels. Some readers may have seen free-text navigation notes. All panels remain partially examined. [Gap conventions](../05-labels/gaps.csv) differ by reader. The same lead is following up with the original pairs on missing passages and isolated runs. The first release from the plant pages remains outstanding.

### 15:36 Brussels check · All six first releases received

[Plant pages](../02-plants/report.md) delivered the sixth release with 6,317 short observations on 38 development scans and 75 retained gap estimates. The reader corrected 20 coordinates on scan 94 from the wrong vertical origin, leaving the originals intact. The proposed 50-pixel gap on scan 97 contains ink and was excluded. On 99–101 the lead and both relevant readers saw a navigation hint. Treat the repeated view as one occurrence. All 38 surfaces retain unfinished detail.

The [common development version](development-v1.md) contains 24,429 observations. All six assignments, reader ledgers, exports, coverage tables and reports matched their respective manifests. Exactly two readers were assigned per development view and none of the 28 reserved views entered the six exports. This establishes the scope of the files. It does not certify complete readings.

All ten second turns were running by 15:37. Six leads are following up on missing rows and uncertain details, independently of the frozen release. The other four have started the combination, context and image analyses and the coverage audit. Validation scoring is pending all three prediction locks. Two recurring risks remain, possible exposure to older navigation notes and differing gap conventions.

**Resolved checks.** Three offline link checks ran before the manifest existed and reported `AssertionError: (PosixPath('report.md'), 'frozen.sha256')` or the equivalent absolute path. All three manifests and their checks have since completed. The plant gap parser reported `AssertionError: (65, 1, '33', 930, 610)` and `KeyError: (78, 4)`. The [final audit](../02-plants/gap-strips.csv) contains the corrected 33-pixel and 53-pixel strips. Interim file lookups returned `No such file or directory` for opening batch A and the end-matter supplement. Those files are present. No failed lead or outstanding release error.

## 15:46 Brussels check · 17 December 2026

All ten second assignments started in their existing threads. The [coverage audit](../10-checks/coverage-v1/README.md) reconciled the 213 scans. All 60 readers supplied the 370 assigned records of work on 185 development views. Boxes from both readers intersect somewhere on 180 views. The remaining five are four edge views and the back cover. Intersection cannot establish that two readers examined the same stroke. The 28 withheld views have no entry in the six development exports. No lead failed.

All six supplementary readings were active at the start of this check, separate from the common version. Opening readers revisited the four disjoint windows, plant readers considered pale traces on 093, and the wheel readers extended the rings and adjacent rows. Foldout readers kept disputed crossings separate, the label readers distinguished surveyed darkness from unexamined areas, and the end-matter readers reached all 19 target faces with at least one pass. There is still unexamined writing. Counts of observations cannot be used as counts of signs.

**Two previously known risks persist.** Earlier navigation hints may have influenced some readings and measurements use different gap conventions. The [audit of distances](../10-checks/coverage-v1/limits.md) found ten following gaps without a consecutive short span in the same run. Seven refer to wider context records, two to earlier readings, and one lacks a subsequent record. Never join these to the next file row. Retain the disputed 198 measurement separately. Use scan, panel, reader, line and order together. Leaving out panel would collapse 1,140 records. Avoid double-counting exposed edges replicated within development.

**Three corrected audit failures.** The checker treated a count as a path and raised `ValueError: ('04-foldouts', '01', ['readers/01/spans.tsv', 'readers/01/spans2.tsv', 'readers/01/spans3.tsv'])`. Python 3.9 reported `TypeError: zip() takes no keyword arguments`. The collision across panels produced `AssertionError: (130, '09', 'A', 1)`. The auditors corrected the path column, made the length check explicit and included panel in the identifier. The checks then passed without changing the common release.

**Other diagnostics.** Interim reads returned `sed: 03/G.md: No such file or directory` and `cat: roles/09.md: No such file or directory` while the readers were working. [Both](../03-wheels/supplement-01/03/G.md) [files](../07-combinations/roles/09.md) arrived. A shell lookup returned `zsh:1: command not found: shasum`. One coordinator listing shadowed the search path and could not find find, sort, cut or head. A clean shell resolved the listing. Environment probes returned `ModuleNotFoundError: No module named 'scipy'` and `ModuleNotFoundError: No module named 'cv2'`. The analyses proceeded without those optional packages. After numerical warnings, the [independent arithmetic check](../08-context/arithmetic.txt) found a maximum absolute difference of 2.73 × 10⁻¹¹ or less across 19,602 probabilities.

**Development only.** [Shape combinations](../07-combinations/predictions.md) specify two related predictions with shared ink. [Farther context](../08-context/summary.csv) did not beat the nearest features in either direction on 222 agreed sites across 23 development groups. The [picture decision](../09-pictures/predictions.md) stops without testing. Even the plausible four-way alignment on [f100v](../09-pictures/report.md) admits competing assignments. There is no score for that study and no inference about the existence of meaning.

The completed [picture report](../09-pictures/report.md) considers 123 possible links over ten layouts. Its link check first returned `AssertionError: (PosixPath('sources.md'), 'inputs.sha256')` before the dependency list was ready. The [input list](../09-pictures/inputs.sha256) now appears in the verified 100-file release. Early file reads `head: 03/H.md: No such file or directory` and `cat: r06/C.md: No such file or directory` resolved when [the wheel continuation](../03-wheels/supplement-01/03/H.md) and [the label continuation](../05-labels/supplement-01/r06/C.md) arrived.

### 15:50 Brussels · scoring started

The three lead reports and matching release digests arrived. The [shape](../07-combinations/report.md), [context](../08-context/report.md) and [picture](../09-pictures/report.md) releases contain 130, 157 and 100 verified entries respectively. I matched the selected instructions, code and model to the releases, then provided the [checksums](scoring-v1.sha256) and [scoring instructions](scoring-instructions.md) to independent validation. The third turn started in the same thread. No validation result is available yet. All six supplements continue independently.

The foldout comparison raised `IndexError: list index out of range` pairing two tables by file order. Sorting by the explicit row number and checking scan, panel, reader and line resolved the comparison. Two early lookups of roles/10.md returned `No such file or directory` before the [shape literature review](../07-combinations/roles/10.md) was filed. The wheel supplement reported `head: 08/F.md: No such file or directory` while the reader's [table](../03-wheels/supplement-01/08/F.tsv) was arriving.

The [wheel note](../03-wheels/supplement-01/08/F.md) arrived. A label supplement lookup returned `wc: r09/D.tsv: open: No such file or directory`. The reading is still in progress at the end of the check.

## 15:56 Brussels check · 17 December 2026

All ten current run IDs matched the [register](threads.json). Seven due assignments ran, including six supplements and independent scoring. The three analysis releases remain closed. No lead failed. Two previously recorded evidence risks remain.

**One new limit on interpretation.** The two independent reviewers found no suitable record of the vertical limits surveyed in the earlier reserve windows. Choosing boundaries using the ink to be predicted could bias the sample. The [coverage rule](../08-context/predictions.md) therefore stopped this test before site selection. The lead recorded the stop at 14:52:09 UTC with SHA-256 `c97a673c043dbdfd63d4843b54c71edf6a5169a5734736cd4444ebbfda0e3a57`. No predictions or outcomes were generated for that test. The [development finding](../08-context/report.md) has no independent result on new leaves. The [picture decision](../09-pictures/predictions.md) stands. The [shape tests](../07-combinations/predictions.md) are in progress. The verifier reproduced the candidate list and image sheet hashes. Selection was fixed before inspection in context. No reserve readings were released to other teams.

**Five separate supplements completed.** Each ledger records ten original readers. I checked the manifests against the deliveries and confirmed the exported scan IDs were development only. These observations can overlap other records and are outside the version used for predictions.

| Reading area | Supplement status |
|---|---|
| [Opening leaves](../01-opening/supplement-01/comparisons.md) | Active. More strips were assigned where earlier readers saw only the wider context. |
| [Plant pages](../02-plants/supplement-01/report.md) | Frozen. All 38 eligible views were inspected. The 3,920 local observations cover 37 scans. All 22 records for 092 were retained separately because of possible duplication. A five-pixel gap measured above the cited span on 075 was omitted from the derived table. |
| [Wheels and zodiac](../03-wheels/supplement-01/report.md) | Frozen. 8,415 observations across 25 scans, with 128 lacking a counterpart. |
| [Figures and foldouts](../04-foldouts/supplement-01/report.md) | Frozen. 8,501 observations across 20 scans, with 163 lacking a counterpart. All 28 panels remain partial. |
| [Roots and vessels](../05-labels/supplement-01/report.md) | Frozen. All 204 assigned windows were visited. Keep the 8,247 reader observations separate from 43 lead records on 22 scans. Reader 09's previously missing [batch D](../05-labels/supplement-01/r09/D.tsv) and [notes](../05-labels/supplement-01/r09/D.md) arrived. |
| [Starred text](../06-text/supplement-01/report.md) | Frozen. All 763 targeted rows on 19 faces received paired attempts. Seven endpoints remain substantially disputed. |

**Corrected checks.** The foldout origin comparison stopped at `AssertionError` on 86r3 A11. The source reader had revised the right edge from 5340 to 5386. The [two versions](../04-foldouts/supplement-01/reader-finalization.tsv) were preserved and all 8,501 origins subsequently passed. In the label supplement a local file shadowing Python's inspect module caused `NameError: name 'read' is not defined`. The renamed helper ran. The crop check raised `AssertionError` starting at `r01/A.tsv` line 2, box (6510, 1035, 6625, 1150). Correcting the coordinate parsing exposed `AssertionError: [(PosixPath('r09/D.tsv'), 46, (1439, 2443, 1599, 2534))]`. The [derived export](../05-labels/supplement-01/method.md) clips this right edge to 1595 and two others on 181 to 2780. Raw records remain intact. Assembly then succeeded.

Early file reads returned `No such file or directory` for opening r04/F.tsv, wheel 10/G.md, 07/H.md and 08/G.md, label r09/E.tsv and E.md and a relative lookup of 07-combinations/nominate.py. All reader files are present. The validator used the verified nomination script. Independent calculation reproduced the development results with the previously diagnosed matrix arithmetic warnings.

## 16:06 Brussels check · 17 December 2026

All ten latest run IDs matched the [register](threads.json). Both due assignments ran. Opening readers finished and the validation lead is still working. All six supplementary releases and the three analysis releases are now frozen separately. There is no new failed check. Two previously documented methodological risks remain.

The [opening supplement](../01-opening/supplement-01/report.md) records 70 reports from the same ten readers. The export covers exactly 52 development scans. Of 13,497 records, 9,533 describe ink or isolated features. The rest include drawing, blank, unreadable and unfinished stretches. Both readers revisited all four previously disjoint selections. On [scan 023](../01-opening/supplement-01/comparisons.md) at x807–939, readers agree a small closed outline exists and group it differently. The [derived bounds](../01-opening/supplement-01/bounds.csv) limit two estimates to the crop without changing either source report. Seventeen [selected rectangles](../01-opening/supplement-01/queue.csv) remain outside the assigned areas. The supplement supplies no complete-page claim.

The two shape scoring implementations passed their synthetic checks and were frozen before any votes reached the scorers. Independent judging continues. No score or release is available. The previously documented context and picture stops stand. The withheld pages remain with validation.

## 16:15 Brussels · independent scoring closed

All ten leads completed the assigned phase. The [scoring release](../10-checks/SCORING-READY.md) was verified against its supplied digest and all six entries in the final manifest passed. No new failed release check. The independent verifier recorded a parser correction before scoring. Two previous methodological risks remain. The interpretation tests are complete. No further transcription can change their scores.

The [roster](post-validation-pairs.csv) assigns only the original 14 pairs with previously withheld pages, twice per scan in opposite order. The [navigation file](post-validation-navigation.csv) contains panel geometry without earlier interpretations. Six continuation requests started in the same six reading threads before the project owner asked whether it was worth continuing. They cover transcription only. No new study was started. Keep the [interpretation findings](interpretation.md) away from the readers.

## 16:16 Brussels check · 17 December 2026

All six due transcription assignments are running in their existing threads. The other four remain complete. All six working directories are present. Before their creation, directory lookups returned `zsh:1: no matches found: 02-plants/post-validation*` and `No such file or directory` for 03-wheels/post-validation and 05-labels/post-validation. No reading or scoring check failed. Two previously recorded methodological risks remain.

## 16:26 Brussels check · 17 December 2026

All ten run IDs matched. All six due reading leads remain active, with no frozen handoff yet. The four analysis and validation releases remain closed. The working directories show observations or working notes from ten of 28 assigned reader roles at this check. There are four in plant pages, two in wheels, two in foldouts and two in labels. This is a count of roles with some work on disk. No claim of completion or full paired coverage follows. Opening leaves and starred text have no reader observation table yet. One starred-text reader confirmed resumption. The affected leads are already checking the original reader sessions. No substitutes or additional assignments.

The empty-output lookups returned `zsh:137: no matches found: r??/*tsv` on opening leaves, `zsh:59: no matches found: readers/??/*tsv` on foldouts and `zsh:1: no matches found: readers/*/spans.tsv` on starred text. The opening searches with `grep -v csv` also returned no matching files. The first foldout tables have since arrived. No new failure in a frozen release. Two known methodological risks remain.

## 16:36 Brussels check · 17 December 2026

All ten run IDs matched. All six due assignments ran. Two have finished, four remain active and the analysis and validation releases remain closed. The two completed manifests are in the [register](threads.json). The paired exports cover the assigned eight scans in the [original roster](post-validation-pairs.csv). The [plant report](../02-plants/post-validation/report.md) documents six faces, 1,343 raw observations and 1,320 retained spans. The [label report](../05-labels/post-validation/report.md) documents two faces, 533 observations and 26 paired body rows. It retains 16 peripheral locations filed by a single reader. Neither export changes the interpretation tests.

Reader files have now appeared in all six ranges. In the opening range, 03 and 09 filed both faces and the lead is checking the other sessions. Both delayed wheel readers filed observations. The foldout pair covering 139–140 filed both faces and the other pair confirmed access. In starred text, 03 and 04 have filed tables and the first pair is still pending. Lead observations remain separate.

Two errors were corrected. The foldout review raised `ValueError: invalid literal for int() with base 10: 'NaN'`. The [reader correction](../04-foldouts/post-validation/readers/01/corrections.md) restores start coordinate 958 for 139 R27 in the export while preserving the original file. A label check raised `ValueError: too many values to unpack (expected 12)` and passed after the checker included the panel field. The early lookup `zsh:1: no matches found: coverage*` resolved when the [coverage file](../05-labels/post-validation/coverage.csv) arrived. A wheel lookup returned `head: 04/111.md: No such file or directory` during that reader's second face. The [report](../03-wheels/post-validation/04/111.md) has since arrived. Two known methodological risks remain.

## 16:46 Brussels check · closed at 16:49 on 17 December 2026

All ten registered runs finished. The four outstanding teams delivered the final 20 scans. Opening leaves covered eight, plants near the wheels four, figures four and starred text four. Plant pages and roots and vessels had already delivered eight. Across the six later releases both assigned readers filed work for each of the 28 previously withheld scans. Ledger orders, exported reader and scan combinations and coverage rows reconcile with the roster. There are 56 reader–scan accounts and 11,307 exported records. These include repeated observations and some non-writing. The [synthesis](interpretation.md) links all six reports and the frozen interpretation tests. All 34 local links resolve. The analysis and scoring manifest digests still match their registered values.

The [starred-text assembly](../06-text/post-validation/incidents.md) stopped with `AssertionError: ('04', 189, '28', 1)`. The reader's order restarted at two overlapping image strips on lines 28 and 34. Eleven continuation numbers in the combined table now reflect the preceding four entries on each line. The originals and [numbering history](../06-text/post-validation/provenance.csv) are preserved. The check passed and the lead verified 151 manifest entries. Early listings of coverage.csv, ledger.csv, flags.csv and rows.csv returned `No such file or directory` before the correction. All four files arrived. A separate `zsh:1: no matches found: readers/06/*recheck*` and an empty search for corrections resolved when the foldout reader filed [the revisions](../04-foldouts/post-validation/readers/06/corrections.md). The lead reopened images individually after `Code Mode session output limit reached`.

No unresolved delivery failure. Two previously recorded methodological risks remain. The later readings changed no score. The scheduler confirmed the requested task is disabled with no next run.
