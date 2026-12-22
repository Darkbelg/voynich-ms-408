# Question-mark review log

[Visual book](../index.html) · [Procedure](README.md) · [Queue](queue.tsv) · [Unreadable ink](unreadable.md) · [Published readings](decisions.tsv) · [Open decisions](open.tsv)

## Result

**19 December 2026** · Of the **7,746** original question marks, **4,315** received readings, **590** were set aside and **2,841** remain open with assessments. The [audit](audit.py) reconciles every ID. The [script and position screen](scope/README.md) includes the inside covers, central zodiac labels, exposed drawings and repeated views through holes. The [nine rings on scan 158](#the-nine-rings-on-f85v-and-f86r) have separate records. The remaining questions can be studied by condition or passage.

The second comparison on f35r–f37v and the first on f38r were completed by replacement readers after the pause. They rechecked the original photographs and preserved the original descriptions. The [alternate guide](README.md#1-freeze-the-selection-before-interpreting-it) applies from scan 159.

## Single gaps worth revisiting

[Review the 112 candidates](index.html) · [Instructions](README.md#reviewing-the-112-single-gaps)

Of the 2,092 runs with questions, 1,387 have a single question in the register and at least one other labelled location in the view. In 750 of these the outline is visible but unclassified. The [shortlist](shortlist.tsv) gives 450 where both readers proposed the same complete group sequence. It preserves their brackets and the reason each was held. The first 112 also meet the [first-pass rule](README.md#1-freeze-the-selection-before-interpreting-it), including checks on both boundaries and on tentative neighbours. None of these candidates has been promoted.

At [174001025 on f96v](../index.html#174), both readers chose G7 without reservations. The question is whether a faint bar through the post links the two low cups. That would change how the crossing is counted. The other 111 first-pass candidates all carry at least one reservation. Agreement alone cannot settle them.

Run `python3 review/shortlist.py` from the visual book directory to check the list. Add `--write` to refresh it. Keep this table away from fresh readers because it contains proposed labels. Each row gives the original coordinates and names the batch with the neutral location list and the two independent observations. The [source table](#ordinary-yale-colour-originals) identifies the original photographs.

## What changed

The [pilot](pilot/README.md) resolved four of the original 7,746 question marks. This pass began with **7,742** visible. The 25 open pilot cases and eight earlier open decisions on f114v and f115r already had reviews. The packets below account for **7,178** of the other 7,709.

- **4,311** original locations gained a reading. In 58 cases the reading covers multiple parts, including a repartitioned crossing on f20v. In 20 cases two held numbers cover one outline. In 35 more cases the readings include 37 previously labelled neighbours. These decisions add 4,320 outlines. One other oval, 206952002, is a second view of a previously labelled G87 through a hole. The net increase is 4,319 outlines in the default view. [Component rectangles](parts.tsv) and [joined numbers](joins.tsv) preserve the distinction. The underlying index is unchanged.
- The packets left 2,867 open. The pilot and earlier page reviews supplied 33 more assessments. The [separate inventory](scope/locations.tsv) accounts for 59 of the combined assessments and 531 previously unreviewed locations. All **590** stay visible as original ink. They are excluded from the sign counts and queue. Historical comparisons below include the earlier observations.
- **2,841** visible questions have an assessment. Of those, 148 are unreadable, 1,188 partly unreadable, 1,055 unclassified, 317 uncertain marks, 53 outside the main text and 80 diagram features. The [damage list](unreadable.md) keeps the partly readable G75 at 203041008 separate from these counts. On f17r 33901016 and 33901017 now belong to the separate margin inventory. Their old damage notes remain on their cards.
- The book shows **2,841** question marks in **2,092** indexed runs. Since the pilot, 2,870 indexed runs lost their last question through new readings alone. Two more runs, 15503011 and 15503203, required both a reading and removal of a repeated box. Another 161 left the queue entirely because the relevant marks were set aside. No word boundaries or translations follow.

## Completed packets after the pilot

Each name opens the two readings alongside the hidden controls. The other links give the exact positions and independent stages. Every packet also retains its selection and private key. The first three prepared selections predate the condition column. The date for all 86 completed packets was 19 December 2026. Controls were sampled with seed 408 plus the scan number. See the [guide digests](pilot/guide.sha256). Scan 030 appears in the second-stage guide. Its G9 example 30001014 at x1347–1404 y640–694 is on a different line and clear of all nine locations in the packet, including the surrounding crop. The G8 guide example 36005026 on scan 036 is at x2503–2522 y807–834. The eight packet boxes on that scan all end above y646 or start below y1102. The G6 example 151009007 is on the line above the two closest boxes in the f83r–84v list. Its entire guide crop at x671–769 y794–881 is clear of both. The nearest starts at x786 y907.

| Comparison | Selection | Targets | Published | Kept open | Controls matched by both | Original observations | Group comparisons |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| [f1r](f1r/compare.tsv) | [Priority](f1r/locations.tsv) | 18 | 5 | 13 | 11/12 | [1](f1r/1-raw.tsv) · [2](f1r/2-raw.tsv) | [1](f1r/1-read.tsv) · [2](f1r/2-read.tsv) |
| [f1r-lines](f1r-lines/compare.tsv) | [Other main lines](f1r-lines/locations.tsv) | 62 | 11 | 51 | 15/15 | [1](f1r-lines/1-raw.tsv) · [2](f1r-lines/2-raw.tsv) | [1](f1r-lines/1-read.tsv) · [2](f1r-lines/2-read.tsv) |
| [f1r-margin](f1r-margin/compare.tsv) | [Margin](f1r-margin/locations.tsv) | 59 | 0 | 59 | None available | [1](f1r-margin/1-raw.tsv) · [2](f1r-margin/2-raw.tsv) | [1](f1r-margin/1-read.tsv) · [2](f1r-margin/2-read.tsv) |
| [f3r-5v](f3r-5v/compare.tsv) | [All, scans 007–012](f3r-5v/locations.tsv) | 43 | 7 | 36 | 16/16 | [1](f3r-5v/1-raw.tsv) · [2](f3r-5v/2-raw.tsv) | [1](f3r-5v/1-read.tsv) · [2](f3r-5v/2-read.tsv) |
| [f6r](f6r/compare.tsv) | [All](f6r/locations.tsv) | 65 | 35 | 30 | 12/12 | [1](f6r/1-raw.tsv) · [2](f6r/2-raw.tsv) | [1](f6r/1-read.tsv) · [2](f6r/2-read.tsv) |
| [f6v](f6v/compare.tsv) | [All](f6v/locations.tsv) | 83 | 63 | 20 | 12/14 | [1](f6v/1-raw.tsv) · [2](f6v/2-raw.tsv) | [1](f6v/1-read.tsv) · [2](f6v/2-read.tsv) |
| [f7r-10v](f7r-10v/compare.tsv) | [Priority, scans 015–022](f7r-10v/locations.tsv) | 27 | 14 | 13 | 15/15 | [1](f7r-10v/1-raw.tsv) · [2](f7r-10v/2-raw.tsv) | [1](f7r-10v/1-read.tsv) · [2](f7r-10v/2-read.tsv) |
| [f7-10-rest](f7-10-rest/compare.tsv) | [Remaining on 015, 016, 018, 020, 021](f7-10-rest/locations.tsv) | 50 | 13 | 37 | 12/12 | [1](f7-10-rest/1-raw.tsv) · [2](f7-10-rest/2-raw.tsv) | [1](f7-10-rest/1-read.tsv) · [2](f7-10-rest/2-read.tsv) |
| [f9r-rest](f9r-rest/compare.tsv) | [Remaining on 019](f9r-rest/locations.tsv) | 49 | 33 | 16 | 12/12 | [1](f9r-rest/1-raw.tsv) · [2](f9r-rest/2-raw.tsv) | [1](f9r-rest/1-read.tsv) · [2](f9r-rest/2-read.tsv) |
| [f8r-01](f8r-01/compare.tsv) | [All remaining, segments 1–13](f8r-01/locations.tsv) | 51 | 43 | 8 | 10/11 | [1](f8r-01/1-raw.tsv) · [2](f8r-01/2-raw.tsv) | [1](f8r-01/1-read.tsv) · [2](f8r-01/2-read.tsv) |
| [f8r-14](f8r-14/compare.tsv) | [All remaining, segments 14–26](f8r-14/locations.tsv) | 63 | 50 | 13 | 12/13 | [1](f8r-14/1-raw.tsv) · [2](f8r-14/2-raw.tsv) | [1](f8r-14/1-read.tsv) · [2](f8r-14/2-read.tsv) |
| [f8r-27](f8r-27/compare.tsv) | [All remaining, segments 27–38](f8r-27/locations.tsv) | 71 | 59 | 12 | 13/14 | [1](f8r-27/1-raw.tsv) · [2](f8r-27/2-raw.tsv) | [1](f8r-27/1-read.tsv) · [2](f8r-27/2-read.tsv) |
| [f11r-15r](f11r-15r/compare.tsv) | [All, scans 023–029](f11r-15r/locations.tsv) | 57 | 14 | 43 | 15/15 | [1](f11r-15r/1-raw.tsv) · [2](f11r-15r/2-raw.tsv) | [1](f11r-15r/1-read.tsv) · [2](f11r-15r/2-read.tsv) |
| [f15v-16v](f15v-16v/compare.tsv) | [All, scans 030–032](f15v-16v/locations.tsv) | 71 | 40 | 31 | 14/14 | [1](f15v-16v/1-raw.tsv) · [2](f15v-16v/2-raw.tsv) | [1](f15v-16v/1-read.tsv) · [2](f15v-16v/2-read.tsv) |
| [f17r](f17r/compare.tsv) | [All, including upper margin](f17r/locations.tsv) | 54 | 13 | 41 | 7/8 | [1](f17r/1-raw.tsv) · [2](f17r/2-raw.tsv) | [1](f17r/1-read.tsv) · [2](f17r/2-read.tsv) |
| [f17v](f17v/compare.tsv) | [All](f17v/locations.tsv) | 108 | 88 | 20 | 18/20 | [1](f17v/1-raw.tsv) · [2](f17v/2-raw.tsv) | [1](f17v/1-read.tsv) · [2](f17v/2-read.tsv) |
| [f18r-19r](f18r-19r/compare.tsv) | [All, scans 035–037](f18r-19r/locations.tsv) | 38 | 24 | 14 | 13/13 | [1](f18r-19r/1-raw.tsv) · [2](f18r-19r/2-raw.tsv) | [1](f18r-19r/1-read.tsv) · [2](f18r-19r/2-read.tsv) |
| [f19v-20v](f19v-20v/compare.tsv) | [All, scans 038–040](f19v-20v/locations.tsv) | 85 | 62 | 23 | 18/18 | [1](f19v-20v/1-raw.tsv) · [2](f19v-20v/2-raw.tsv) | [1](f19v-20v/1-read.tsv) · [2](f19v-20v/2-read.tsv) |
| [f21r-21v](f21r-21v/compare.tsv) | [All, scans 041–042](f21r-21v/locations.tsv) | 74 | 57 | 17 | 14/15 | [1](f21r-21v/1-raw.tsv) · [2](f21r-21v/2-raw.tsv) | [1](f21r-21v/1-read.tsv) · [2](f21r-21v/2-read.tsv) |
| [f22r-23v](f22r-23v/compare.tsv) | [All, scans 043–046](f22r-23v/locations.tsv) | 76 | 56 | 20 | 17/17 | [1](f22r-23v/1-raw.tsv) · [2](f22r-23v/2-raw.tsv) | [1](f22r-23v/1-read.tsv) · [2](f22r-23v/2-read.tsv) |
| [f24r-24v](f24r-24v/compare.tsv) | [All, scans 047–048](f24r-24v/locations.tsv) | 94 | 69 | 25 | 17/19 | [1](f24r-24v/1-raw.tsv) · [2](f24r-24v/2-raw.tsv) | [1](f24r-24v/1-read.tsv) · [2](f24r-24v/2-read.tsv) |
| [f25r-26r](f25r-26r/compare.tsv) | [All, scans 049–051](f25r-26r/locations.tsv) | 47 | 29 | 18 | 11/11 | [1](f25r-26r/1-raw.tsv) · [2](f25r-26r/2-raw.tsv) | [1](f25r-26r/1-read.tsv) · [2](f25r-26r/2-read.tsv) |
| [f26v](f26v/compare.tsv) | [All, 052](f26v/locations.tsv) | 122 | 92 | 30 | 24/24 | [1](f26v/1-raw.tsv) · [2](f26v/2-raw.tsv) | [1](f26v/1-read.tsv) · [2](f26v/2-read.tsv) |
| [f27r-28v](f27r-28v/compare.tsv) | [All, 053–056](f27r-28v/locations.tsv) | 63 | 40 | 23 | 14/14 | [1](f27r-28v/1-raw.tsv) · [2](f27r-28v/2-raw.tsv) | [1](f27r-28v/1-read.tsv) · [2](f27r-28v/2-read.tsv) |
| [f29v-30r](f29v-30r/compare.tsv) | [All, 058–059](f29v-30r/locations.tsv) | 89 | 68 | 21 | 16/18 | [1](f29v-30r/1-raw.tsv) · [2](f29v-30r/2-raw.tsv) | [1](f29v-30r/1-read.tsv) · [2](f29v-30r/2-read.tsv) |
| [f30v-31v](f30v-31v/compare.tsv) | [All, 060–062](f30v-31v/locations.tsv) | 86 | 24 | 62 | 18/18 | [1](f30v-31v/1-raw.tsv) · [2](f30v-31v/2-raw.tsv) | [1](f30v-31v/1-read.tsv) · [2](f30v-31v/2-read.tsv) |
| [f32r-34v](f32r-34v/compare.tsv) | [All, 063–068](f32r-34v/locations.tsv) | 68 | 26 | 42 | 14/16 | [1](f32r-34v/1-raw.tsv) · [2](f32r-34v/2-raw.tsv) | [1](f32r-34v/1-read.tsv) · [2](f32r-34v/2-read.tsv) |
| [f35r-37v](f35r-37v/compare.tsv) | [All, 069–071 and 073–074](f35r-37v/locations.tsv) | 110 | 70 | 40 | 20/22 | [1](f35r-37v/1-raw.tsv) · [2](f35r-37v/2-raw.tsv) | [1](f35r-37v/1-read.tsv) · [2](f35r-37v/2-read.tsv) |
| [f38r](f38r/compare.tsv) | [All, 075](f38r/locations.tsv) | 66 | 48 | 18 | 13/13 | [1](f38r/1-raw.tsv) · [2](f38r/2-raw.tsv) | [1](f38r/1-read.tsv) · [2](f38r/2-read.tsv) |
| [f38v-39r](f38v-39r/compare.tsv) | [All, 076–077](f38v-39r/locations.tsv) | 90 | 76 | 14 | 19/19 | [1](f38v-39r/1-raw.tsv) · [2](f38v-39r/2-raw.tsv) | [1](f38v-39r/1-read.tsv) · [2](f38v-39r/2-read.tsv) |
| [f39v](f39v/compare.tsv) | [All, 078](f39v/locations.tsv) | 106 | 86 | 20 | 20/21 | [1](f39v/1-raw.tsv) · [2](f39v/2-raw.tsv) | [1](f39v/1-read.tsv) · [2](f39v/2-read.tsv) |
| [f40v-41r](f40v-41r/compare.tsv) | [080 through 081 segment 13](f40v-41r/locations.tsv) | 106 | 59 | 47 | 21/21 | [1](f40v-41r/1-raw.tsv) · [2](f40v-41r/2-raw.tsv) | [1](f40v-41r/1-read.tsv) · [2](f40v-41r/2-read.tsv) |
| [f41r-14](f41r-14/compare.tsv) | [081 from segment 14](f41r-14/locations.tsv) | 111 | 54 | 57 | 16/22 | [1](f41r-14/1-raw.tsv) · [2](f41r-14/2-raw.tsv) | [1](f41r-14/1-read.tsv) · [2](f41r-14/2-read.tsv) |
| [f41v-45v](f41v-45v/compare.tsv) | [082–090](f41v-45v/locations.tsv) | 80 | 36 | 44 | 15/16 | [1](f41v-45v/1-raw.tsv) · [2](f41v-45v/2-raw.tsv) | [1](f41v-45v/1-read.tsv) · [2](f41v-45v/2-read.tsv) |
| [f46r](f46r/compare.tsv) | [091](f46r/locations.tsv) | 107 | 96 | 11 | 18/21 | [1](f46r/1-raw.tsv) · [2](f46r/2-raw.tsv) | [1](f46r/1-read.tsv) · [2](f46r/2-read.tsv) |
| [f46v](f46v/compare.tsv) | [092](f46v/locations.tsv) | 148 | 125 | 23 | 25/30 | [1](f46v/1-raw.tsv) · [2](f46v/2-raw.tsv) | [1](f46v/1-read.tsv) · [2](f46v/2-read.tsv) |
| [f47r-48r](f47r-48r/compare.tsv) | [093–095](f47r-48r/locations.tsv) | 114 | 92 | 22 | 22/23 | [1](f47r-48r/1-raw.tsv) · [2](f47r-48r/2-raw.tsv) | [1](f47r-48r/1-read.tsv) · [2](f47r-48r/2-read.tsv) |
| [f48v](f48v/compare.tsv) | [096](f48v/locations.tsv) | 138 | 104 | 34 | 21/28 | [1](f48v/1-raw.tsv) · [2](f48v/2-raw.tsv) | [1](f48v/1-read.tsv) · [2](f48v/2-read.tsv) |
| [f49r-50r](f49r-50r/compare.tsv) | [097–099](f49r-50r/locations.tsv) | 64 | 30 | 34 | 11/13 | [1](f49r-50r/1-raw.tsv) · [2](f49r-50r/2-raw.tsv) | [1](f49r-50r/1-read.tsv) · [2](f49r-50r/2-read.tsv) |
| [f50v](f50v/compare.tsv) | [100](f50v/locations.tsv) | 99 | 83 | 16 | 19/20 | [1](f50v/1-raw.tsv) · [2](f50v/2-raw.tsv) | [1](f50v/1-read.tsv) · [2](f50v/2-read.tsv) |
| [f51r-53v](f51r-53v/compare.tsv) | [101–106](f51r-53v/locations.tsv) | 80 | 57 | 23 | 14/17 | [1](f51r-53v/1-raw.tsv) · [2](f51r-53v/2-raw.tsv) | [1](f51r-53v/1-read.tsv) · [2](f51r-53v/2-read.tsv) |
| [f54r-57r](f54r-57r/compare.tsv) | [107–113](f54r-57r/locations.tsv) | 110 | 60 | 50 | 22/24 | [1](f54r-57r/1-raw.tsv) · [2](f54r-57r/2-raw.tsv) | [1](f54r-57r/1-read.tsv) · [2](f54r-57r/2-read.tsv) |
| [f57v](f57v/compare.tsv) | [114](f57v/locations.tsv) | 57 | 44 | 13 | 10/11 | [1](f57v/1-raw.tsv) · [2](f57v/2-raw.tsv) | [1](f57v/1-read.tsv) · [2](f57v/2-read.tsv) |
| [f58r-66v](f58r-66v/compare.tsv) | [115–120](f58r-66v/locations.tsv) | 78 | 27 | 51 | 14/16 | [1](f58r-66v/1-raw.tsv) · [2](f58r-66v/2-raw.tsv) | [1](f58r-66v/1-read.tsv) · [2](f58r-66v/2-read.tsv) |
| [f67r](f67r/compare.tsv) | [121](f67r/locations.tsv) | 93 | 29 | 64 | 16/19 | [1](f67r/1-raw.tsv) · [2](f67r/2-raw.tsv) | [1](f67r/1-read.tsv) · [2](f67r/2-read.tsv) |
| [f67v](f67v/compare.tsv) | [122](f67v/locations.tsv) | 141 | 43 | 98 | 22/28 | [1](f67v/1-raw.tsv) · [2](f67v/2-raw.tsv) | [1](f67v/1-read.tsv) · [2](f67v/2-read.tsv) |
| [f68r-69r](f68r-69r/compare.tsv) | [123–125](f68r-69r/locations.tsv) | 112 | 37 | 75 | 21/23 | [1](f68r-69r/1-raw.tsv) · [2](f68r-69r/2-raw.tsv) | [1](f68r-69r/1-read.tsv) · [2](f68r-69r/2-read.tsv) |
| [f69v-70r](f69v-70r/compare.tsv) | [126](f69v-70r/locations.tsv) | 115 | 47 | 68 | 21/23 | [1](f69v-70r/1-raw.tsv) · [2](f69v-70r/2-raw.tsv) | [1](f69v-70r/1-read.tsv) · [2](f69v-70r/2-read.tsv) |
| [f70v-72r](f70v-72r/compare.tsv) | [127–130](f70v-72r/locations.tsv) | 119 | 24 | 95 | 21/24 | [1](f70v-72r/1-raw.tsv) · [2](f70v-72r/2-raw.tsv) | [1](f70v-72r/1-read.tsv) · [2](f70v-72r/2-read.tsv) |
| [f72v-1](f72v-1/compare.tsv) | [131](f72v-1/locations.tsv) | 204 | 22 | 182 | 27/41 | [1](f72v-1/1-raw.tsv) · [2](f72v-1/2-raw.tsv) | [1](f72v-1/1-read.tsv) · [2](f72v-1/2-read.tsv) |
| [f72v-73v](f72v-73v/compare.tsv) | [132–134](f72v-73v/locations.tsv) | 89 | 13 | 76 | 15/19 | [1](f72v-73v/1-raw.tsv) · [2](f72v-73v/2-raw.tsv) | [1](f72v-73v/1-read.tsv) · [2](f72v-73v/2-read.tsv) |
| [f75r-78r](f75r-78r/compare.tsv) | [135–141](f75r-78r/locations.tsv) | 64 | 40 | 24 | 14/14 | [1](f75r-78r/1-raw.tsv) · [2](f75r-78r/2-raw.tsv) | [1](f75r-78r/1-read.tsv) · [2](f75r-78r/2-read.tsv) |
| [f78v](f78v/compare.tsv) | [142](f78v/locations.tsv) | 52 | 41 | 11 | 9/10 | [1](f78v/1-raw.tsv) · [2](f78v/2-raw.tsv) | [1](f78v/1-read.tsv) · [2](f78v/2-read.tsv) |
| [f79r](f79r/compare.tsv) | [143](f79r/locations.tsv) | 137 | 116 | 21 | 24/27 | [1](f79r/1-raw.tsv) · [2](f79r/2-raw.tsv) | [1](f79r/1-read.tsv) · [2](f79r/2-read.tsv) |
| [f79v-80r](f79v-80r/compare.tsv) | [144–145](f79v-80r/locations.tsv) | 14 | 2 | 12 | 3/3 | [1](f79v-80r/1-raw.tsv) · [2](f79v-80r/2-raw.tsv) | [1](f79v-80r/1-read.tsv) · [2](f79v-80r/2-read.tsv) |
| [f80v](f80v/compare.tsv) | [146](f80v/locations.tsv) | 125 | 100 | 25 | 21/25 | [1](f80v/1-raw.tsv) · [2](f80v/2-raw.tsv) | [1](f80v/1-read.tsv) · [2](f80v/2-read.tsv) |
| [f81r-82v](f81r-82v/compare.tsv) | [147–150](f81r-82v/locations.tsv) | 110 | 76 | 34 | 21/22 | [1](f81r-82v/1-raw.tsv) · [2](f81r-82v/2-raw.tsv) | [1](f81r-82v/1-read.tsv) · [2](f81r-82v/2-read.tsv) |
| [f83r-84v](f83r-84v/compare.tsv) | [151–154](f83r-84v/locations.tsv) | 33 | 5 | 28 | 3/7 | [1](f83r-84v/1-raw.tsv) · [2](f83r-84v/2-raw.tsv) | [1](f83r-84v/1-read.tsv) · [2](f83r-84v/2-read.tsv) |
| [f85r](f85r/compare.tsv) | [155](f85r/locations.tsv) | 157 | 118 | 39 | 27/31 | [1](f85r/1-raw.tsv) · [2](f85r/2-raw.tsv) | [1](f85r/1-read.tsv) · [2](f85r/2-read.tsv) |
| [f85r-86v](f85r-86v/compare.tsv) | [156–157](f85r-86v/locations.tsv) | 51 | 16 | 35 | 9/10 | [1](f85r-86v/1-raw.tsv) · [2](f85r-86v/2-raw.tsv) | [1](f85r-86v/1-read.tsv) · [2](f85r-86v/2-read.tsv) |
| [f87r-90v](f87r-90v/compare.tsv) | [159–166](f87r-90v/locations.tsv) | 105 | 30 | 75 | 18/20 | [1](f87r-90v/1-raw.tsv) · [2](f87r-90v/2-raw.tsv) | [1](f87r-90v/1-read.tsv) · [2](f87r-90v/2-read.tsv) |
| [f93r-96v](f93r-96v/compare.tsv) | [167–174](f93r-96v/locations.tsv) | 32 | 11 | 21 | 8/8 | [1](f93r-96v/1-raw.tsv) · [2](f93r-96v/2-raw.tsv) | [1](f93r-96v/1-read.tsv) · [2](f93r-96v/2-read.tsv) |
| [f99r-100v](f99r-100v/compare.tsv) | [175–178](f99r-100v/locations.tsv) | 76 | 28 | 48 | 9/15 | [1](f99r-100v/1-raw.tsv) · [2](f99r-100v/2-raw.tsv) | [1](f99r-100v/1-read.tsv) · [2](f99r-100v/2-read.tsv) |
| [f101v](f101v/compare.tsv) | [179–180](f101v/locations.tsv) | 127 | 21 | 106 | 20/26 | [1](f101v/1-raw.tsv) · [2](f101v/2-raw.tsv) | [1](f101v/1-read.tsv) · [2](f101v/2-read.tsv) |
| [f102v](f102v/compare.tsv) | [181–182](f102v/locations.tsv) | 48 | 22 | 26 | 9/9 | [1](f102v/1-raw.tsv) · [2](f102v/2-raw.tsv) | [1](f102v/1-read.tsv) · [2](f102v/2-read.tsv) |
| [f103r-104v](f103r-104v/compare.tsv) | [183–186](f103r-104v/locations.tsv) | 102 | 29 | 73 | 16/20 | [1](f103r-104v/1-raw.tsv) · [2](f103r-104v/2-raw.tsv) | [1](f103r-104v/1-read.tsv) · [2](f103r-104v/2-read.tsv) |
| [f105r-108v](f105r-108v/compare.tsv) | [187–194](f105r-108v/locations.tsv) | 92 | 48 | 44 | 19/20 | [1](f105r-108v/1-raw.tsv) · [2](f105r-108v/2-raw.tsv) | [1](f105r-108v/1-read.tsv) · [2](f105r-108v/2-read.tsv) |
| [f111r-111v](f111r-111v/compare.tsv) | [195–196](f111r-111v/locations.tsv) | 31 | 15 | 16 | 6/6 | [1](f111r-111v/1-raw.tsv) · [2](f111r-111v/2-raw.tsv) | [1](f111r-111v/1-read.tsv) · [2](f111r-111v/2-read.tsv) |
| [f112r-1](f112r-1/compare.tsv) | [197](f112r-1/locations.tsv) | 121 | 102 | 19 | 21/24 | [1](f112r-1/1-raw.tsv) · [2](f112r-1/2-raw.tsv) | [1](f112r-1/1-read.tsv) · [2](f112r-1/2-read.tsv) |
| [f112r-2](f112r-2/compare.tsv) | [197](f112r-2/locations.tsv) | 141 | 134 | 7 | 20/28 | [1](f112r-2/1-raw.tsv) · [2](f112r-2/2-raw.tsv) | [1](f112r-2/1-read.tsv) · [2](f112r-2/2-read.tsv) |
| [f112r-3](f112r-3/compare.tsv) | [197](f112r-3/locations.tsv) | 133 | 117 | 16 | 22/27 | [1](f112r-3/1-raw.tsv) · [2](f112r-3/2-raw.tsv) | [1](f112r-3/1-read.tsv) · [2](f112r-3/2-read.tsv) |
| [f112v](f112v/compare.tsv) | [198](f112v/locations.tsv) | 137 | 122 | 15 | 23/27 | [1](f112v/1-raw.tsv) · [2](f112v/2-raw.tsv) | [1](f112v/1-read.tsv) · [2](f112v/2-read.tsv) |
| [f113r-113v](f113r-113v/compare.tsv) | [199–200](f113r-113v/locations.tsv) | 117 | 96 | 21 | 20/23 | [1](f113r-113v/1-raw.tsv) · [2](f113r-113v/2-raw.tsv) | [1](f113r-113v/1-read.tsv) · [2](f113r-113v/2-read.tsv) |
| [f114r-1](f114r-1/compare.tsv) | [201](f114r-1/locations.tsv) | 119 | 109 | 10 | 21/24 | [1](f114r-1/1-raw.tsv) · [2](f114r-1/2-raw.tsv) | [1](f114r-1/1-read.tsv) · [2](f114r-1/2-read.tsv) |
| [f114r-2](f114r-2/compare.tsv) | [201](f114r-2/locations.tsv) | 143 | 127 | 16 | 24/29 | [1](f114r-2/1-raw.tsv) · [2](f114r-2/2-raw.tsv) | [1](f114r-2/1-read.tsv) · [2](f114r-2/2-read.tsv) |
| [f115r-115v](f115r-115v/compare.tsv) | [203–204](f115r-115v/locations.tsv) | 122 | 104 | 18 | 21/25 | [1](f115r-115v/1-raw.tsv) · [2](f115r-115v/2-raw.tsv) | [1](f115r-115v/1-read.tsv) · [2](f115r-115v/2-read.tsv) |
| [f116r-116v](f116r-116v/compare.tsv) | [205–206](f116r-116v/locations.tsv) | 114 | 74 | 40 | 19/23 | [1](f116r-116v/1-raw.tsv) · [2](f116r-116v/2-raw.tsv) | [1](f116r-116v/1-read.tsv) · [2](f116r-116v/2-read.tsv) |
| [Ring 1](ring-1/compare.tsv) | [All, 158 view 1](ring-1/locations.tsv) | 47 | 19 | 28 | 7/9 | [1](ring-1/1-raw.tsv) · [2](ring-1/2-raw.tsv) | [1](ring-1/1-read.tsv) · [2](ring-1/2-read.tsv) |
| [Ring 2](ring-2/compare.tsv) | [All, 158 view 2](ring-2/locations.tsv) | 40 | 16 | 24 | 6/8 | [1](ring-2/1-raw.tsv) · [2](ring-2/2-raw.tsv) | [1](ring-2/1-read.tsv) · [2](ring-2/2-read.tsv) |
| [Ring 3](ring-3/compare.tsv) | [All, 158 view 3](ring-3/locations.tsv) | 63 | 30 | 33 | 11/13 | [1](ring-3/1-raw.tsv) · [2](ring-3/2-raw.tsv) | [1](ring-3/1-read.tsv) · [2](ring-3/2-read.tsv) |
| [Ring 4](ring-4/compare.tsv) | [All, 158 view 4](ring-4/locations.tsv) | 33 | 19 | 14 | 5/7 | [1](ring-4/1-raw.tsv) · [2](ring-4/2-raw.tsv) | [1](ring-4/1-read.tsv) · [2](ring-4/2-read.tsv) |
| [Ring 5](ring-5/compare.tsv) | [All, 158 view 5](ring-5/locations.tsv) | 50 | 28 | 22 | 10/10 | [1](ring-5/1-raw.tsv) · [2](ring-5/2-raw.tsv) | [1](ring-5/1-read.tsv) · [2](ring-5/2-read.tsv) |
| [Ring 6](ring-6/compare.tsv) | [All, 158 view 6](ring-6/locations.tsv) | 30 | 23 | 7 | 6/6 | [1](ring-6/1-raw.tsv) · [2](ring-6/2-raw.tsv) | [1](ring-6/1-read.tsv) · [2](ring-6/2-read.tsv) |
| [Ring 7](ring-7/compare.tsv) | [All, 158 view 7](ring-7/locations.tsv) | 33 | 28 | 5 | 7/7 | [1](ring-7/1-raw.tsv) · [2](ring-7/2-raw.tsv) | [1](ring-7/1-read.tsv) · [2](ring-7/2-read.tsv) |
| [Ring 8](ring-8/compare.tsv) | [All, 158 view 8](ring-8/locations.tsv) | 22 | 20 | 2 | 4/4 | [1](ring-8/1-raw.tsv) · [2](ring-8/2-raw.tsv) | [1](ring-8/1-read.tsv) · [2](ring-8/2-read.tsv) |
| [Ring 9](ring-9/compare.tsv) | [All, 158 view 9](ring-9/locations.tsv) | 47 | 28 | 19 | 6/9 | [1](ring-9/1-raw.tsv) · [2](ring-9/2-raw.tsv) | [1](ring-9/1-read.tsv) · [2](ring-9/2-read.tsv) |

No question marks remained on scan 028 when the f11r–f15r packet was made. One reader of the f1r margin also inspected a contrast-adjusted view of the same colour scan during the description stage. Group comparison and editorial checks used ordinary colour. The margin had no previously classified neighbours in the selected runs. One reader on scans 132–141 also checked contrast-enhanced copies for faint strokes. The editorial decisions used the unmodified colour photographs. The first-pass list and the harder lines were selected differently, so the publication rates are not estimates for the whole manuscript.

| Original reader comparison | Locations | Published | Kept open |
| --- | ---: | ---: | ---: |
| Firm agreement | 2,785 | 2,772 | 13 |
| Agreement with reservations | 2,713 | 1,371 | 1,342 |
| Different readings or divisions | 890 | 133 | 757 |
| Both open | 790 | 35 | 755 |

Within each packet both readers used the same guide in the second stage. Both reached the earlier label on 1,302 of 1,476 controls in completed packets when reservations were ignored. This tests consistency with the guide and the previous edition. It cannot measure true transcription accuracy.

**Controls to revisit.** All 174 differences remain in the comparison files with their prior labels.

- On f1r at 642 the lower part is too worn for either reader to verify G75. On f6v at 14013002 one reader proposed G87 tentatively and the other withheld a label. At 14021002 both proposed a possible G2 spanning the next cup, where the index assigns G296 to each. Compare the similarly faint bridge over 14017001 and 14017002.
- On f8r the readers differed on the top join of 17012008, G57 versus G296 + G8. At 17024004 both proposed G2 where G5 had been recorded. The line above the bar belongs to a much wider structure at 17024001. At 17031005 both proposed G9a where the index records G63. The outer line appears to rise from the base, favouring G9a.
- On f17r at 33006001 both suspected a faint G75 tail below the G87 box. On f17v at 34006004 and 34014009 both saw G87 where the index records G57. The small triangular enclosures have no obvious projecting leg. In the [separate test of 48 assigned neighbours](controls/feet/README.md) both readers also proposed G87 for three of 16 earlier G57, and retained all 16 earlier G87. This separate sample is excluded from all packet counts.
- At 42007024 both readers recorded an open tip. G9a is more specific than the earlier G9. The table counts a difference. In this case both agreed on the parent group. On f24r at 47009017 the lower gap leaves G57 and G87 in play. At 47018004 both saw a possible ring at an earlier G57. The outline meets a tall loop from below.

- At 58001015 the readers included G57 with G54. This pocket already has number 58001014. At 59002030 both readers gave a tentative G5 for an earlier G2 because of a detached mark indexed separately as 59002029. The two controls retain their original labels.

- At 63008004 the readers proposed G87 and G57 tentatively. At 67002024 one reader withheld a label and the other suggested G57. The book retains the earlier control labels.

- At 70009016 both readers gave a tentative open tip for an existing G9. At 73006022 one proposed G75. The low curl with a long right tail is already 73006023. The G54 crossing and its lower-left diagonal lie immediately to the left. Both controls keep their earlier labels.

- At [78012003](../index.html#78), x863–892 y2829–2849, both readers saw a low triangular G87. The existing G57 would need a distinct right leg. The short extension meets the diagonal of 78012004. I favour G87, but kept the control unchanged for comparison with the [other disputed feet](controls/feet/README.md).

- On [f41r](../index.html#81) the readers disagreed with the old key on six controls. The broad context at 81014021 includes a tall pair and an oval. At 81015006 and 81020012 both included two cups where each has a number. The first is a weak candidate for a bridge, the second has a gap. At 81016012 the descending stroke meets a dark head below. At 81017010 the question is whether a right leg belongs to a small pocket. At 81019018 both readers favoured G9 over G63. The base is faint and the number of short strokes to its left is unclear.
- On [f43r](../index.html#85), 85006010 spans G64 and G75. The G64 is already 85006009. On [f46r](../index.html#91), 91004043 has a weak upper link between a cup and a slant. The G4 box at 91004047 runs into another low cup at 91004048. Both readers favoured G75 at 91009015, where the long right edge approaches the lower line. The key has G57. The controls retain the original divisions.
- [f46v](f46v/compare.tsv) has two uncertain bars, 92004015 and 92006011. Both readers favoured G57 on the open lower rim at 92005019. At 92008023 a pale low line could close a single oval. The pocket beside 92011003 is already 92011002. At [95006002](f47r-48r/compare.tsv) the faint left diagonal and right spur favour the existing G54.
- On [f48v](f48v/compare.tsv) the clearest challenge is the bar over 96004003 and 96004004. The readers saw one G2 where two G296 are indexed. Their G64 at 96006005 would require the first hook at 96006006. At 96008008, 96010021, 96012007, 96014002 and 96020014 a neighbouring outline could account for the differences. The original controls remain as recorded.
- At [97014016](f49r-50r/compare.tsv) neither the entire low bar nor its right cup can be traced through the posts. At 98022006, [100006017](f50v/compare.tsv) and [101013011](f51r-53v/compare.tsv) the neighbouring cup or oval has its own number. At 103003003 the lower end fades beside the row below. At 105001002 the right tip bends inward. At [110021006 and 113006036](f54r-57r/compare.tsv) the trouble is a stained upper link and a possible faint descent respectively.
- At [114055004](f57v/compare.tsv) the pale connection leaves G54, G63 and G64 in play. At 120012035 both readers proposed G57 where a fading descent could support the existing G75. At [121019003](f67r/compare.tsv) and 121027001 check the loop and the hook to the left of the target. At 121069005 the square upper opening and splayed legs lack a clear lower lobe for G64.
- At [122003005 and 122006009](f67v/compare.tsv) the closure of the oval is uncertain. At 122021007 the old G8 is part of 122021008, and the next cup at 122025010 is already 122025011. Both readers preferred G63 at 122031006 and G54 at 122043005. I agree. The first has a raised return on a broad foot. The second has a small spur and a diagonal falling left. I also favour G54 at [126073005](f69v-70r/compare.tsv) for the same reason. These control disagreements remain recorded against the original key.
- At 123096003 neither reader found a clear leg for the old G57. At 123102005 both preferred G64 to G799 and the long descent is hard to trace. At 126112008 the faint right edge is consistent with the earlier G75. At [128003015](f70v-72r/compare.tsv) the tail reaches a circular rule. At 130093007 the location is centred on two lobes while the arch lies nearer 130093008. Check the positions of all three boxes from 130093006 before changing the sequence. At 130201003 the leg fades near the next raised hook.
- At [131011004](f72v-1/compare.tsv) the short curl has no clear long tail. Both readers favoured G57 over G75. A faint bar at 131011005 leaves the lower cups of the earlier G4 in doubt. Neither could classify the old cup at 131011011. At 131028005 the left curve already has number 131028004. At 131032001 a thin link leads to 131032002. At 131081002 the connection to 131081003 is too faint to settle whose foot it is. At 131083001 the low cup runs into a tall pair but the link to 131083003 is unclear. Keep all 14 differences on this scan available for a fresh comparison.
- At [132006010](f72v-73v/compare.tsv) the slant lies among low curls and a descent. At 132008001 a lower opening complicates the choice of G64 or G63. At 132051001 both preferred G75 to G87. A lower edge appears to continue below the row. At 133035003 most of the tall pair belongs to 133035002.
- At [142004033](f78v/compare.tsv) and [143010031](f79r/compare.tsv) the preceding shape has its own number. At 143018030 both readers separated G296 and G8 where the key has G57. The gap at the top favours two parts. At 143043023 the lower stroke belongs to the new G799. The comparison preserves its former G75.
- At [146002002](f80v/compare.tsv) the lower ends touch. A top gap leaves G5 in doubt. At 146026027 the low wedge meets the start of the next descent. At 146034005 and 146035017 an adjacent G5 or G87 already has a number. At [147014024](f81r-82v/compare.tsv) both readers suggested G57. The heavy right side stops level with the base before the gap, favouring the earlier G87.
- On [f83r](f83r-84v/compare.tsv) neither reader could verify a long descent for G75 at 151028020. The short arch favours G57. At 153015010 and 154011004 the long right edge passes the foot of the neighbouring sign. At 153022010 a low ring is possible without a separate right leg.
- On [f85r](f85r/compare.tsv) the long descent at 155007050 lies between a G64 and a crossed foot. At 155010019, 155014013 and 155030032 the preceding outline has its own number. At [156057025](f85r-86v/compare.tsv) the raised hook lies closer to 156057024 and the ring is faint.
- On [f87r–90v](f87r-90v/compare.tsv), 162021031 has a small opening to the right. I cannot follow a top bar to the slant. At 166024006 the preceding cup already has number 166024005. The oval fits G87 and the hooked angular foot to its right belongs to 166024007. Both readers matched all the [f93r–96v controls](f93r-96v/compare.tsv).
- On [f99r–100v](f99r-100v/compare.tsv) the foot at 176033003 bends but has no clear rightward spur. Red paint obscures 176101005 and 176102003. At 178001901 I agree with both readers on G2. The upright at 178001001 accounts for the raised line in the original G5. At 178013047 and 178015059 a faint tail leaves G57 plausible beside G75. The earlier keys remain in the comparison.
- On [f101v](f101v/compare.tsv) the second reader initially followed the row above for five locations. The [separate recheck](f101v/2-recheck.tsv) gives G2 at 179003002 and G63 at 179003005, agreeing with the other reader and the earlier key. The original comparison still counts both differences. At 179004004 a raised mark may be ink from above. At 179004005 the right edge is hard to separate from the pocket. At 180113003 both readers preferred an open bend against red paint to G87. At 180115003 the short curve is faint. Both readers matched all nine [f102v controls](f102v/compare.tsv).
- On [f103r](f103r-104v/compare.tsv) the cup beside 183005050 has number 183005049. The raised hook to the right of 183010048 may stop short of the old G8. At 183013048 both readers proposed G5. A pale gap at the left of the bar keeps the relation to 183013049 uncertain. Both preferred G87 at 183026035. A gap at the top leaves the earlier G296 possible. Compare 186006056, 186024003 and 186031015.
- At [192045002](f105r-108v/compare.tsv) there is a small gap below the curl. A longer edge could support G75, but the fall stops too soon to be sure. Both readers matched all six [f111 controls](f111r-111v/compare.tsv).
- At 197003028, 197039024 and 198014004 the return rises from the far rim of a thick scoop. I agree with the readers on G9a over the original G63. For 197004005, 197007021, 197022023, 197025003, 197032042 and 198020018 check the nearby cups or loop first. Each has a separate number. The second reader refined 197002018 from G54 to G8 + G54 and 197023020 from G63 to G8 + G63 when checking the box edges. The comparisons use their final labels. The slant before 197023020 already belongs to 197023019.
- At [197022016](f112r-2/compare.tsv) the pocket and low slant may be separate. At 197030030 a weak top link could join two cups. At 197037023 and [197039008](f112r-3/compare.tsv) the cups meet low, without a shared top. Both readers also saw three cups where 197046024 has only one G2. At 197031019 and 197040040 I favour their G87. At 197036019 a short projecting right corner leaves G57 possible. At 197043026 the rim is open at the top.
- On [f112v](f112v/compare.tsv) the pocket of the old G57 at 198033044 also lies in the G75 at 198033045. I suspect they index the same ink. At 198040015 the left cup runs into a closed ring. The original control labels remain available in the comparisons.
- On [f113r](f113r-113v/compare.tsv) the short low ring at 199008005 lies between two high hooks. At 199010006 and 199037024 check the thin descent before choosing the pocket on its left. On [f114r](f114r-1/compare.tsv) both readers separated the two cups of 201002027. A shared top bar is doubtful. At 201008055 they correctly followed the bar to the crossing. At 201009020 check the pointed lower pocket with 201009021.
- In the [second part of f114r](f114r-2/compare.tsv), I agree with the readers that the oval at 201025044 has no clear right leg. The old G57 is doubtful. At 201027030 they both followed the G64 to the left of the G75 tail. At 201030022 and 201034020 the discrepancy concerns the assignment of a neighbouring stroke. Ink 201041046 looks like a blot. On [f115v](f115r-115v/compare.tsv), the low cups at 204011016 and 204011017 look linked. The register gives separate G296. The other disagreements at 204001033, 204036003 and 204038006 concern small neighbouring loops.
- At [205007031 and 205031007](f116r-116v/compare.tsv) both readers proposed G9a for earlier G63. Both have a scoop rising at its outer edge and lack a distinct projecting foot. I favour G9a. The crease at 205034041 makes the number of short strokes uncertain. The oval beside 205036041 already has number 205036042. The four earlier labels remain available as controls.
- On the foldout both readers matched 62 of 73 controls, ignoring reservations. They differed from the earlier key on the hook or pocket at 158012021, 158031005, 158049009, 158063002 and 158209007, and on the foot at 158210009. At 158007003, 158025005, 158078012, 158082012 and 158214011 only one reader matched the earlier key. The controls retain the original labels. The frozen lists locate each on the original scan.

On [f34v](../index.html#68), 68004025 at x1706–1802 y660–705 now displays three G8 slants followed by G9a. The G9a filter selects just the fourth outline. All four keep the original ink number. This division records the visible parts and leaves the number of letters open.

## The final 615 questions on f113r–f116v

The last five lists cover 615 questions and 124 controls. I accepted 510 outline readings. Six more locations went into the [separate inventory](scope/README.md#the-opening-on-f116v). The other 99 have assessments and still show question marks. The first 24 lines of f114r and the rest of that leaf had separate lists. The earlier reading of f114v already covered the full page.

On [f113r](../index.html#199), a hole interrupts the high bar at 199013001. Its right eye sits against the foot of the marked pair above. The box at 199012003 repeats this eye. On [f113v](../index.html#200), both readers described the long stem of 200015038 without choosing a group. The [upright foot on f77r](controls/descents/README.md#an-open-hook-on-f113v) supports G63a.

On [f114r](../index.html#201), look up 201024024 at x1146–1234 y1622–1699. The post passes through the lower bar with a closed left foot and open right cup. The left foot, high post and low pair used to have three numbers. Search for any of the three from 201024023 through 201024025 to find the same G6. At 201008054–056 the projecting toe meets the right cup. Compare 201022050 where an extra intervening cup leaves the division open. Across two rows at 201040023 and 201041020 the long right edge of G75 meets the head of G3. Each has a separate body.

At the end of [f115r line 19](../115r/index.html#20301911) the new reading G799 depends on following a faint curve beyond the old rectangle. Both [readers](f115r-115v/compare.tsv) retained reservations. On [f115v](../index.html#204) two boxes at 204013042–043 describe one G6. At 204037002 the left post is the former G1 at 204037001. The right post reaches the line before the first low cup. The two cups to its right have their own bar under a detached eye. I recorded G3 + G5. At 204038001 the first short strokes meet low. Their upper ends remain separate, as in the row below. I favour three slants between the ring and G9a. The first reader favoured a short arch followed by one slant.

On [f116r](../index.html#205), 205008030 and 205008031 share a fine high link across a three-pixel gap between their original boxes. Each post reaches the baseline. The lower curve on the left touches the head in the next row. At 205013025 both readers identified G3, but the same G3 is already visible at 205014022. This is why agreement alone cannot settle a count.

On [f116v](../index.html#206), the main-script shapes before the separate cursive writing remain available. At 206904002 a hairline rises from the side of a short angled foot. It fades before a clear return. A comparison with 206904004 makes G63 plausible, but G8 remains possible. At 206904008 the pale right side descends beyond the adjacent cups. I accepted G75. The traces above the animal could belong to a drawing or marginal note. The [two short rows in the hole](scope/f116v.png) repeat writing on f115v. Only four of those five numbers had questions.

## Comparing 532 locations on f112

The three [f112r](../index.html#197) lists cover 395 questions. Of these 353 gained a reading. On [f112v](../index.html#198), 122 of 137 gained a reading. Together they clear 296 runs. The 57 questions still visible on this leaf include 197001040–041, the two diffuse spots before the folio number. Both are level with the writing but neither has a clear contour.

At 197002018 a free slant stands between the leg of 197002017 and a crossed loop. Its diagonal goes below the slant. Enter G8 + G54. At 197016036 the eye over a deep upright has an arm towards the slant inside 197016035. The older G13 already includes the area of that eye. Counting a further G799 could duplicate it. I kept it open. At 197029007 the short raised curve above the bar reaches the longer tail of 197028009. A bare pair remains possible if the whole curve belongs to that tail.

At 197022037 and 197025035 the bar between low cups crosses **two** full shafts. Count one G4 in each case. The right end had an earlier number in each. At 197044037 the first cup is separate. The other two share a bar that includes 197044038. Compare 197045036–037, one shared pair, with the two separate cups at 197045038.

On f112v, 198014006–007 cover a pocket and its short right leg. A second slant to the right of that leg belongs to the high eye and tail at 198014008. At 198024036 the old rectangle caught the tail of 198023041 from above. Its display now covers just the paired cups at x2152–2210 y1732–1756. At 198032022 a single full shaft crosses the low bar. This supports G6. At 198032050 the neighbouring cup and separate pocket with a descent leave the crossing open.

## Starred pages from f103r to f111v

Of 225 questions on scans 183–196, 92 received readings, clearing 68 runs. Another 12 were set aside. The [star points at the edge of f106v](scope/README.md#star-points-behind-f106v) and the [two views through f107](scope/README.md#both-sides-of-the-opening-on-f107) account for eleven. The twelfth is the eye of 193042008 also picked up as 193041006 one row higher. In contrast, the curl at 191012001 has its own outline above 191013001. A short descent into the tall stem leaves G75 in doubt.

The dark comma on [f103v](../index.html#184) at 184959001, x2610–2628 y3030–3070, corresponds to a pale curved slit in reverse at x158–177 y3101–3140 on [f103r](../index.html#183). A small hole beside the binding is likely. At 183003051–052 a thin horizontal line joins the two low feet despite the stain. I entered one G2. On f105r at 187001001 a long rail with repeated hooks and dots steps down through further pairs of loops. A single G7 would lose the tiers over 187001002–005. It remains open.

At 184024022 the pointed scoop rises at its outer edge and the return has a free tip. At 184024026 both readers described a small eye but selected G9a. The tip meets the **upper rim** and the bottom bowl stays open. I entered G9b as at 64016003. At [190039008](../index.html#190) the tip appears to meet the **foot** instead. The last separate slant has number 190039007. At 189044014 the closure is too faint to tag. Its new reading keeps the low pocket, two intervening slants and G9 separately. Grouping by G9 allows these sequences to be compared without deciding what the tip signifies.

On f106v at 190030019 the small hook ends in a cupped foot. A much larger sweep runs from its crown to the angled foot at 190030022. Both have their own junctions despite the overlapping boxes. At 191027048 the high sweep over a low pair belongs to 191027049. At [194015030](controls/descents/README.md#a-later-example-on-f108v) a nearly vertical stroke extends well below the adjacent arch and reaches the eye on the line beneath. I used G63a.

On [f111v](../index.html#196), compare 196008047, 196016048 and 196021049. Each has a visible link to the slant on its left. Count the slant once within G799. At 196016048 the bar spans the one pixel between the earlier boxes. Both readers also suggested G799 at 196009056 and 196033028. I kept those two open. The first has a gap before the slant and the second has a gap at the upright. A nearby stroke on a different row also reaches the first eye. See the [earlier comparison on f46r](controls/eyes/README.md).

## The folds and painted jars on f101v–102v

Across scans 179–182, 43 of 175 locations gained readings. They clear ten runs. At [179003001](../index.html#179) both readers now favour G75. I can follow the lower sweep, but the join to the arch is too pale to publish. At 179007033 two lobes meet at a waist. The further loop below completes the upper link of 179008039. This accounts for a G64 touching a G3.

At the right fold, the low pocket and long fall at 179954001 are still legible. The adjacent dash at 179954002 is too upright for a confident G8. The three traces at 179956001–003 may form one flourish. On [the next spread](../index.html#180), 180961001 follows a root outline. At 180120001 the hook and short angled foot are distinct from a black pinhole to their left. At 180118008 the descent from a low pocket reaches the separate loop at 180119008. Whether that loop has a tail of its own remains unclear.

The [unusually long link](links.md) at 180034001 has a chain of small arches above the writing. Its two stems end in different barred pairs at 180034002 and 180034006. An oval, a crossed loop and two joined lobes already have numbers between them. The placement of the span in a linear reading remains open.

At [181013043–044](../index.html#181), x2480–2511 y2723–2759, both readers suggested G8 in both boxes. A single dark slant straddles the boundary at x2495. There is a paler leg beside the preceding cup and a worn raised arc to the right. I counted just the central G8 and left 181013042 and 181013045 open. The flecks at 181107003 and 181114003 remain uncertain. On [the next panel](../index.html#182) the colour of the red patches at 182959001–002 also occurs on the jar. No independent outline is clear.

## From f87r to the f100v and f101r spread

Of 213 locations on scans 159–178, 69 received readings, clearing 51 runs. Compare the [wide returns on f90r and f100v](links.md#what-repeats-under-the-wide-returns). The two lower bars flank a similar stack and bend, but the high returns differ. At 165001001 the earlier index puts the whole construction under one number, G23. At 178001001 the low forms have four numbers of their own. Compare the actual positions before looking for repetitions. The single upright, two filled turns and long lower sweep distinguish G25 at 178016027.

At [159953001–002](../index.html#159) two long reddish strokes over green wash below the writing stay outside the main text. At 173012001 both edges of a green point continue into the plant. At 176010004–005 a doubled contour reaching 176012004 could belong to the root. The grey cluster 177902001–003 stands apart in the margin. At 178019001 brown on a flower tip could still be writing. The line behind the red paint at 175115002 supports G7. At 175124002–003 a bar is too hard to trace.

At [162027024](../index.html#162), x4303–4345 y2261–2320, the upright foot and side arm might indicate G63a but the return fades. At 162046042 the long edge of G75 passes outside G63 on the next line at 162047044. At 162047066 green wash makes it hard to separate the mark from G87 at 162047065. At 175002013 the hook reaches G4 below at 175003011. This does not establish a long foot. G64 at 177007019 touches G1 at 177006018 above. The raised hook of G63 at 178013098 also contacts the line above.

Compare the small left-facing curves at 163002005, 163007030 and 178001036 with the possible closed G87 at 165007003. The angular return after a third slant at 164005036 and the more rounded point at 164005038 both open to the left. At [169008002](../index.html#169) both readers found G10 from the projecting cap and spreading legs using the alternate guide. At 174001025 both proposed G7. A cup on each side of the post leaves a possible crossing if a bar connects them. I kept it open.

## Comparing the last leaves before the nine rings

Of 241 locations across scans 151–157, 139 received readings. Two more are repeated boxes on [f85r](scope/README.md#the-opening-on-f82r). At 153015006 on [f84r](../index.html#153), both readers chose G3 tentatively. The [wider examples](comparisons.md) show how both stems step sideways as at 48001036, supporting G21. The paired openings at 153011014 and 153011015 share a wall. Two G87 record the two openings. A single divided oval remains possible.

At 154010041 the high eye has a fine arm to the slant at 154010040. Count one G799. The low arch to its left is already 154010039. Compare 155011054 with its own short spur clear of the separate slant at 155011053. Both readers also chose G799 at 155024043. I left that one open because the tip barely passes the nearby slant.

At [155019013–014](../index.html#155), x737–807 y1654–1726, the single upright continues faintly from a high return through the bar of a lower pair. This supports one G6. If the pale connection proves to be a gap, G7 above a separate G2 remains possible. At 155009042 the lower cup reaches only the first of two shafts, giving G296 + G3. At 155031042 use only the right part of the old rectangle for G75. The taller stroke to its left may finish the damaged 155031041.

At [156026031](../index.html#156) both readers left a small reversed curl open. The thick tips face left as in G15 at 102004001. The previous G15 at 156055009 opens the other way and remains unresolved. The short bars across the circular writing at 156098001, 156099001 and 156100001 stay under diagram features. At [157046010](../index.html#157) the pocket lies inside the long curl at 157046011. One G75 accounts for both. At 157018036 a gap beside the preceding cup leaves G64 uncertain despite agreement between readers.

## Separating the rows on f80v–f82v

Of 235 questions, 176 gained readings, five repeat other ink and 54 stay open. The [hole beside the blue star](scope/README.md#the-opening-on-f82r) shows two rows on f83r. The upper head at 147025011 on [f81r](../index.html#147) is already counted lower down at 147026012. Both readers saw G3 at 147025011. Their agreement about the shape cannot decide whether to count it twice.

On [f80v](../index.html#146) check the width of the raised arms on G7 at 146007001, 146019001 and 146030001. The boxes span smaller signs below the arms. The intervening parchment and separate feet favour keeping the smaller signs. A thin link at 146033042 is too weak to join the slant to the eye as G799. At 146042030 the tail reaches 146043025 at x2090. One reader proposed 146043014, which lies far to the left at x1544.

On [f81v](../index.html#148), 148017004 and 148017005 share a pale bar and have no raised mark above. I counted one G2. At 148023016–017 the solid first foot and first cup share a bar with a raised mark touched by a tail from above. The last cup has its own upper edge. The new division is G5 + G296. The fold across 148011030–033 removes enough ink to leave both joins open. At 148026001 the upright and fleck are insufficient even for a tentative outline.

## Crowded rows on f78v–f80r

Of 203 questions, 159 received a reading. The parts matter when comparing repeats. On [f78v](../index.html#142) at x1165–1205 y1426–1466 the low cup at 142019004 meets the upright of the high eye at 142019005. Both readers saw G64. The book counts one G64 and accepts either number. On [f79r](../index.html#143) the cup at 143004015 completes a similar form in 143004016. An independent dark curl follows it, giving G64 + G63. At 143024027–028 both readers again saw G64, but gaps at both ends of the low cup leave the division in doubt. I kept 143024028 open.

At 143043022–023, x1528–1573 y2986–3060, a short solid slant and a long trailing curve meet at the waist of a raised eye. There is no separate low pocket to support a further G75. Compare 145035037 on [f80r](../index.html#145), where the lower strokes survive but there is no clear eye above. That remains open. Check the line below a supposed G54 as well. At 142023003 and 142027003 the contact with tall loops beneath leaves its diagonal uncertain. At 143022032 the diagonal is visible above the contact.

## Faint folds and unusual feet on f72v–f78r

Only 22 of 204 questions on [the first part of f72v](../index.html#131) received a reading. Both readers gave the same firm answer only at 131015002. They matched the previous group at 27 of 41 controls even allowing reservations. At 131016001 two shafts reach the line through fold shadow, supporting G3. At 131118004 the upper rim of a scoop fades before any clear return. At 131145002 compare the upper branch with G11 at 114023004. The possible turn back leaves G63 in play. This is a poor page from which to estimate how often a given outline occurs.

On [f73v](../index.html#134) the low bar at 134018008 reaches a second cup at 134018009. The next oval has its own rim. The two numbers count as one G2. On the same page the three dark dots in the isolated patch at x2439–2479 y2615–2665 have no clear line to follow. On [f75r](../index.html#135) the two adjoining ovals at 135076018 have separate rims and only the right one has a long tail, giving G87 + G75.

The [long upright comparison](controls/descents/README.md) records why 136006007, 139037033 and 141045017 can be found as G63a within G63. An open lower curve is harder to interpret. Even where the readers favoured G64 at 132015011 and 138036041 I kept the readings open. Compare the cupped foot of G63 at 203027041 with the rounded lower pocket at 135055001.

**A spot among the words.** At [137028049](../index.html#137), x2166–2187 y1758–1783, an isolated dark spot bulges to the right and narrows below. Compare the almost filled oval at 137028033, x1567–1589 y1787–1807, and the open round at 137028037, x1692–1718 y1785–1810, on the same line. A filled text form is plausible. The dark speck on [the reverse](../index.html#138) at x676–692 y1679–1696 is about 80 pixels too high and too far toward the outer edge. The upper corner and lower slit place the opposite area near x765 y1780, uncertain by tens of pixels. There is no obvious matching patch there or on [f75v](../index.html#136) at x465–815 y1630–1960 or [f77r](../index.html#139) at x1900–2250 y1610–1960. This weakens a transfer explanation. The spot could still be a blot, correction or filled sign. It remains an uncertain mark.

## Peaks, frames and writing on f57v–f72r

On [f57v](../index.html#114) the high point at 114017005 is uncapped. The next one at 114017006 carries a crossbar. See x1233–1380 y579–700. This contrast repeats four times in the same band. A curved left leg can also resemble G57 until its inward foot is visible. Two additional readers sorted [36 photographs](controls/forks/README.md) without seeing a key. Both separated the nine plain peaks from the capped forms and the comparison arches. I gave the peak its own provisional code G26 ∧. Of seven G10 on f57v, two have an uncertain connection to the cap. A repeated pair on one ring might belong to a copied sequence. We can now look for it elsewhere without assuming a letter count.

Other distinctions in the [wider key](../README.md#reading-the-display) depend on the ends of the strokes.

- The free rising arm at 114023004 resembles 119074001 on [f66r](../index.html#119). Both are G11. A faint possible fourth arm at 114040003 leaves G19 open. The long low sweep at 114022001 favours G12 over G799. G14 at 114019003 has a point above the lower step. At 114018003 a curled joint connects an upturned bar to a peak in G17, with a possible break below the curl.
- At 114023001 the hood of G16 has a small eye and an oblique spur on the right. At 114044001 there is a second upright with two eyes. G20 records this difference. Its [only dictionary example](../../dictionary/10-review/visual/symbols/key.tsv) is the same ink. Likewise the thick corners and inward points of G18 at 124012045, x877–962 y2034–2110 on [f68v](../index.html#124), lack an independent example. The outline sits between stretches of writing and could be a divider.
- Compare the separate G8 slants in the [earlier test](controls/eyes/README.md) with 121092005–006 and 122021007–008. In both of the latter pairs the slant is the foot of a G799. The book accepts either number and counts one outline. At 121083005 the swelling above the slant lacks a clear eye. On [f69v–f70r](../index.html#126) a fine rising line joins 126090012 and 126090013 at x3287–3323 y1060–1100 as one G57. The gap at 126111003–004 leaves a separate short slant possible.
- At 124010005 both readers suggested G9 using the short guide. The short high turn is as heavy as the low one. Compare [49002001](../index.html#49), [102004001](../index.html#102) and [106013006](../index.html#106). I kept G15 here and the high free return of G9a at 124009015.

![Ends of one stretch of writing and related designs on the circular pages](frames.jpg)

The first row follows one stretch of writing on [f67v](../index.html#122). Each end has two opposed loops with a bend above and below. The second row shows reduced versions of this design. In particular 122044010 and 122045001 stand on either side of the break flagged in the [position check](scope/README.md). Across the outer band 24 designs come in 12 pairs. Their positions and opposed strokes favour frames. The small variations inside them could still carry information.

In the last row compare the part between the blue stripes at 129020002 on [f71r](../index.html#129), x501–622 y1425–1585, with the square around 130175001 on [f72r](../index.html#130), x6153–6227 y1396–1479. Both readers saw a possible G87 at its centre. Each also described the four inward projections. A search for a G87 in a sequence would count a central ornament here, so all five numbers 130171001–130175001 stay under **Diagram feature**. Contrast the last panel, G18. Its empty middle and surrounding writing leave its role less certain. The [plate script](frames.py) uses the recorded angles and unchanged Yale photographs. Run `python3 review/frames.py --write` from the book directory to reproduce it.

On the margins, [119034001–119036003](f58r-66v/compare.tsv) include nine open questions by a reclining figure. The dark linked strokes and gaps differ from those in the main lines. Neither reader could isolate the earlier G8 at 119035005. I kept the nine questions outside the main text and left the existing slant labels in the original index. At [123901001–123903001](f68r-69r/compare.tsv) the three isolated grey forms above the panels are also outside the text. Two small brown flecks below the stars are uncertain marks. These observations locate possible additions without dating them or identifying a language.

## Where the lines touch on f46v–f57r

The seven packets cover 753 questions. The 551 new readings cleared 353 runs. The other 202 have notes. On these leaves a narrow box can sever a join, and a wide one can capture a second line. Compare the original pixels across the two lines before counting another sign.

- On [f46v](../index.html#92), 92002005 and 92002006 at x687–721 y481–524 share one angled foot and a narrow high hook. The link at 92003037 and 92003038, x1869–1903 y486–530, is weaker. I kept one G63 at each pair. The gaps between 95007043 and 95007044 on [f48r](../index.html#95) leave a free slant possible beside the descending eye.
- On [f48r](../index.html#95), 95001024 and 95001025 at x1127–1181 y346–406 have one raised loop on a thin shared bar. One reader marked G5 as tentative. The faint right end reaches the second cup, so I included its old G296 in one G5. At 95006004 the upper trace meets a descent from the previous row and the left end of the bar fades. That case stays open. At [96002017](../index.html#96), x1088–1141 y536–606, a long descending right edge belongs to a small curl. The two shafts under the high link have separate feet. The single number contains G75 and G3.
- On [f49v](../index.html#98) the hook at 98034001, x2199–2255 y2590–2650, branches from the side of the green stem. It remains a diagram feature. Higher up, a fine connection from the left curl to the upper eye unites 98012019 and 98012020 as G799.
- On [f50r](../index.html#99) both readers reported G3 and a possible G1 for 99004020 at x1230–1298 y620–715. Follow the feet down to the lower line and the G3 is already 99005019. Only the triangular head with a fine drop remains on the upper line. The [display rectangle](parts.tsv) at x1268–1298 y620–700 keeps the G1 distinct. On [f50v](../index.html#100) 100003018 supplies the left cup of an existing G4 at 100003019.
- The [wider key](comparisons.md) has G15 for the two low thick ends facing left at [102004001](../index.html#102) and [106013006](../index.html#106). Compare 49002001. The short guide prompted G9a in both cases. At [111001002](../index.html#111) both readers saw the G3 construction. Its two stems end in gaps with several other forms between them. The placement of this [wide link](links.md) remains open.

## Looking beyond the box on f40v–f46r

![Flower, flourish and two isolated strokes in their original orientations](surroundings.png)

The headers give the centre of each crop in original Yale pixels. The [first packet](f40v-41r/locations.tsv), [second packet](f41r-14/locations.tsv) and [following leaves](f41v-45v/locations.tsv) list the individual rectangles.

- On [f41r](../index.html#81), 81902001 through 81904007 at x1205–1378 y352–439 cover 18 small marks in three tiers inside the flower. The bends turn into diagonal scales toward the sides. The bottom ones continue into vertical ribs. They stay under diagram features. Lower down the page, the box at 81018013 lies entirely on the head of 81020011 from the row below. Counting another upright there would duplicate the ink.
- On [f42v](../index.html#84), 84901001–008 follow the turns of one enlarged flourish above the first line. The two thin lines at its left reach the writing, so I left the relation of 84001001 to G3 or G7 open. Compare [f42r](../index.html#83), where a long light stroke reaches the marked pair at 83001002.
- The reddish streak at [86901001 on f43v](../index.html#86), x2541–2580 y3476–3519, has a close mirror image at [87902001 on f44r](../index.html#87), x290–329 y3431–3476. Both have a rounded tip and a broader split end, and stand well below the writing. Transfer across the opening is plausible. Similarity alone cannot determine which was deposited first.
- Two kinds of division matter. On f41r 81008023–024 form one G799. The single box at 81022012 contains a paired bar and a separate cup. On f46r the [extra comparison of 16 high marks and neighbouring feet](controls/eyes/README.md) shows why the contacts at 91006059, 91009055 and 91012038 remain open. It is separate from the packet counts.

## The nine rings on f85v and f86r

[Full foldout](../index.html#158/0) · [Views and coordinates](../rings/README.md) · [Original colour scan](../../../images/158_85v_and_86r_foldout_1006231.tif) · [Yale 1006231](https://collections.library.yale.edu/download/tiff/1006231)

All 365 original questions have been examined. The 211 classified locations add 210 outlines and clear 141 indexed runs of questions. Of the 154 still open, 91 are partly unreadable, nine unreadable, 43 unclassified and 11 uncertain marks. Of the readers’ 365 paired comparisons, 130 were firm agreements, 157 agreed with reservations, 56 differed and 22 were both open. All 130 firm agreements were accepted. The rest were checked against the surrounding inscription and adjacent boxes. The two readers used the same reference sheet only after recording what they saw. This permits comparison of outlines across the rings. It gives no reading order or translation.

- The eight lines at the left of [ring 1](../index.html#158/1) account for 28 of that view’s 47 questions. Their position alone would be a poor reason to exclude them. At 158006003, x845–877 y1614–1641, only flecks survive in the sixth line.
- Follow the cap beyond the point where the legs meet. Compare 158037002 at x4948–4977 y1419–1452 on [ring 2](../index.html#158/2) with 158065005 at x6709–6750 y1335–1369 on [ring 3](../index.html#158/3) and 158019006 at x1756–1788 y2547–2578 on [ring 4](../index.html#158/4). All have a projecting cap and splayed legs, without the left pocket of G57. The pale fork 158105012 on [ring 5](../index.html#158/5), x4034–4080 y4516–4549, has diffuse edges like the paint nearby and an unusually long thin arm. Leave it open.
- At 158098003 on [ring 4](../index.html#158/4), x2082–2106 y4753–4779, a gap at x2094 separates a low cup and short slant. They have one number and two displayed outlines. At 158123003 on [ring 5](../index.html#158/5), x3949–3972 y4404–4423, the dark toe belongs to the single tall shaft of the existing G7 at 158123001. These two numbers produce one outline.
- On [ring 6](../index.html#158/6), x6272–6320 y3729–3769, both readers identified the same foot at 158144002 and 158144003. The only free short slant between the low arch and that foot is 158144004. On [ring 9](../index.html#158/9), x5893–5924 y5364–5407, both proposed a comparable join between 158210009 and 158210010. Here the fine line breaks above the foot. Keep the third slant provisional and the hook open. Count two free slants if the junction is confirmed and three if the hook is separate.
- Keep the division open at 158151020 on [ring 7](../index.html#158/7), x2711–2733 y5975–6011. Two low turns lie within the original box. A G296 reading alone leaves the second unexplained. Compare the clear gap between 158203003 and 158203004 on [ring 8](../index.html#158/8), x5261–5282 y6448–6473.
- On [ring 3](../index.html#158/3), both readers independently placed the upper parts of three short labels on the opposite side from the index. Check 158070003 at x7389–7410 y320–335 using **Turn 180°**. The reversed view also makes the arch and two tall strokes easier to inspect at 158072003. The connection to the hatching remains uncertain. At 158239001 in [ring 9](../index.html#158/9), x5485–5556 y4799–4869, the two initial orientations differed. A half-turn makes a raised eye and possible G799 visible. The left arm is weak.

## Following a stroke beyond its box

On [f38r](../index.html#75) the two initial readers identified a cup in each of 75008004 and 75008005 and suggested a possible bar across both. The [additional readers](controls/bridges/README.md) saw the two cups together without the internal division. Both followed the pale band to the darker corner in [P06](controls/bridges/pairs.png), x1030–1086 y2587–2619. Count one G2. On the same plate P10 shows a narrow gap and P13 leaves a genuine doubt about the join. Keep those readings open. The 18 contact checks are excluded from the control totals.

Look down a row as well as across it. On [f38v](../index.html#76) the parallel diagonals from 76003021 and 76003022 reach 76005021 and 76005022 respectively. The filled upper lobe of 76005021 belongs to a lower curl. The fine stroke above the lobe belongs to the previous row.

On [f39v](../index.html#78), 78002039 at x2094–2117 y482–507 covers the foot of the right post in 78002038. The two legs and the upper return give one G3, with both numbers on the card. Lower on the leaf, 78009015 at x1464–1485 y2665–2692 looks like the eye on the return at 78010018 in the next row. Leave the first location open. There is no secure independent oval to add to that line.

## Marks beside a flower, inside a root and at the edge

![A ring in a line of writing, marks inside a plant and the lower margin of f37r](position.png)

At [71008001](../index.html#71) the ring sits level with writing on either side of the flower and stem. It does not touch the drawing. An isolated G87 is plausible, although the lower rim has a small gap. At [74950001–74950006](../index.html#74) the little curves follow the drawn rim of the root. The pair at 74950003 uses the rim as its only shared top. I keep the six marks as diagram features. A repeated sequence independent of a plant contour would be reason to reconsider.

Both lower panels show the same three flecks at [73903001–73903003](../index.html#73), x1161–1337 y3578–3612. They are isolated in the lower margin. The dark lines on the surface underneath are visible again near the foot of [scan 075](../index.html#75). The book leaves the three flecks as uncertain marks. Compare the [stepped stems of G22](comparisons.md#look-beyond-the-short-key) on f36r before classifying a tall double stem from the number of legs alone.

## Comparing the facing leaves at f31v

![Top margin and gutter on f31v and f32r](facing.png)

The six coloured patches at 62905001–62905006 on [f31v](../index.html#62) sit in an otherwise blank band. The blue streak near x1414 y230 lies opposite a blue petal near x1435 y252 on [f32r](../index.html#63). The darker marks below and to the left also have rough counterparts down and to the right. Transfer from the facing flower is plausible. The lower tan marks match less well. Keep all six as uncertain marks. In the lower panels, look for the left hook 62901001 on the strip visible again on scan 063. The hook 63959002 on the other side of the gutter bends the other way. Its function is open.

Each heading gives the folio and a point in original pixels. The orange bar indicates a 16-pixel span at that point. The right edge of f31v is shown again at the left of f32r. Both photographs are in their original orientation.

![Six open bowls with recorded G87, G296 and G57 examples on the same page](bowls.png)

The first six have a gap between two raised rims. A G296 usually opens to the right, and a G57 has a separate projecting leg. The closest comparison is 62002021, already indexed as G87, which also appears to have a gap at the top. Other G87s nearby close across the top. I would test an open variant of G87 with examples from more pages before merging the six. The [positions](bowls.tsv) give the original rectangles. Run `python3 review/facing.py` from the book directory to check the source files and reproduce both comparisons.

## Follow-up comparisons on f26v through f30r

- The three packets added 274 reviews, 200 readings and 74 open assessments. The number of runs with questions fell by 114. Scan 057 had no outstanding questions.
- Compare [thin bars and detached arches](comparisons.md#which-feet-share-a-bar) before counting the feet. At 52003020 and 52003021 and again at 56008001 and 56008002 two numbers cover one G2. At 52004004 a single number covers two unbridged cups. At 59008009 the high return joins the middle of three cups. The [part rectangles](parts.tsv) preserve the two flanking curves.
- Two firm agreements remained open in these packets. At 52004031 both readers gave G296, but the bar may continue to 52004032. At 52007010 both gave two G296, but the left one may belong with 52007009. The [comparison of bowed descents](comparisons.md#when-a-cup-and-a-long-stroke-might-form-g75) also shows why the proposed G75 at 52008018 remains open.
- At 54901001 a divided circle is surrounded by painted root lobes. Keep it with the diagram. On f28v, 56901001 through 56901005 form a separate small entry by the plant. Their five boxes need not indicate five signs.

## Follow-up comparisons on f18r through f26r

- The six packets added 414 reviews, 297 readings and 117 open assessments. The number of runs with questions fell by 218. For wide G7 forms distinguish [one shaft and a returning arm](arms.md) from [two full shafts](links.md).
- The original readers left three extended forms on f22v open. [Two additional readers](controls/curves/README.md) compared a mixed list of 27 locations without the guide. The same reversal from an upper arm to a right-facing foot occurs on other pages. These are the three G63 decisions in the “Both open” row. The same comparison prompted a [revision](controls/curves/earlier.tsv) at 38006016. Neither rechecks nor controls count as additional targets.
- In the [comparison of boundaries and wider groups](comparisons.md), 40002019 supplies the right foot of an existing crossing. At 47015011 the low cup is already indexed. G21 on f24v and G15 on f25r use examples from outside the short guide.
- A bowed descent appears beside a separate cup on f19v at 38001021, f20v at 40001037 and f21r at 41002033 and 41004026. The top gap leaves both a detached G75 tail and an independent mark possible. A later comparison should look for a continuous bridge and check whether either part already has another number.
- The marginal 39 on f24v at 48901001 and 48901002 sits above the exposed edge of the next sheet. The dot and stroke there resemble 46901001 and 46901002 on f23v. Keep the two surfaces separate before comparing those marks.

## Cases where the box matters

- On f8r the small enclosure in the left of 17002003 already has number 17002002. Only G54 belongs to 17002003. At 17012017 both readers saw G8 + G9a but 17012016 already accounts for the slant. At 17030003 and 17030004 one reader assigned both outlines one position to the left. The [independent recheck](f8r-27/2-recheck.tsv) confirms the G54 and G64 after relocating the same ink. The original comparison still records both disagreements.
- On [f11v](../index.html#24), 24005014 and 24005015 overlap at the waist of a single G64, x1482–1537 y2207–2256. The book displays it once and keeps two copy buttons. At 24008009 the base of a possible G9a is also the right leg of the preceding arch. The division remains open.
- At [f14r](../index.html#27) 27008005, x622–718 y2296–2485, the high right loop and low right post are separate. One long post passes through two raised turns. Neither the G3 proposal nor a sequence of G7 + G3 quite describes the shared post. The existing [G24](../groups.tsv) fits the whole outline. Its [dictionary cover](../../dictionary/10-review/visual/index.json) is this same occurrence, so the label supplies no independent confirmation. Keep its division open.
- On [f16v](../index.html#32), the oval to the left of 32004017 already has number 32004016. Both readers included it again. The same issue arose at 32005014 and its neighbour 32005013. Only the G54 crossing is added at each location. At 32006001 a wide hook drops diagonally into a short foot extending right of the junction. I favour G63, as one reader tentatively proposed. The other left it open. Compare 17034001.
- At 32902001–32902009 the repeated bends follow a pale section of the blue flower. They are preserved as diagram features. The marginal 29 at 32901001–32901002, x2474–2569 y3596–3675, is exposed beneath the next leaf on scan 034 at x2453–2549 y3578–3661. The shape and the crease running up to the 2 match. The [outside list](../outside.csv) already excludes the second view. At the top of f17r, retain the separate small line at 33901001–33901027, including the fading right end.
- On [f17v](../index.html#34), a gap separates 34017007 from the slant 34017006. Compare 34017020 before joining either arc to the foot as G63. At 34017004 only one cup supports the bar with a raised eye. That leaves a modified single cup possible alongside a G5 missing its second foot.

## Examples

![Gaps, upper bars and three distinct reasons for leaving an outline open](examples.png)

| Ink | Folio and original pixels | What decides the reading |
| --- | --- | --- |
| 604 | [f1r](../index.html#3) · x1919–1973 y2555–2584 | Two separate upper arms. The book shows G296 + G296 under the same ID. |
| 595 | [f1r](../index.html#3) · x1513–1560 y2530–2561 | The upper stroke breaks into specks. G2 and two G296 cups remain possible. |
| 10001016 | [f4v](../index.html#10) · x1406–1475 y445–499 | One visible bar over two feet supports G2. |
| 14012006 | [f6v](../index.html#14) · x779–821 y1209–1252 | Dark patches, unreadable joins. |
| 17025009 | [f8r](../index.html#17) · x1634–1658 y2436–2461 | The left bend survives, but the missing right edge matters for G75 versus G87. |
| 19012001 | [f9r](../index.html#19) · x1735–1768 y1014–1057 | The hook and horizontal cup are visible. A fine break could separate them. |

At [f8v](../index.html#18), 18001001 (x486–839 y341–545) was left open despite firm agreement. Both readers saw the two stems and high link of G3. The stems reach two different low bars with other forms between them. The book retains the high link as a separate feature until comparable spans show how to place it in sequence. Compare [the eleven wide links](links.md), including 17024001, before deciding how to place these spans. At 18003018 (x2141–2224 y536–615) and 18011006 (x1800–1883 y785–855) a low cup precedes two close tall shafts. No low bar crosses both as in G4.

**Potential repeats or exposed surfaces.** Compare 16950001 on f7v with the upright below the fold near 18901001 on f8v before treating them as separate examples. The short marks at 19951001 on f9r and 21954001 on f10r appear within openings. It is uncertain which surface bears them. Do not infer missing letters from these traces.

## Ordinary Yale colour originals

The [source register](../../dictionary/10-review/corpus/sources.csv) provides the Yale University Library identifiers, URLs, dates, dimensions and SHA-256 checksums. Exact boxes in each location list use the original TIFF pixels. The [audit](audit.py) checks the source hashes for the completed packets. The plates are derived and can be recreated locally.

| Scan | Local copy | Original | Record |
| --- | --- | --- | --- |
| 003 | [f1r](../../../images/003_1r_1006076.tif) | [Yale 1006076](https://collections.library.yale.edu/download/tiff/1006076) | [Source](../../dictionary/10-review/corpus/sources.csv#L4) |
| 004 | [f1v](../../../images/004_1v_1006077.tif) | [Yale 1006077](https://collections.library.yale.edu/download/tiff/1006077) | [Source](../../dictionary/10-review/corpus/sources.csv#L5) |
| 005 | [f2r](../../../images/005_2r_1006078.tif) | [Yale 1006078](https://collections.library.yale.edu/download/tiff/1006078) | [Source](../../dictionary/10-review/corpus/sources.csv#L6) |
| 006 | [f2v](../../../images/006_2v_1006079.tif) | [Yale 1006079](https://collections.library.yale.edu/download/tiff/1006079) | [Source](../../dictionary/10-review/corpus/sources.csv#L7) |
| 007 | [f3r](../../../images/007_3r_1006080.tif) | [Yale 1006080](https://collections.library.yale.edu/download/tiff/1006080) | [Source](../../dictionary/10-review/corpus/sources.csv#L8) |
| 008 | [f3v](../../../images/008_3v_1006081.tif) | [Yale 1006081](https://collections.library.yale.edu/download/tiff/1006081) | [Source](../../dictionary/10-review/corpus/sources.csv#L9) |
| 009 | [f4r](../../../images/009_4r_1006082.tif) | [Yale 1006082](https://collections.library.yale.edu/download/tiff/1006082) | [Source](../../dictionary/10-review/corpus/sources.csv#L10) |
| 010 | [f4v](../../../images/010_4v_1006083.tif) | [Yale 1006083](https://collections.library.yale.edu/download/tiff/1006083) | [Source](../../dictionary/10-review/corpus/sources.csv#L11) |
| 011 | [f5r](../../../images/011_5r_1006084.tif) | [Yale 1006084](https://collections.library.yale.edu/download/tiff/1006084) | [Source](../../dictionary/10-review/corpus/sources.csv#L12) |
| 012 | [f5v](../../../images/012_5v_1006085.tif) | [Yale 1006085](https://collections.library.yale.edu/download/tiff/1006085) | [Source](../../dictionary/10-review/corpus/sources.csv#L13) |
| 013 | [f6r](../../../images/013_6r_1006086.tif) | [Yale 1006086](https://collections.library.yale.edu/download/tiff/1006086) | [Source](../../dictionary/10-review/corpus/sources.csv#L14) |
| 014 | [f6v](../../../images/014_6v_1006087.tif) | [Yale 1006087](https://collections.library.yale.edu/download/tiff/1006087) | [Source](../../dictionary/10-review/corpus/sources.csv#L15) |
| 015 | [f7r](../../../images/015_7r_1006088.tif) | [Yale 1006088](https://collections.library.yale.edu/download/tiff/1006088) | [Source](../../dictionary/10-review/corpus/sources.csv#L16) |
| 016 | [f7v](../../../images/016_7v_1006089.tif) | [Yale 1006089](https://collections.library.yale.edu/download/tiff/1006089) | [Source](../../dictionary/10-review/corpus/sources.csv#L17) |
| 017 | [f8r](../../../images/017_8r_1006090.tif) | [Yale 1006090](https://collections.library.yale.edu/download/tiff/1006090) | [Source](../../dictionary/10-review/corpus/sources.csv#L18) |
| 018 | [f8v](../../../images/018_8v_1006091.tif) | [Yale 1006091](https://collections.library.yale.edu/download/tiff/1006091) | [Source](../../dictionary/10-review/corpus/sources.csv#L19) |
| 019 | [f9r](../../../images/019_9r_1006092.tif) | [Yale 1006092](https://collections.library.yale.edu/download/tiff/1006092) | [Source](../../dictionary/10-review/corpus/sources.csv#L20) |
| 020 | [f9v](../../../images/020_9v_1006093.tif) | [Yale 1006093](https://collections.library.yale.edu/download/tiff/1006093) | [Source](../../dictionary/10-review/corpus/sources.csv#L21) |
| 021 | [f10r](../../../images/021_10r_1006094.tif) | [Yale 1006094](https://collections.library.yale.edu/download/tiff/1006094) | [Source](../../dictionary/10-review/corpus/sources.csv#L22) |
| 022 | [f10v](../../../images/022_10v_1006095.tif) | [Yale 1006095](https://collections.library.yale.edu/download/tiff/1006095) | [Source](../../dictionary/10-review/corpus/sources.csv#L23) |
| 023 | [f11r](../../../images/023_11r_1006096.tif) | [Yale 1006096](https://collections.library.yale.edu/download/tiff/1006096) | [Source](../../dictionary/10-review/corpus/sources.csv#L24) |
| 024 | [f11v](../../../images/024_11v_1006097.tif) | [Yale 1006097](https://collections.library.yale.edu/download/tiff/1006097) | [Source](../../dictionary/10-review/corpus/sources.csv#L25) |
| 025 | [f13r](../../../images/025_13r_1006098.tif) | [Yale 1006098](https://collections.library.yale.edu/download/tiff/1006098) | [Source](../../dictionary/10-review/corpus/sources.csv#L26) |
| 026 | [f13v](../../../images/026_13v_1006099.tif) | [Yale 1006099](https://collections.library.yale.edu/download/tiff/1006099) | [Source](../../dictionary/10-review/corpus/sources.csv#L27) |
| 027 | [f14r](../../../images/027_14r_1006100.tif) | [Yale 1006100](https://collections.library.yale.edu/download/tiff/1006100) | [Source](../../dictionary/10-review/corpus/sources.csv#L28) |
| 029 | [f15r](../../../images/029_15r_1006102.tif) | [Yale 1006102](https://collections.library.yale.edu/download/tiff/1006102) | [Source](../../dictionary/10-review/corpus/sources.csv#L30) |
| 030 | [f15v](../../../images/030_15v_1006103.tif) | [Yale 1006103](https://collections.library.yale.edu/download/tiff/1006103) | [Source](../../dictionary/10-review/corpus/sources.csv#L31) |
| 031 | [f16r](../../../images/031_16r_1006104.tif) | [Yale 1006104](https://collections.library.yale.edu/download/tiff/1006104) | [Source](../../dictionary/10-review/corpus/sources.csv#L32) |
| 032 | [f16v](../../../images/032_16v_1006105.tif) | [Yale 1006105](https://collections.library.yale.edu/download/tiff/1006105) | [Source](../../dictionary/10-review/corpus/sources.csv#L33) |
| 033 | [f17r](../../../images/033_17r_1006106.tif) | [Yale 1006106](https://collections.library.yale.edu/download/tiff/1006106) | [Source](../../dictionary/10-review/corpus/sources.csv#L34) |
| 034 | [f17v](../../../images/034_17v_1006107.tif) | [Yale 1006107](https://collections.library.yale.edu/download/tiff/1006107) | [Source](../../dictionary/10-review/corpus/sources.csv#L35) |
| 035 | [f18r](../../../images/035_18r_1006108.tif) | [Yale 1006108](https://collections.library.yale.edu/download/tiff/1006108) | [Source](../../dictionary/10-review/corpus/sources.csv#L36) |
| 036 | [f18v](../../../images/036_18v_1006109.tif) | [Yale 1006109](https://collections.library.yale.edu/download/tiff/1006109) | [Source](../../dictionary/10-review/corpus/sources.csv#L37) |
| 037 | [f19r](../../../images/037_19r_1006110.tif) | [Yale 1006110](https://collections.library.yale.edu/download/tiff/1006110) | [Source](../../dictionary/10-review/corpus/sources.csv#L38) |
| 038 | [f19v](../../../images/038_19v_1006111.tif) | [Yale 1006111](https://collections.library.yale.edu/download/tiff/1006111) | [Source](../../dictionary/10-review/corpus/sources.csv#L39) |
| 039 | [f20r](../../../images/039_20r_1006112.tif) | [Yale 1006112](https://collections.library.yale.edu/download/tiff/1006112) | [Source](../../dictionary/10-review/corpus/sources.csv#L40) |
| 040 | [f20v](../../../images/040_20v_1006113.tif) | [Yale 1006113](https://collections.library.yale.edu/download/tiff/1006113) | [Source](../../dictionary/10-review/corpus/sources.csv#L41) |
| 041 | [f21r](../../../images/041_21r_1006114.tif) | [Yale 1006114](https://collections.library.yale.edu/download/tiff/1006114) | [Source](../../dictionary/10-review/corpus/sources.csv#L42) |
| 042 | [f21v](../../../images/042_21v_1006115.tif) | [Yale 1006115](https://collections.library.yale.edu/download/tiff/1006115) | [Source](../../dictionary/10-review/corpus/sources.csv#L43) |
| 043 | [f22r](../../../images/043_22r_1006116.tif) | [Yale 1006116](https://collections.library.yale.edu/download/tiff/1006116) | [Source](../../dictionary/10-review/corpus/sources.csv#L44) |
| 044 | [f22v](../../../images/044_22v_1006117.tif) | [Yale 1006117](https://collections.library.yale.edu/download/tiff/1006117) | [Source](../../dictionary/10-review/corpus/sources.csv#L45) |
| 045 | [f23r](../../../images/045_23r_1006118.tif) | [Yale 1006118](https://collections.library.yale.edu/download/tiff/1006118) | [Source](../../dictionary/10-review/corpus/sources.csv#L46) |
| 046 | [f23v](../../../images/046_23v_1006119.tif) | [Yale 1006119](https://collections.library.yale.edu/download/tiff/1006119) | [Source](../../dictionary/10-review/corpus/sources.csv#L47) |
| 047 | [f24r](../../../images/047_24r_1006120.tif) | [Yale 1006120](https://collections.library.yale.edu/download/tiff/1006120) | [Source](../../dictionary/10-review/corpus/sources.csv#L48) |
| 048 | [f24v](../../../images/048_24v_1006121.tif) | [Yale 1006121](https://collections.library.yale.edu/download/tiff/1006121) | [Source](../../dictionary/10-review/corpus/sources.csv#L49) |
| 049 | [f25r](../../../images/049_25r_1006122.tif) | [Yale 1006122](https://collections.library.yale.edu/download/tiff/1006122) | [Source](../../dictionary/10-review/corpus/sources.csv#L50) |
| 050 | [f25v](../../../images/050_25v_1006123.tif) | [Yale 1006123](https://collections.library.yale.edu/download/tiff/1006123) | [Source](../../dictionary/10-review/corpus/sources.csv#L51) |
| 051 | [f26r](../../../images/051_26r_1006124.tif) | [Yale 1006124](https://collections.library.yale.edu/download/tiff/1006124) | [Source](../../dictionary/10-review/corpus/sources.csv#L52) |
| 052 | [f26v](../../../images/052_26v_1006125.tif) | [Yale 1006125](https://collections.library.yale.edu/download/tiff/1006125) | [Source](../../dictionary/10-review/corpus/sources.csv#L53) |
| 053 | [f27r](../../../images/053_27r_1006126.tif) | [Yale 1006126](https://collections.library.yale.edu/download/tiff/1006126) | [Source](../../dictionary/10-review/corpus/sources.csv#L54) |
| 054 | [f27v](../../../images/054_27v_1006127.tif) | [Yale 1006127](https://collections.library.yale.edu/download/tiff/1006127) | [Source](../../dictionary/10-review/corpus/sources.csv#L55) |
| 055 | [f28r](../../../images/055_28r_1006128.tif) | [Yale 1006128](https://collections.library.yale.edu/download/tiff/1006128) | [Source](../../dictionary/10-review/corpus/sources.csv#L56) |
| 056 | [f28v](../../../images/056_28v_1006129.tif) | [Yale 1006129](https://collections.library.yale.edu/download/tiff/1006129) | [Source](../../dictionary/10-review/corpus/sources.csv#L57) |
| 058 | [f29v](../../../images/058_29v_1006131.tif) | [Yale 1006131](https://collections.library.yale.edu/download/tiff/1006131) | [Source](../../dictionary/10-review/corpus/sources.csv#L59) |
| 059 | [f30r](../../../images/059_30r_1006132.tif) | [Yale 1006132](https://collections.library.yale.edu/download/tiff/1006132) | [Source](../../dictionary/10-review/corpus/sources.csv#L60) |
| 060 | [f30v](../../../images/060_30v_1006133.tif) | [Yale 1006133](https://collections.library.yale.edu/download/tiff/1006133) | [Source](../../dictionary/10-review/corpus/sources.csv#L61) |
| 061 | [f31r](../../../images/061_31r_1006134.tif) | [Yale 1006134](https://collections.library.yale.edu/download/tiff/1006134) | [Source](../../dictionary/10-review/corpus/sources.csv#L62) |
| 062 | [f31v](../../../images/062_31v_1006135.tif) | [Yale 1006135](https://collections.library.yale.edu/download/tiff/1006135) | [Source](../../dictionary/10-review/corpus/sources.csv#L63) |
| 063 | [f32r](../../../images/063_32r_1006136.tif) | [Yale 1006136](https://collections.library.yale.edu/download/tiff/1006136) | [Source](../../dictionary/10-review/corpus/sources.csv#L64) |
| 064 | [f32v](../../../images/064_32v_1006137.tif) | [Yale 1006137](https://collections.library.yale.edu/download/tiff/1006137) | [Source](../../dictionary/10-review/corpus/sources.csv#L65) |
| 065 | [f33r](../../../images/065_33r_1006138.tif) | [Yale 1006138](https://collections.library.yale.edu/download/tiff/1006138) | [Source](../../dictionary/10-review/corpus/sources.csv#L66) |
| 066 | [f33v](../../../images/066_33v_1006139.tif) | [Yale 1006139](https://collections.library.yale.edu/download/tiff/1006139) | [Source](../../dictionary/10-review/corpus/sources.csv#L67) |
| 067 | [f34r](../../../images/067_34r_1006140.tif) | [Yale 1006140](https://collections.library.yale.edu/download/tiff/1006140) | [Source](../../dictionary/10-review/corpus/sources.csv#L68) |
| 068 | [f34v](../../../images/068_34v_1006141.tif) | [Yale 1006141](https://collections.library.yale.edu/download/tiff/1006141) | [Source](../../dictionary/10-review/corpus/sources.csv#L69) |
| 069 | [f35r](../../../images/069_35r_1006142.tif) | [Yale 1006142](https://collections.library.yale.edu/download/tiff/1006142) | [Source](../../dictionary/10-review/corpus/sources.csv#L70) |
| 070 | [f35v](../../../images/070_35v_1006143.tif) | [Yale 1006143](https://collections.library.yale.edu/download/tiff/1006143) | [Source](../../dictionary/10-review/corpus/sources.csv#L71) |
| 071 | [f36r](../../../images/071_36r_1006144.tif) | [Yale 1006144](https://collections.library.yale.edu/download/tiff/1006144) | [Source](../../dictionary/10-review/corpus/sources.csv#L72) |
| 073 | [f37r](../../../images/073_37r_1006146.tif) | [Yale 1006146](https://collections.library.yale.edu/download/tiff/1006146) | [Source](../../dictionary/10-review/corpus/sources.csv#L74) |
| 074 | [f37v](../../../images/074_37v_1006147.tif) | [Yale 1006147](https://collections.library.yale.edu/download/tiff/1006147) | [Source](../../dictionary/10-review/corpus/sources.csv#L75) |
| 075 | [f38r](../../../images/075_38r_1006148.tif) | [Yale 1006148](https://collections.library.yale.edu/download/tiff/1006148) | [Source](../../dictionary/10-review/corpus/sources.csv#L76) |
| 076 | [f38v](../../../images/076_38v_1006149.tif) | [Yale 1006149](https://collections.library.yale.edu/download/tiff/1006149) | [Source](../../dictionary/10-review/corpus/sources.csv#L77) |
| 077 | [f39r](../../../images/077_39r_1006150.tif) | [Yale 1006150](https://collections.library.yale.edu/download/tiff/1006150) | [Source](../../dictionary/10-review/corpus/sources.csv#L78) |
| 078 | [f39v](../../../images/078_39v_1006151.tif) | [Yale 1006151](https://collections.library.yale.edu/download/tiff/1006151) | [Source](../../dictionary/10-review/corpus/sources.csv#L79) |
| 080 | [f40v](../../../images/080_40v_1006153.tif) | [Yale 1006153](https://collections.library.yale.edu/download/tiff/1006153) | [Source](../../dictionary/10-review/corpus/sources.csv#L81) |
| 081 | [f41r](../../../images/081_41r_1006154.tif) | [Yale 1006154](https://collections.library.yale.edu/download/tiff/1006154) | [Source](../../dictionary/10-review/corpus/sources.csv#L82) |
| 082 | [f41v](../../../images/082_41v_1006155.tif) | [Yale 1006155](https://collections.library.yale.edu/download/tiff/1006155) | [Source](../../dictionary/10-review/corpus/sources.csv#L83) |
| 083 | [f42r](../../../images/083_42r_1006156.tif) | [Yale 1006156](https://collections.library.yale.edu/download/tiff/1006156) | [Source](../../dictionary/10-review/corpus/sources.csv#L84) |
| 084 | [f42v](../../../images/084_42v_1006157.tif) | [Yale 1006157](https://collections.library.yale.edu/download/tiff/1006157) | [Source](../../dictionary/10-review/corpus/sources.csv#L85) |
| 085 | [f43r](../../../images/085_43r_1006158.tif) | [Yale 1006158](https://collections.library.yale.edu/download/tiff/1006158) | [Source](../../dictionary/10-review/corpus/sources.csv#L86) |
| 086 | [f43v](../../../images/086_43v_1006159.tif) | [Yale 1006159](https://collections.library.yale.edu/download/tiff/1006159) | [Source](../../dictionary/10-review/corpus/sources.csv#L87) |
| 087 | [f44r](../../../images/087_44r_1006160.tif) | [Yale 1006160](https://collections.library.yale.edu/download/tiff/1006160) | [Source](../../dictionary/10-review/corpus/sources.csv#L88) |
| 088 | [f44v](../../../images/088_44v_1006161.tif) | [Yale 1006161](https://collections.library.yale.edu/download/tiff/1006161) | [Source](../../dictionary/10-review/corpus/sources.csv#L89) |
| 089 | [f45r](../../../images/089_45r_1006162.tif) | [Yale 1006162](https://collections.library.yale.edu/download/tiff/1006162) | [Source](../../dictionary/10-review/corpus/sources.csv#L90) |
| 090 | [f45v](../../../images/090_45v_1006163.tif) | [Yale 1006163](https://collections.library.yale.edu/download/tiff/1006163) | [Source](../../dictionary/10-review/corpus/sources.csv#L91) |
| 091 | [f46r](../../../images/091_46r_1006164.tif) | [Yale 1006164](https://collections.library.yale.edu/download/tiff/1006164) | [Source](../../dictionary/10-review/corpus/sources.csv#L92) |
| 092 | [f46v](../../../images/092_46v_1006165.tif) | [Yale 1006165](https://collections.library.yale.edu/download/tiff/1006165) | [Source](../../dictionary/10-review/corpus/sources.csv#L93) |
| 093 | [f47r](../../../images/093_47r_1006166.tif) | [Yale 1006166](https://collections.library.yale.edu/download/tiff/1006166) | [Source](../../dictionary/10-review/corpus/sources.csv#L94) |
| 094 | [f47v](../../../images/094_47v_1006167.tif) | [Yale 1006167](https://collections.library.yale.edu/download/tiff/1006167) | [Source](../../dictionary/10-review/corpus/sources.csv#L95) |
| 095 | [f48r](../../../images/095_48r_1006168.tif) | [Yale 1006168](https://collections.library.yale.edu/download/tiff/1006168) | [Source](../../dictionary/10-review/corpus/sources.csv#L96) |
| 096 | [f48v](../../../images/096_48v_1006169.tif) | [Yale 1006169](https://collections.library.yale.edu/download/tiff/1006169) | [Source](../../dictionary/10-review/corpus/sources.csv#L97) |
| 097 | [f49r](../../../images/097_49r_1006170.tif) | [Yale 1006170](https://collections.library.yale.edu/download/tiff/1006170) | [Source](../../dictionary/10-review/corpus/sources.csv#L98) |
| 098 | [f49v](../../../images/098_49v_1006171.tif) | [Yale 1006171](https://collections.library.yale.edu/download/tiff/1006171) | [Source](../../dictionary/10-review/corpus/sources.csv#L99) |
| 099 | [f50r](../../../images/099_50r_1006172.tif) | [Yale 1006172](https://collections.library.yale.edu/download/tiff/1006172) | [Source](../../dictionary/10-review/corpus/sources.csv#L100) |
| 100 | [f50v](../../../images/100_50v_1006173.tif) | [Yale 1006173](https://collections.library.yale.edu/download/tiff/1006173) | [Source](../../dictionary/10-review/corpus/sources.csv#L101) |
| 101 | [f51r](../../../images/101_51r_1006174.tif) | [Yale 1006174](https://collections.library.yale.edu/download/tiff/1006174) | [Source](../../dictionary/10-review/corpus/sources.csv#L102) |
| 102 | [f51v](../../../images/102_51v_1006175.tif) | [Yale 1006175](https://collections.library.yale.edu/download/tiff/1006175) | [Source](../../dictionary/10-review/corpus/sources.csv#L103) |
| 103 | [f52r](../../../images/103_52r_1006176.tif) | [Yale 1006176](https://collections.library.yale.edu/download/tiff/1006176) | [Source](../../dictionary/10-review/corpus/sources.csv#L104) |
| 104 | [f52v](../../../images/104_52v_1006177.tif) | [Yale 1006177](https://collections.library.yale.edu/download/tiff/1006177) | [Source](../../dictionary/10-review/corpus/sources.csv#L105) |
| 105 | [f53r](../../../images/105_53r_1006178.tif) | [Yale 1006178](https://collections.library.yale.edu/download/tiff/1006178) | [Source](../../dictionary/10-review/corpus/sources.csv#L106) |
| 106 | [f53v](../../../images/106_53v_1006179.tif) | [Yale 1006179](https://collections.library.yale.edu/download/tiff/1006179) | [Source](../../dictionary/10-review/corpus/sources.csv#L107) |
| 107 | [f54r](../../../images/107_54r_1006180.tif) | [Yale 1006180](https://collections.library.yale.edu/download/tiff/1006180) | [Source](../../dictionary/10-review/corpus/sources.csv#L108) |
| 108 | [f54v](../../../images/108_54v_1006181.tif) | [Yale 1006181](https://collections.library.yale.edu/download/tiff/1006181) | [Source](../../dictionary/10-review/corpus/sources.csv#L109) |
| 109 | [f55r](../../../images/109_55r_1006182.tif) | [Yale 1006182](https://collections.library.yale.edu/download/tiff/1006182) | [Source](../../dictionary/10-review/corpus/sources.csv#L110) |
| 110 | [f55v](../../../images/110_55v_1006183.tif) | [Yale 1006183](https://collections.library.yale.edu/download/tiff/1006183) | [Source](../../dictionary/10-review/corpus/sources.csv#L111) |
| 111 | [f56r](../../../images/111_56r_1006184.tif) | [Yale 1006184](https://collections.library.yale.edu/download/tiff/1006184) | [Source](../../dictionary/10-review/corpus/sources.csv#L112) |
| 112 | [f56v](../../../images/112_56v_1006185.tif) | [Yale 1006185](https://collections.library.yale.edu/download/tiff/1006185) | [Source](../../dictionary/10-review/corpus/sources.csv#L113) |
| 113 | [f57r](../../../images/113_57r_1006186.tif) | [Yale 1006186](https://collections.library.yale.edu/download/tiff/1006186) | [Source](../../dictionary/10-review/corpus/sources.csv#L114) |
| 114 | [f57v](../../../images/114_57v_1006187.tif) | [Yale 1006187](https://collections.library.yale.edu/download/tiff/1006187) | [Source](../../dictionary/10-review/corpus/sources.csv#L115) |
| 115 | [f58r](../../../images/115_58r_1006188.tif) | [Yale 1006188](https://collections.library.yale.edu/download/tiff/1006188) | [Source](../../dictionary/10-review/corpus/sources.csv#L116) |
| 116 | [f58v](../../../images/116_58v_1006189.tif) | [Yale 1006189](https://collections.library.yale.edu/download/tiff/1006189) | [Source](../../dictionary/10-review/corpus/sources.csv#L117) |
| 117 | [f65r](../../../images/117_65r_1006190.tif) | [Yale 1006190](https://collections.library.yale.edu/download/tiff/1006190) | [Source](../../dictionary/10-review/corpus/sources.csv#L118) |
| 118 | [f65v](../../../images/118_65v_1006191.tif) | [Yale 1006191](https://collections.library.yale.edu/download/tiff/1006191) | [Source](../../dictionary/10-review/corpus/sources.csv#L119) |
| 119 | [f66r](../../../images/119_66r_1006192.tif) | [Yale 1006192](https://collections.library.yale.edu/download/tiff/1006192) | [Source](../../dictionary/10-review/corpus/sources.csv#L120) |
| 120 | [f66v](../../../images/120_66v_1006193.tif) | [Yale 1006193](https://collections.library.yale.edu/download/tiff/1006193) | [Source](../../dictionary/10-review/corpus/sources.csv#L121) |
| 121 | [f67r](../../../images/121_67r_1006194.tif) | [Yale 1006194](https://collections.library.yale.edu/download/tiff/1006194) | [Source](../../dictionary/10-review/corpus/sources.csv#L122) |
| 122 | [f67v](../../../images/122_67v_1006195.tif) | [Yale 1006195](https://collections.library.yale.edu/download/tiff/1006195) | [Source](../../dictionary/10-review/corpus/sources.csv#L123) |
| 123 | [f68r](../../../images/123_68r_1006196.tif) | [Yale 1006196](https://collections.library.yale.edu/download/tiff/1006196) | [Source](../../dictionary/10-review/corpus/sources.csv#L124) |
| 124 | [f68v](../../../images/124_68v_1006197.tif) | [Yale 1006197](https://collections.library.yale.edu/download/tiff/1006197) | [Source](../../dictionary/10-review/corpus/sources.csv#L125) |
| 125 | [f69r](../../../images/125_69r_1006198.tif) | [Yale 1006198](https://collections.library.yale.edu/download/tiff/1006198) | [Source](../../dictionary/10-review/corpus/sources.csv#L126) |
| 126 | [f69v and 70r](../../../images/126_69v_and_70r_1006199.tif) | [Yale 1006199](https://collections.library.yale.edu/download/tiff/1006199) | [Source](../../dictionary/10-review/corpus/sources.csv#L127) |
| 127 | [f70v (part)](../../../images/127_70v_part_1006200.tif) | [Yale 1006200](https://collections.library.yale.edu/download/tiff/1006200) | [Source](../../dictionary/10-review/corpus/sources.csv#L128) |
| 128 | [f70v (part)](../../../images/128_70v_part_1006201.tif) | [Yale 1006201](https://collections.library.yale.edu/download/tiff/1006201) | [Source](../../dictionary/10-review/corpus/sources.csv#L129) |
| 129 | [f71r](../../../images/129_71r_1006202.tif) | [Yale 1006202](https://collections.library.yale.edu/download/tiff/1006202) | [Source](../../dictionary/10-review/corpus/sources.csv#L130) |
| 130 | [f71v and 72r](../../../images/130_71v_and_72r_1006203.tif) | [Yale 1006203](https://collections.library.yale.edu/download/tiff/1006203) | [Source](../../dictionary/10-review/corpus/sources.csv#L131) |
| 131 | [f72v (part)](../../../images/131_72v_part_1006204.tif) | [Yale 1006204](https://collections.library.yale.edu/download/tiff/1006204) | [Source](../../dictionary/10-review/corpus/sources.csv#L132) |
| 132 | [f72v (part)](../../../images/132_72v_part_1006205.tif) | [Yale 1006205](https://collections.library.yale.edu/download/tiff/1006205) | [Source](../../dictionary/10-review/corpus/sources.csv#L133) |
| 133 | [f73r](../../../images/133_73r_1006206.tif) | [Yale 1006206](https://collections.library.yale.edu/download/tiff/1006206) | [Source](../../dictionary/10-review/corpus/sources.csv#L134) |
| 134 | [f73v](../../../images/134_73v_1006207.tif) | [Yale 1006207](https://collections.library.yale.edu/download/tiff/1006207) | [Source](../../dictionary/10-review/corpus/sources.csv#L135) |
| 135 | [f75r](../../../images/135_75r_1006208.tif) | [Yale 1006208](https://collections.library.yale.edu/download/tiff/1006208) | [Source](../../dictionary/10-review/corpus/sources.csv#L136) |
| 136 | [f75v](../../../images/136_75v_1006209.tif) | [Yale 1006209](https://collections.library.yale.edu/download/tiff/1006209) | [Source](../../dictionary/10-review/corpus/sources.csv#L137) |
| 137 | [f76r](../../../images/137_76r_1006210.tif) | [Yale 1006210](https://collections.library.yale.edu/download/tiff/1006210) | [Source](../../dictionary/10-review/corpus/sources.csv#L138) |
| 138 | [f76v](../../../images/138_76v_1006211.tif) | [Yale 1006211](https://collections.library.yale.edu/download/tiff/1006211) | [Source](../../dictionary/10-review/corpus/sources.csv#L139) |
| 139 | [f77r](../../../images/139_77r_1006212.tif) | [Yale 1006212](https://collections.library.yale.edu/download/tiff/1006212) | [Source](../../dictionary/10-review/corpus/sources.csv#L140) |
| 140 | [f77v](../../../images/140_77v_1006213.tif) | [Yale 1006213](https://collections.library.yale.edu/download/tiff/1006213) | [Source](../../dictionary/10-review/corpus/sources.csv#L141) |
| 141 | [f78r](../../../images/141_78r_1006214.tif) | [Yale 1006214](https://collections.library.yale.edu/download/tiff/1006214) | [Source](../../dictionary/10-review/corpus/sources.csv#L142) |
| 142 | [f78v](../../../images/142_78v_1006215.tif) | [Yale 1006215](https://collections.library.yale.edu/download/tiff/1006215) | [Source](../../dictionary/10-review/corpus/sources.csv#L143) |
| 143 | [f79r](../../../images/143_79r_1006216.tif) | [Yale 1006216](https://collections.library.yale.edu/download/tiff/1006216) | [Source](../../dictionary/10-review/corpus/sources.csv#L144) |
| 144 | [f79v](../../../images/144_79v_1006217.tif) | [Yale 1006217](https://collections.library.yale.edu/download/tiff/1006217) | [Source](../../dictionary/10-review/corpus/sources.csv#L145) |
| 145 | [f80r](../../../images/145_80r_1006218.tif) | [Yale 1006218](https://collections.library.yale.edu/download/tiff/1006218) | [Source](../../dictionary/10-review/corpus/sources.csv#L146) |
| 146 | [f80v](../../../images/146_80v_1006219.tif) | [Yale 1006219](https://collections.library.yale.edu/download/tiff/1006219) | [Source](../../dictionary/10-review/corpus/sources.csv#L147) |
| 147 | [f81r](../../../images/147_81r_1006220.tif) | [Yale 1006220](https://collections.library.yale.edu/download/tiff/1006220) | [Source](../../dictionary/10-review/corpus/sources.csv#L148) |
| 148 | [f81v](../../../images/148_81v_1006221.tif) | [Yale 1006221](https://collections.library.yale.edu/download/tiff/1006221) | [Source](../../dictionary/10-review/corpus/sources.csv#L149) |
| 149 | [f82r](../../../images/149_82r_1006222.tif) | [Yale 1006222](https://collections.library.yale.edu/download/tiff/1006222) | [Source](../../dictionary/10-review/corpus/sources.csv#L150) |
| 150 | [f82v](../../../images/150_82v_1006223.tif) | [Yale 1006223](https://collections.library.yale.edu/download/tiff/1006223) | [Source](../../dictionary/10-review/corpus/sources.csv#L151) |
| 151 | [f83r](../../../images/151_83r_1006224.tif) | [Yale 1006224](https://collections.library.yale.edu/download/tiff/1006224) | [Source](../../dictionary/10-review/corpus/sources.csv#L152) |
| 152 | [f83v](../../../images/152_83v_1006225.tif) | [Yale 1006225](https://collections.library.yale.edu/download/tiff/1006225) | [Source](../../dictionary/10-review/corpus/sources.csv#L153) |
| 153 | [f84r](../../../images/153_84r_1006226.tif) | [Yale 1006226](https://collections.library.yale.edu/download/tiff/1006226) | [Source](../../dictionary/10-review/corpus/sources.csv#L154) |
| 154 | [f84v](../../../images/154_84v_1006227.tif) | [Yale 1006227](https://collections.library.yale.edu/download/tiff/1006227) | [Source](../../dictionary/10-review/corpus/sources.csv#L155) |
| 155 | [f85r (part) (part of 85-86 foldout)](../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) | [Yale 1006228](https://collections.library.yale.edu/download/tiff/1006228) | [Source](../../dictionary/10-review/corpus/sources.csv#L156) |
| 156 | [f85r (part) 86v (part) (part of 85-86 foldout)](../../../images/156_85r_part_86v_part_part_of_85-86_foldout_1006229.tif) | [Yale 1006229](https://collections.library.yale.edu/download/tiff/1006229) | [Source](../../dictionary/10-review/corpus/sources.csv#L157) |
| 157 | [f86v (part) (part of 85-86 foldout)](../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) | [Yale 1006230](https://collections.library.yale.edu/download/tiff/1006230) | [Source](../../dictionary/10-review/corpus/sources.csv#L158) |
| 158 | [f85v and 86r (foldout)](../../../images/158_85v_and_86r_foldout_1006231.tif) | [Yale 1006231](https://collections.library.yale.edu/download/tiff/1006231) | [Source](../../dictionary/10-review/corpus/sources.csv#L159) |
| 159 | [f87r](../../../images/159_87r_1006232.tif) | [Yale 1006232](https://collections.library.yale.edu/download/tiff/1006232) | [Source](../../dictionary/10-review/corpus/sources.csv#L160) |
| 160 | [f87v](../../../images/160_87v_1043429.tif) | [Yale 1043429](https://collections.library.yale.edu/download/tiff/1043429) | [Source](../../dictionary/10-review/corpus/sources.csv#L161) |
| 161 | [f88r](../../../images/161_88r_1037112.tif) | [Yale 1037112](https://collections.library.yale.edu/download/tiff/1037112) | [Source](../../dictionary/10-review/corpus/sources.csv#L162) |
| 162 | [f88v and 89r](../../../images/162_88v_and_89r_1006233.tif) | [Yale 1006233](https://collections.library.yale.edu/download/tiff/1006233) | [Source](../../dictionary/10-review/corpus/sources.csv#L163) |
| 163 | [f89v (part)](../../../images/163_89v_part_1006234.tif) | [Yale 1006234](https://collections.library.yale.edu/download/tiff/1006234) | [Source](../../dictionary/10-review/corpus/sources.csv#L164) |
| 164 | [f89v (part) and 90r](../../../images/164_89v_part_and_90r_1006235.tif) | [Yale 1006235](https://collections.library.yale.edu/download/tiff/1006235) | [Source](../../dictionary/10-review/corpus/sources.csv#L165) |
| 165 | [f90r](../../../images/165_90r_1006236.tif) | [Yale 1006236](https://collections.library.yale.edu/download/tiff/1006236) | [Source](../../dictionary/10-review/corpus/sources.csv#L166) |
| 166 | [f90v (part)](../../../images/166_90v_part_1006237.tif) | [Yale 1006237](https://collections.library.yale.edu/download/tiff/1006237) | [Source](../../dictionary/10-review/corpus/sources.csv#L167) |
| 167 | [f93r](../../../images/167_93r_1006238.tif) | [Yale 1006238](https://collections.library.yale.edu/download/tiff/1006238) | [Source](../../dictionary/10-review/corpus/sources.csv#L168) |
| 168 | [f93v](../../../images/168_93v_1006239.tif) | [Yale 1006239](https://collections.library.yale.edu/download/tiff/1006239) | [Source](../../dictionary/10-review/corpus/sources.csv#L169) |
| 169 | [f94r](../../../images/169_94r_1006240.tif) | [Yale 1006240](https://collections.library.yale.edu/download/tiff/1006240) | [Source](../../dictionary/10-review/corpus/sources.csv#L170) |
| 170 | [f94v and 95r](../../../images/170_94v_and_95r_1006241.tif) | [Yale 1006241](https://collections.library.yale.edu/download/tiff/1006241) | [Source](../../dictionary/10-review/corpus/sources.csv#L171) |
| 171 | [f95v (part)](../../../images/171_95v_part_1006242.tif) | [Yale 1006242](https://collections.library.yale.edu/download/tiff/1006242) | [Source](../../dictionary/10-review/corpus/sources.csv#L172) |
| 172 | [f95v](../../../images/172_95v_1006243.tif) | [Yale 1006243](https://collections.library.yale.edu/download/tiff/1006243) | [Source](../../dictionary/10-review/corpus/sources.csv#L173) |
| 173 | [f96r](../../../images/173_96r_1006244.tif) | [Yale 1006244](https://collections.library.yale.edu/download/tiff/1006244) | [Source](../../dictionary/10-review/corpus/sources.csv#L174) |
| 174 | [f96v](../../../images/174_96v_1006245.tif) | [Yale 1006245](https://collections.library.yale.edu/download/tiff/1006245) | [Source](../../dictionary/10-review/corpus/sources.csv#L175) |
| 175 | [f99r](../../../images/175_99r_1006246.tif) | [Yale 1006246](https://collections.library.yale.edu/download/tiff/1006246) | [Source](../../dictionary/10-review/corpus/sources.csv#L176) |
| 176 | [f99v](../../../images/176_99v_1006247.tif) | [Yale 1006247](https://collections.library.yale.edu/download/tiff/1006247) | [Source](../../dictionary/10-review/corpus/sources.csv#L177) |
| 177 | [f100r](../../../images/177_100r_1006248.tif) | [Yale 1006248](https://collections.library.yale.edu/download/tiff/1006248) | [Source](../../dictionary/10-review/corpus/sources.csv#L178) |
| 178 | [f100v and 101r](../../../images/178_100v_and_101r_1006249.tif) | [Yale 1006249](https://collections.library.yale.edu/download/tiff/1006249) | [Source](../../dictionary/10-review/corpus/sources.csv#L179) |
| 179 | [f101v (part)](../../../images/179_101v_part_1006250.tif) | [Yale 1006250](https://collections.library.yale.edu/download/tiff/1006250) | [Source](../../dictionary/10-review/corpus/sources.csv#L180) |
| 180 | [f101v (part) and 102r](../../../images/180_101v_part_and_102r_1006251.tif) | [Yale 1006251](https://collections.library.yale.edu/download/tiff/1006251) | [Source](../../dictionary/10-review/corpus/sources.csv#L181) |
| 181 | [f102v (part)](../../../images/181_102v_part_1006252.tif) | [Yale 1006252](https://collections.library.yale.edu/download/tiff/1006252) | [Source](../../dictionary/10-review/corpus/sources.csv#L182) |
| 182 | [f102v (part)](../../../images/182_102v_part_1006253.tif) | [Yale 1006253](https://collections.library.yale.edu/download/tiff/1006253) | [Source](../../dictionary/10-review/corpus/sources.csv#L183) |
| 183 | [f103r](../../../images/183_103r_1006254.tif) | [Yale 1006254](https://collections.library.yale.edu/download/tiff/1006254) | [Source](../../dictionary/10-review/corpus/sources.csv#L184) |
| 184 | [f103v](../../../images/184_103v_1006255.tif) | [Yale 1006255](https://collections.library.yale.edu/download/tiff/1006255) | [Source](../../dictionary/10-review/corpus/sources.csv#L185) |
| 185 | [f104r](../../../images/185_104r_1006256.tif) | [Yale 1006256](https://collections.library.yale.edu/download/tiff/1006256) | [Source](../../dictionary/10-review/corpus/sources.csv#L186) |
| 186 | [f104v](../../../images/186_104v_1006257.tif) | [Yale 1006257](https://collections.library.yale.edu/download/tiff/1006257) | [Source](../../dictionary/10-review/corpus/sources.csv#L187) |
| 187 | [f105r](../../../images/187_105r_1006258.tif) | [Yale 1006258](https://collections.library.yale.edu/download/tiff/1006258) | [Source](../../dictionary/10-review/corpus/sources.csv#L188) |
| 188 | [f105v](../../../images/188_105v_1006259.tif) | [Yale 1006259](https://collections.library.yale.edu/download/tiff/1006259) | [Source](../../dictionary/10-review/corpus/sources.csv#L189) |
| 189 | [f106r](../../../images/189_106r_1006260.tif) | [Yale 1006260](https://collections.library.yale.edu/download/tiff/1006260) | [Source](../../dictionary/10-review/corpus/sources.csv#L190) |
| 190 | [f106v](../../../images/190_106v_1006261.tif) | [Yale 1006261](https://collections.library.yale.edu/download/tiff/1006261) | [Source](../../dictionary/10-review/corpus/sources.csv#L191) |
| 191 | [f107r](../../../images/191_107r_1006262.tif) | [Yale 1006262](https://collections.library.yale.edu/download/tiff/1006262) | [Source](../../dictionary/10-review/corpus/sources.csv#L192) |
| 192 | [f107v](../../../images/192_107v_1006263.tif) | [Yale 1006263](https://collections.library.yale.edu/download/tiff/1006263) | [Source](../../dictionary/10-review/corpus/sources.csv#L193) |
| 193 | [f108r](../../../images/193_108r_1006264.tif) | [Yale 1006264](https://collections.library.yale.edu/download/tiff/1006264) | [Source](../../dictionary/10-review/corpus/sources.csv#L194) |
| 194 | [f108v](../../../images/194_108v_1006265.tif) | [Yale 1006265](https://collections.library.yale.edu/download/tiff/1006265) | [Source](../../dictionary/10-review/corpus/sources.csv#L195) |
| 195 | [f111r](../../../images/195_111r_1006266.tif) | [Yale 1006266](https://collections.library.yale.edu/download/tiff/1006266) | [Source](../../dictionary/10-review/corpus/sources.csv#L196) |
| 196 | [f111v](../../../images/196_111v_1006267.tif) | [Yale 1006267](https://collections.library.yale.edu/download/tiff/1006267) | [Source](../../dictionary/10-review/corpus/sources.csv#L197) |
| 197 | [f112r](../../../images/197_112r_1006268.tif) | [Yale 1006268](https://collections.library.yale.edu/download/tiff/1006268) | [Source](../../dictionary/10-review/corpus/sources.csv#L198) |
| 198 | [f112v](../../../images/198_112v_1006269.tif) | [Yale 1006269](https://collections.library.yale.edu/download/tiff/1006269) | [Source](../../dictionary/10-review/corpus/sources.csv#L199) |
| 199 | [f113r](../../../images/199_113r_1006270.tif) | [Yale 1006270](https://collections.library.yale.edu/download/tiff/1006270) | [Source](../../dictionary/10-review/corpus/sources.csv#L200) |
| 200 | [f113v](../../../images/200_113v_1006271.tif) | [Yale 1006271](https://collections.library.yale.edu/download/tiff/1006271) | [Source](../../dictionary/10-review/corpus/sources.csv#L201) |
| 201 | [f114r](../../../images/201_114r_1006272.tif) | [Yale 1006272](https://collections.library.yale.edu/download/tiff/1006272) | [Source](../../dictionary/10-review/corpus/sources.csv#L202) |
| 202 | [f114v](../../../images/202_114v_1006273.tif) | [Yale 1006273](https://collections.library.yale.edu/download/tiff/1006273) | [Source](../../dictionary/10-review/corpus/sources.csv#L203) |
| 203 | [f115r](../../../images/203_115r_1006274.tif) | [Yale 1006274](https://collections.library.yale.edu/download/tiff/1006274) | [Source](../../dictionary/10-review/corpus/sources.csv#L204) |
| 204 | [f115v](../../../images/204_115v_1006275.tif) | [Yale 1006275](https://collections.library.yale.edu/download/tiff/1006275) | [Source](../../dictionary/10-review/corpus/sources.csv#L205) |
| 205 | [f116r](../../../images/205_116r_1006276.tif) | [Yale 1006276](https://collections.library.yale.edu/download/tiff/1006276) | [Source](../../dictionary/10-review/corpus/sources.csv#L206) |
| 206 | [f116v](../../../images/206_116v_1006277.tif) | [Yale 1006277](https://collections.library.yale.edu/download/tiff/1006277) | [Source](../../dictionary/10-review/corpus/sources.csv#L207) |
