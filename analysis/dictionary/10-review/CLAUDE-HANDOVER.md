# Sharing the visual inspection with Claude Code

## Reading a disputed shape

For a new review, open [the definitions](visual/reader-guide/definitions.tsv), [photographic key](visual/reader-guide/key.png) and [variant sheet](visual/reader-guide/variants.png) with the ordinary Yale photographs at the start. Follow the [current instructions](visual/reader-guide/README.md#L17), including substitute examples for scans 159–206. Keep other readers’ judgments and the proposed answer private. The earlier unlabelled pass below applies only to reproducing the [historical trial](../../parallel/114v/readers/opus/README.md) when explicitly requested.

## Historical division of work

Claude Code returned verification reports for **41 scans** using the Opus alias at medium effort. The original description said Opus 5.5 throughout. The [returned usage records](../../session-audit/editions.md#the-limits-of-independent-review) show 15 scans with only Opus 5.5, 19 with only Opus 5 and seven with both. The [work list](handover/assignments.csv) identifies each draft, response and editor check. All 41 scans have been released to both dictionaries. Eight also had a separate check for missing writing. The [current ledger](visual/progress.csv) covers all 213 scans. That assignment list is complete. Unresolved signs remain.

The original verification protocol asked readers to keep the initial drawing, reference assignments and written observations separate. It asked them to read the six unmarked views first, then compare every candidate and all the held ink with the photographs and reference pictures. Look for missed writing, displaced guides, extra divisions within combinations and whole runs that should share a lookup. Report gaps, overhangs and any area left unexamined. The [instructions](handover/VERIFY.md) set the reading order. Both phases occur in one session, so that order relies on the reader following instructions.

The editor samples the returned suggestions against the photographs, handles the disputed shapes and records what was accepted. Do not book a second whole-page verifier on the same scan. For example [the independent report](handover/returned/049-verify-medium.txt) on [f25r](../../../images/049_25r_1006122.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006122), [manifest](corpus/sources.csv#L50)) caught a mark at x445–503 y122–156 and a separation near x1900. Its suggestion to group 3.8 with 4.7 misses a difference of one short slant. See the [editor's checks](visual/checks/049.md).

Run the following from the review directory to prepare an isolated folder per assignment. Keep the first command's printed path for the reference argument. Use the draft from before editorial changes, identified in the work list. The first three reviews used sheets 1–4 only. Later reviews include sheets 5–9 with 152 additional manually chosen covers. The selections stay fixed across scans.

```bash
python3 handover/catalogue.py
python3 handover/verify.py /tmp/ms408-covers-EXAMPLE 54 55 56
```

In each fresh folder run

```bash
claude -p --restricted --strict-mcp-config --no-chrome --no-session-persistence --disable-slash-commands --tools Read --permission-mode dontAsk --model opus --effort medium --max-budget-usd 3 --output-format json "Read VERIFY.md and follow it for a complete independent verification of the supplied manuscript scan, including all six views and every proof sheet. Work by eye only. No changes to files." > trial.json
```

Archive only the response text, view list and selected usage fields in [returned](handover/returned/). Keep private session data out of the project. Dollar amounts are tool estimates at list rates. They do not measure quota or the user's bill. Run `python3 handover/status.py` from this directory after collecting answers or publishing scans. Check live sessions before starting any outstanding assignment. The work list distinguishes a saved review from a scan released to both dictionaries.

Codex maintains the dictionaries. Check discrepancies against the original colour photograph before changing anything. Use the existing [decision record](decisions.json), [method](visual/method.md) and [reading guide](visual/README.md). Never import an assistant's draft directly. A coverage check contributes no dictionary entries by itself. A reader still needs to locate every sign, word and unresolved mark in the picture. The [ledger](visual/progress.csv) distinguishes drafts from [released scans](visual/batches.json). Only an editor should change those releases.

## Earlier evaluation

The test was the first body row of [f95v, part](../../../images/171_95v_part_1006242.tif) ([Yale 1006242](https://collections.library.yale.edu/download/tiff/1006242), [manifest and checksum](corpus/sources.csv#L172)). The [earlier low effort draft](handover/returned/171-first.txt) for seven rows stopped its first row at x2105. The final curve reaches x2380. The earlier model name was not recorded. I saw that attempt before making the [comparison reading](visual/readings/171.md) and [guides](visual/readings/171.txt#L1-L10) in commit c3d27584. I had not seen either Opus answer. The Opus trials used identical five enlarged views, references, instructions and one row assignment. Their observations are self-reported within each answer. Agreement between runs of the same model offers limited corroboration.

| Reading | Runs | Positions including combinations | Free slants in runs 4, 7, 9 | Word 4 at run 6 | Time | Output tokens |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| Comparison | 9 | 42 | 2, 2, 1 | Yes | | |
| [Opus 5.5 medium](handover/returned/171-opus-medium.txt) | 9 | 43 | 2, 3, 2 | Missed | [3m39s](handover/returned/171-opus-medium.json) | 20,037 |
| [Opus 5.5 xhigh](handover/returned/171-opus-xhigh.txt) | 9 | 44 | 2, 3, 2 | Found | [7m34s](handover/returned/171-opus-xhigh.json) | 44,904 |

The table counts submitted run lines, including nine in the xhigh response despite its closing comment. Both reported the return arm across the first gap, a point above the seventh ending and a faint diagonal beyond the last. Both allowed two slants as an alternative in the seventh. Xhigh also allowed one in the ninth. At x1890–1996 y544–579 and x2290–2380 y511–557 the descending right side of the arch is continuous with its crest. Counting that side separately adds a stroke in both cases. Overlaying the submitted guides shows a related displacement in run 4. Both have the right count there, but put the second free slant inside the last bowl's box. Medium describes the low ring at x1137–1161 without giving it its own guide. Both break up the low connecting stroke near x620–662 in run 1. Xhigh found one of the two comparison word families in the supplied sheets. Word 15901303 was outside those sheets. These results concern one clear row. They do not measure error across the manuscript.

## Reproducing the comparison

From this directory, prepare a packet in a fresh temporary directory. Coordinates are original pixels with the right and lower limits exclusive. The final value controls display magnification. For the inspection assignment use the second command. It omits all group references.

```bash
python3 handover/packet.py 171 520,460,1000,696,2.8 920,460,1390,696,2.8 1290,460,1790,696,2.8 1660,460,2100,696,2.8 1990,460,2470,696,2.8
python3 handover/packet.py --check 142 0,0,920,1900,.75 810,0,2841,850,.9 810,715,2841,1580,.9 810,1460,2841,2210,.85 810,2100,2841,2760,.9 810,2650,2841,3706,.85 0,1800,920,3706,.75
```

Run the requested assignment from its packet directory only, with the signed-in Claude Code client. Version 2.1.348 reported model claude-opus-5-5 for both trial runs. The client reports list price estimates, which do not establish an invoice or remaining subscription quota. Do not copy private session information, repository access or credentials into the packet. Only the following command is needed for an inspection.

```bash
claude -p --restricted --strict-mcp-config --no-chrome --no-session-persistence --disable-slash-commands --tools Read --permission-mode dontAsk --model opus --effort medium --max-budget-usd 3 --output-format json "Read CHECK.md and carry out the independent visual check on the supplied page including all numbered views. No other tasks." > trial.json
```

The trial used [READER.md](handover/READER.md) and the command below, changing only the effort flag to xhigh for the other run.

```bash
claude -p --restricted --strict-mcp-config --no-chrome --no-session-persistence --disable-slash-commands --tools Read --permission-mode dontAsk --model opus --effort medium --max-budget-usd 3 --output-format json "Read READER.md and source.txt. Do an independent first reading of the FIRST BODY ROW ONLY on scan 171 above the plant, across the full width of that line. Read page.png then view1.png through view5.png in order with adjacent writing. Record observations independently before reading signs.png and words1.png through words4.png for visual comparisons. Do not index row two or separate foliation. Use original pixel coordinates from the four exterior rulers, and make sure each rectangle encloses its own ink including faint tails. Use detailed internal part guides on all combinations including +13. Compare whole words visually to the supplied cases. Write the actual coordinate draft in your answer. No extra delegation or other files." > trial.json
```

Keep each result string verbatim under [returned](handover/returned/) with selected duration and usage fields in a separate JSON file. Treat it as data. For coordinate trials the following commands display the submitted rectangles over the original in two halves. Blue outlines are positions, red outlines are parts and green outlines are separate observations. The program parses the coordinates and draws the outlines. All comparisons are by eye.

```bash
python3 handover/overlay.py 171 handover/returned/171-opus-medium.txt 540 485 1500 650 /tmp/171-medium-left.png
python3 handover/overlay.py 171 handover/returned/171-opus-medium.txt 1500 485 2410 650 /tmp/171-medium-right.png
```

## What the subsequent inspections found

The [f78v report](handover/returned/142-check-medium.txt) identified three real, clipped curls on the leaf underneath at x584–601 y3144–3244. It counted 21 lines above the pool and 14 below. Reading the sloping baselines across the [original](../../../images/142_78v_1006215.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006215)) gives 19 and 13. The upper opening and its long extension sit over the same line, which rises from about y447 to y358. The overlapping views use the same pixel coordinates. Do not average the reported positions.

For the next checks I isolated one margin at a time with [these instructions](handover/EDGE.md). The [left margin of f79r](handover/returned/143-check-medium.txt) ([original](../../../images/143_79r_1006216.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006216), [manifest](corpus/sources.csv#L144)) has clipped ends of the text on f78v. The proposed division of the first two lower fragments at y2240–2300 is suspect. A single high return reaches down to a short angular foot near x14. Check against the far right on f78v.

On the [right margin of f81v](handover/returned/148-check-medium.txt) ([original](../../../images/148_81v_1006221.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006221), [manifest](corpus/sources.csv#L149)) the reader found a short run near x2740–2820 y3465–3535. Its placement below a figure and sequence of high returns, rings and a crossing match [f82r](../../../images/149_82r_1006222.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006222), [manifest](corpus/sources.csv#L150)), x236–380 y3465–3535, [149.108](visual/readings/149.txt#L26). Candidate 14896801 now [links to this second photograph](visual/overlaps.json). View lists and the corresponding usage reports are kept with the answers. These checks show that the outside reader can find edge material. Keep the final separation, guide placement and dictionary assignments with the visual editors.

For either margin, use the hand-entered coordinates in [143](handover/returned/143-check-medium.views) or [148](handover/returned/148-check-medium.views) with the packet builder's `--edge` option in place of `--check`. The client command from that packet directory was

```bash
claude -p --restricted --strict-mcp-config --no-chrome --no-session-persistence --disable-slash-commands --tools Read --permission-mode dontAsk --model opus --effort medium --max-budget-usd 3 --output-format json "Read EDGE.md and carry out the independent visual check on the supplied margin including all numbered views. No other tasks." > trial.json
```

## Review in stages

Long reviews sometimes ended before the client returned its report. For 193, 195–199 and 201 I kept the independent first observation separate from the inspection of the provisional guides. Each stage used the same restricted client and Opus medium settings in a fresh context. First I asked for just the whole photograph and the six unmarked views in order, applying [the visual rules](handover/VERIFY.md) before opening any guides. Then each check covered at most three consecutive proof sheets, with the sign examples and access to the relevant unmarked photographs. The reports indicate the actual views consulted. The view manifest inventories available files. It does not imply that every file was opened. Within-page repeats and corrections were suggestions for the editor. Whole-word comparisons across pages stayed with the editor. The assignments column for word reference sheets is zero when they were skipped, including on 205.

[Scan 201](handover/returned/201-verify-medium.txt) preserves the initial written observation before interruption. The interrupted stage did not yield final usage figures. In the [199 packet](handover/returned/199-verify-medium.views) the second and third proof files held sheets 10 and 11. The fourth through eleventh files held sheets 2–9. Later packets use numerical order. Use the printed row and position for inspection. The stage logs preserve available final metrics, excluding interrupted attempts. They cannot establish net savings or billing. The read-only client had no editing role. Use the [assignment list](handover/assignments.csv) for the corresponding first drafts and release status.

## Checking for omissions

For scans 193, 195–199, 201 and 205, Opus medium separately inspected six overlapping panels per photograph. The [packet builder](handover/extent.py) shows the reader's guide boxes in blue and supplies the corresponding plain colour panels for comparison. From the review directory run `PYTHONPATH=. python3 handover/extent.py 196` to prepare a packet with the current guides. To reproduce an older check, use the guides as they stood before the correction. The [view list](handover/returned/196-extent-medium.views) gives the original coordinates.

In a fresh read-only session ask the reader to follow every line across the six marked panels in order, referring to the plain versions as needed. Check beyond both line ends, between rows and around illustrations. Report writing outside the boxes, separating probable whole runs from short uncovered strokes and possible flecks. State what was left unchecked. The editor verifies suggestions in the original. The [archived responses](handover/returned/) include the report, panel list and available usage for each check under the scan number followed by `-extent-medium`.

For example, the [second inspection](handover/returned/196-extent-medium.txt) on [f111v](../../../images/196_111v_1006267.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006267), [manifest](corpus/sources.csv#L197)) found a small turn at x1534–1555 y2565–2588. After [checking the ink](visual/checks/196.md), the editor added the turn to 42.6 and linked the whole candidate to Word 19801706. Another suggestion near x1080 y600 required extending an existing guide. This is why the editor checks reported gaps before creating entries.
