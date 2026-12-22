# Visual dictionary of Beinecke MS 408

17 December 2026 · [Yale collection](https://collections.library.yale.edu/catalog/2002046) · [Local manifest](../../../manifest.json) · [All original TIFF paths, Yale links and hashes](../../../index.csv)

We want to compare writing wherever it appears, especially when a scan puts the wrong end of a passage on the right. First establish where the ink lies and which way the local forms face. Leave reading direction, units and meaning open. The end product is a visual dictionary and coverage map. A located passage is still a long way from a translation.

## Whole manuscript

[Assignments](split.csv) cover 213 scans and all 244 mapped areas. [Development](development.csv) has 181 scans in 210 areas. [Reserve](reserve.csv) has 32 scans in 34 areas. Both sets include the entire frame, even outside the rough navigation rectangles. The tables omit earlier readers' hints. Use index.csv for the path and dimensions. Never count multiple images of the same exposed ink as multiple occurrences.

[Selection code](partition.py) and [locked checksums](partition.sha256) precede the new reading teams. We retained the conservative [linked scan groups](../../reconstruction/10-checks/protocol.md). Twelve whole leaves were chosen by deterministic hash within successive ranges, avoiding the earlier test, ink pilot and specified examples. Two deliberately chosen groups 133–134 and 167–172 add a wheel and linked folded or label views. They are separate layout challenges. They have prior survey exposure, as do the ordinary leaves. This tests transfer within this new project only. There is no claim of untouched leaves, proportional sampling or universal coverage of every layout in the reserve. Do not select replacement examples based on how the ink looks.

## Shared conventions

Read the project instructions. Each team owns its numbered folder only. Keep earlier work intact. Use independent fresh-context readers, no EVA or derivative for locating or judging, no prior readings in visual assignments. Use original Yale TIFFs, neighbour context and exact locations. Existing project studies may be checked after independent notes, restricted to development data until scoring. Avoid any archive containing both splits during development. Do not put reserve answers in public status notes. Make sources inspectable offline. No external material is necessary to start.

Use stable occurrence IDs, integer scan number from index.csv, Yale image ID, panel, original boxes x0,y0,x1,y1 (upper left, x rightward, y down, ends exclusive), parent IDs and evidence paths. Never join by row number alone. Use explicit degrees counterclockwise to make the view upright. Save the original, display transform, basis for the orientation, alternatives and uncertainty. No mirrored substitutes. Preserve curved baselines, start and end anchors and a way to trace unrolled pixels back to the source. Keep visual orientation, order of inspection and proposed reading order distinct.

## How work passes between teams

Each lead publishes an early interface note in its own folder as interface.md with relative paths, column definitions and a neutral example. Adapt to upstream files. The initial downstream work uses synthetic fixtures and project metadata alone. No classification before the relevant orientation release. Keep a short progress.md listing active roles, actual scope covered, gaps and next dependency. Do not use timed polling. Send one completion handoff to the specified successors via T3 using [the register](threads.json) when their dependency is met. Use the same thread, no new threads. If a handoff fails, record the error and notify the coordinator. A receiver checks for the other prerequisites, saves progress and returns if they are outstanding. Send no repeat handoff for a stage already delivered.

1. **01-orientation** maps all 181 development scans. **05-validation** independently orients all 32 reserve scans in private. Agree on a common format without exchanging examples. 01 publishes development-ready.md and alerts 02, 03 and 06 when the development layout and actual turned crops are available. 05 privately checks reserve coverage and freezes test selection and rules. Communicate layout specifications only.
2. **02-components** and **03-boundaries** work independently from the released development layout. Each publishes development-ready.md and alerts 04 and 06. Keep losses, faint marks and alternate divisions visible. No forced segmentation.
3. **04-families** joins the development findings by ink location, tests candidate comparisons, freezes the applicable retrieval procedure and dictionary, and publishes locked.md with hashes and a runnable handoff. Alert 05 and 06. No team tunes on reserve answers.
4. **05-validation** scores the frozen procedure against reserved observations, including misses, controls and disagreements. Publish scored.md only after scoring is closed, with clear limits even if a test is inconclusive, and alert 01, 02, 03, 04 and 06. Only now incorporate reserved material. 01 integrates the reserve orientation map and publishes all-ready.md for 02, 03 and 06. 02 and 03 apply frozen procedures to the remaining ink and each publishes all-ready.md for 04 and 06. 04 then publishes all-ready.md for 06. Preserve the frozen versions separately.
5. **06-viewer** assembles the searchable offline dictionary and visual coverage map at analysis/dictionary/06-viewer/index.html. Include all scans with explicit states for inspected, unresolved, obscured, blank and unexamined areas. Show exact source context at each match. Check offline links, navigation, rotation and the reverse mapping. Publish report.md and notify the coordinator of the result and any omissions.

Do not declare a stage complete on the strength of file counts or a page overview. A handoff can include explicit uncertain or illegible areas. If a dependency is missing, finish the independent work, state exactly what remains, and leave the thread available for its handoff. Alert the coordinator on real blockers. Distinguish method development, whole-surface processing, close visual verification and meaning. No approval is needed for routine work in scope.

## Launch register

All six leads started at High reasoning effort on 17 December 2026. These links open the live research threads. The register records launch state only. The orientation and validation leads begin on separate sets of scans. The other four prepare their methods on artificial examples while waiting for the relevant releases.

- [MS 408 · 01 · Orient every written region](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:7de70d29c6531ecaca4d21d0520fe3c8ce777e84a4d3946eab98a5971c3eb1af)
- [MS 408 · 02 · Trace strokes and components](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:694a418fa7a41b70af629570cfd94bb5208fd1656794751938a8fd177c02eb12)
- [MS 408 · 03 · Test gaps and possible divisions](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:ec810ad38386685a5924641222f4890c92bde9388208af1997b030b51cb2ae68)
- [MS 408 · 04 · Find recurring forms and sequences](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:7760fce4cc7d6bf1083757110de0d309bfc5c4122e91374eaa3e2d34bbd12e3f)
- [MS 408 · 05 · Orient reserved scans and test matches](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:2d3b97a0fd38d067eee8875e09ec42ca29882776548d08813a1c66c789f7f55d)
- [MS 408 · 06 · Build the offline dictionary and coverage map](t3-thread://v2/207a2417-6525-4903-a033-ef8343c2590e/mcp:launch:3c38c39487d66221cab4afde442bd856eb4462f2921ffcf2acc37e99e033cb75)
