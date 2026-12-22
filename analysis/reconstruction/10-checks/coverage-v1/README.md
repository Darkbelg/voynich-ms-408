# Development coverage audit · version 1 · 17 December 2026

**All 213 scan statuses reconcile with the public split.** The 60 readers filed records for all 370 assigned reader–scan combinations in 30 pairs. The six releases document partial inspection of 185 development views. The 28 excluded views have no assignment or exported observation. No missing submission or partition conflict blocks use of this version for partial coverage. This check cannot certify field-level blinding or complete pages.

[All scan statuses](scans.csv) · [Reader submissions](readers.csv) · [Assignment evidence](assignments.csv) · [Panel intersections](panel-intersections.csv) · [Gaps, corrections and exposure limits](limits.md)

|Range and frozen ledger|Development|Excluded|Original reader batches|Export rows|Filled gaps|
|---|---:|---:|---:|---:|---:|
|[001–060](../../01-opening/ledger.csv)|52|8|32|3,616|2|
|[061–104](../../02-plants/ledger.csv)|38|6|32|6,317|75|
|[105–134](../../03-wheels/ledger.csv)|26|4|34|2,892|394|
|[135–158](../../04-foldouts/ledger.csv)|20|4|30|3,190|650|
|[159–182](../../05-labels/ledger.csv)|22|2|30|3,429|142|
|[183–213](../../06-text/ledger.csv)|27|4|30|4,985|2,689|
|Total|185|28|188|24,429|3,952|

### What was actually paired

- All 30 pairs had opposite assigned scan sequences. Assignment positions are instructions, not timestamps. Later targeted visits and corrected files remain attached to the original readers.
- 180 views have short records from both readers and at least one intersection between their boxes. Scan 213 has just one exported observation, an uncertain cover detail. Scans 209–212 have none. [Reader 09](../../06-text/readers/09/notes.md) and [reader 10](../../06-text/readers/10/notes.md) documented all five views. One observation on 211 remains in [context](../../06-text/context.csv).
- Of 216 development navigation panels, 210 have some shared rectangle area. The six exceptions are those five exterior views and the flyleaf side of 208. The inside cover on that scan has paired records. The intersection check clips each reader's original boxes to the same navigation rectangle. A box crossing a panel edge can enter two checks. Even on scans with some overlap, [the middle targets](../../01-opening/paired.csv) on 005, 023, 038 and 053 are disjoint. A shared location may contain unrelated strokes, decoration or background. It cannot establish that the same writing was read.
- The six exports contain 24,356 reader records plus 73 team 05 lead records. There are no repeated exact boxes for one reader on one scan. Fifteen exact coordinate matches occur across readers. Wider overlaps, return visits, partial surfaces, multiple descriptions and repeated views prevent converting rows or regions into counts of signs. Large stretches can remain unexamined inside a box. No amount of unrecorded writing was estimated.

### Conditions on reuse

Keep full panel-aware row identifiers. Preserve the ten gap records without a consecutive neighbor in the same short-span run as flagged in [the gap audit](limits.md). Exclude the disputed 198 measurement from clear-gap claims. Do not combine thresholds, projected estimates and reconstructed distances as one measure. Keep possible edge repeats and prior navigation cues separate from blind evidence. Potential repeats cross development groups on 075/077, 092/093, 118/119 and 166 versus 168/170. These do not cross the test split. Do not count those strips as independent examples.

The later masked context test remains separate. Only coarse coverage may inform it. Keep the new sites and judges independent of earlier window readings. This audit selected no sites, fitted nothing and scored no predictions.

### Reproduction and limits

[Common version](../../coordination/development-v1.md) · [manifest](../../coordination/development-v1.sha256) · [public split](../split.csv) · [development geometry](../../coordination/development-navigation.csv). The combined manifest SHA-256 is `226794b902cd8ea03370f24aa2d45ea15ead70fec81f6eb904f0ac0b3ccfedd0`. The six file lists, split and navigation matched. The independent High auditor checked assignments, delivered notes, batch tables and export provenance. The independent audit verified 445 distinct paths including the manifests. Only the release files used were checked, excluding unrelated upstream entries and all later supplements. This is a records audit. It did not re-read the images or a free-text panel inventory.

Run `python3 coverage.py` in a working copy to rebuild scans.csv, panel-intersections.csv and gap-links.csv from the frozen files. [Code](coverage.py) checks hashes before parsing those tables. Reader numbers drop the r prefix within each team. Boxes use original pixels with right and bottom exclusive. The [checksums](audit.sha256) cover this public audit. The original release files are unchanged.

### Audit run notes

The independent submission check first read the count column in the foldout ledger as a path. It stopped with `ValueError: ('04-foldouts', '01', ['readers/01/spans.tsv', 'readers/01/spans2.tsv', 'readers/01/spans3.tsv'])`. Using the path column resolved it. The lead check initially used a newer Python zip option (`TypeError: zip() takes no keyword arguments` on 3.9), then caught the ambiguous scan-only grouping (`AssertionError: (130, '09', 'A', 1)`). It now checks the list length separately and includes panel in the key. Both checks passed after these audit-only corrections. Reader and assignment tables reproduce the independent auditor's development-only counts. Input counts use corrected versions in team 06 and include the replaced team 04 row before omission. Team 05 lead entries do not belong to the 60 readers.
