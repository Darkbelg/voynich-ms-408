# Independent coverage audit of development v1

No blocking mismatch in coverage, assignments or partition. The [split](../../split.csv) has 74 development groups and 14 test groups. No group crosses the split. [All 213 statuses](status.csv) occur exactly once in the six releases. The 28 excluded views have no assignments or submitted span records. This checks recorded IDs only. It cannot certify what a reader saw at a page edge.

## What was returned

- [60 readers](readers.csv) in 30 pairs have 180 initial three-pass files and eight additional files (01 on 28, 02 readers 07 and 09, 03 readers 05, 06, 09 and 10). Corrections are separate. [370 assignments](assignments.csv) cover 185 views with two assigned readers each. The order is prescribed, not timed. Three hundred sixty-one assignments have exported records. For the other nine, [09](../../../06-text/readers/09/notes.md) and [10](../../../06-text/readers/10/notes.md) record inspections in the relevant numbered sections.
- [180 views](views.csv) have short records from both readers. View 213 has only reader 10's uncertain depression at (1055,897)–(1091,943). Views 209–212 have none. Reader 09's red flecks on 211 remain in [raw row 198](../../../06-text/readers/09/spans.tsv) as context. At [panel level](panels.csv), 210 of 216 have two contributors. The other single-reader panel is 208 flyleaf-v, reader 09's uncertain trace at (567,2895)–(606,2943). Both readers covered the inside cover on that scan. See [06 export rows 3932 and 4357](../../../06-text/spans.tsv).
- [24,429 export rows](totals.csv) include 73 lead rows in 05. The 50 opening probes, 58 additional wheel observations and foldout lead series are outside these totals. Local scan, panel, reader, line and order keys are distinct. Fifteen extra rows reuse an exact rectangle across readers. Every two-reader panel has at least one intersection. Even so, [four middle targets](../../../01-opening/paired.csv) on 5, 23, 38 and 53 are disjoint. Neither overlap nor count proves a common reading or page completion.

## Gap linkage

[3,952 filled fields](gaps.csv) include five explicit zeros, all in 04. There are 20,477 empty fields. Each link uses the same scan, panel, reader and line, moving one order in the stated direction. 3,941 have a neighbor without the explicit dispute flag. This tests indexing only. The width may refer to a smaller strip inside a window. Do not equate neighboring records with the two edges of the gap.

- Of 75 retained in 02, seven reader 09 following neighbors are only in [context](../../../02-plants/context-only.tsv), rows 126, 146, 147, 150, 152, 158 and 163. Use [strips](../../../02-plants/gap-strips.csv) for these and the rejected 50 px on 97, which is blank in the export.
- [05 rows 2054, 2068 and 2173](../../../05-labels/spans.tsv) have no next record in their run. On 172 [06](../../../05-labels/r06/batch3.md) gives endpoint estimates around x1251–1328 and x1051–1089. On 177 [07](../../../05-labels/r07/report.md) identifies G in prose. Preserve these values without constructing links across runs.
- [06 row 3048](../../../06-text/spans.tsv), reader 07 on 198 b.row.C order 4, is disputed. Exclude its 99 px from clear gaps. This applies to reader 07 only.

|Release|Direction and basis|
|---|---|
|[01](../../../01-opening/method.md)|Two preceding toward increasing x, reader 01 luminance cutoff 130.|
|[02](../../../02-plants/ledger.csv)|Following toward increasing x. Cutoffs 150 and 125 for 01 and 02, visual estimates for others including 08 lower bounds.|
|[03](../../../03-wheels/gaps.md)|Following in local order including downward. Projected estimates, 332 matching x only, 58 y only, one tie assigned y and three approximate. No arc-length inference.|
|[04](../../../04-foldouts/gaps.md)|Preceding on each local course, including reversed, curved and vertical paths. Visual, strip thresholds and box separations coexist. [650 explicit links](../../../04-foldouts/gap-context.csv) agree.|
|[05](../../../05-labels/gaps.csv)|04 and 08 preceding, others following toward increasing x. Visual estimates and nine lead luminance strips.|
|[06](../../../06-text/gaps.csv)|Preceding toward increasing x. 2,384 visual, 72 threshold windows and 233 reconstructed differences from reader 07 b/c, including the dispute. Suppression thresholds vary.|

## Repeated material, cues and corrections

These are source-reported cautions, without new image registration. **Group separation alone cannot establish independent development examples.** The suggested repeats on 75/77, 92/93, 118/119 and 166 versus 168/170 cross development group IDs. Keep suspected shared strips out of replication claims.

- [01](../../../01-opening/method.md) flags incidental layers, especially 57. Guide masks do not define exported exclusions. Two margin boxes on 55 extend beyond x2190. [Changes](../../../01-opening/changes.csv) correct 125 panel labels and omit 24 context entries.
- [02](../../../02-plants/report.md) describes 75/77 and 92/93 slivers and the opening on 99 toward 101. Readers 09, 10 and lead saw a prior suggestion for 99–101. [Provenance](../../../02-plants/provenance.csv) separates 178 context rows and 20 superseded on 94.
- [03](../../../03-wheels/exposure.md) flags possible cues on 122, 123, 124 and 126–132. Reader exposure is unknown. Treat 118/119, 122/123, 126/127 and openings on 130/132 cautiously. Fourth passes followed geometric targets.
- [04](../../../04-foldouts/folds.md) excludes secondary strips of 154/155 and 157/158. No exports enter x<100 on 155 or x<335 on 157. Backing on 156 remains unidentified. [Origins](../../../04-foldouts/origins.csv) retain two replacements for 153 reader 06 row 34 and a renamed B.upper run on 154.
- [05](../../../05-labels/report.md) records possible cue exposure for all readers, including the 165 naming issue and comparison on 179. Check 160/162 and [166/168/170 S](../../../05-labels/r03/report.md). Reader 03's x0 on 169 was clipped from −4 to 0. Seventeen run labels changed for order restarts. [Raw mapping](../../../05-labels/raw-map.tsv) preserves sources.
- [06](../../../06-text/handoff.md) has no exported boxes at x≥2590 on 186 or x<150 on 191. The source separates 22 context entries and preserves the earlier files for 05 c and 07 b/c.

## Reproduction and limits

Run `python3 10-checks/private/03/audit.py` from analysis/reconstruction. [Script](audit.py) checks the [manifest](../../../coordination/development-v1.sha256) against the assigned digest before the eight listed files, then checks the release files used by the script. 445 distinct paths including manifests passed. No upstream files, imagery, later releases or test materials beyond public partition and exclusion metadata are needed. Input counts use corrected submissions where supplied in 06 and include 04's original invalid row plus replacements before omission. Source and export row numbers count headers as row 1. The first run stopped with `ValueError: ('04-foldouts', '01', ['readers/01/spans.tsv', 'readers/01/spans2.tsv', 'readers/01/spans3.tsv'])` because the audit read the count field instead of the path in that ledger. Correcting the audit column yielded exit 0. The release was unchanged.
