# The four groups by the diamond and the four figure passages

24 December 2026 · [Question and fixed positions](plan.md) · [Area register](areas.tsv) · [Every comparison](matches.tsv) · [All eight orders](orders.tsv)

**None of the four short inscriptions occurs as a complete run in any of the four text blocks on f85r2.** That leaves no basis here for assigning a shared name or reading direction. The test addresses a particular prediction under [R5](../../../../HYPOTHESES.md#ranked-assumptions). A separate explanation could use other wording or refer to the much larger circles.

## What was compared

The [earlier ring review](../../../parallel/rings/README.md#L13) places four short groups around a diamond on the nine-circle spread. Their [indexed boxes](areas.tsv#L2) distinguish them from the other short inscriptions. Positions below follow the photograph clockwise. Nothing fixes a reading direction.

| Scan 158, middle left view | Original pixel bounds | Ink numbers | Comparable positions |
|---|---|---|---:|
| [Top](../../../parallel/index.html#158/4/158095001) | x2034–2109 y4476–4539 | 158095001–003 | 3 |
| [Right](../../../parallel/index.html#158/4/158097001) | x2177–2245 y4620–4662 | 158097001–003 | 3 |
| [Bottom](../../../parallel/index.html#158/4/158098001) | x2012–2106 y4734–4779 | 158098001–003 | 4 |
| [Left](../../../parallel/index.html#158/4/158096001) | x1896–1968 y4628–4686 | 158096001–003 | 3 |

The [bottom inscription](../../../parallel/review/ring-4/compare.tsv) includes two parts under 158098003. A [reader](../../../parallel/review/ring-4/2-read.tsv) retained an alternative if a fine link has faded. The search uses the current assignment without resolving that disagreement. The [earlier audit](../../../grounding/bull-test/audit.md#L13) warns that connecting the top inscription directly to the left one in file order produces a misleading apparent match.

On the [back of the foldout](../../../../inventory/panels.csv#L169), the [earlier coverage check](../../../dictionary/10-review/visual/checks/156.md#L5) distinguishes four groups of lines, the inner ring and the outer rim. I compared whole runs throughout all four blocks, excluding the two rings. This gives a caption every opportunity to appear at a different point in each block. The numbers are working segment identifiers in the visual book.

| Scan 156, panel 1 | Segments | Comparable runs / total | Any whole match |
|---|---:|---:|---:|
| [Top](../../../parallel/index.html#156/1/156070001) | 70–74 | 19 / 19 | 0 |
| [Right](../../../parallel/index.html#156/1/156075001) | 75–79 | 27 / 28 | 0 |
| [Bottom](../../../parallel/index.html#156/1/156080001) | 80–85 | 25 / 25 | 0 |
| [Left](../../../parallel/index.html#156/1/156086001) | 86–91 | 32 / 34 | 0 |

All four rotations and their reflections therefore lack even one known placement. Unresolved runs at 156078023–027, 156087025–028 and 156088007–010 could change the right and left results alone. Keeping the current divisions, resolving those three alone could never produce a complete four-way match. Other signs, altered boundaries, or an independent indication of a specific explanatory passage would warrant a new comparison.

## Reproduction

Run `python3 -B analysis/reference-plan/second/folds/check.py` from the repository root. The [script](check.py) uses the [shared inventory](../../../parallel/inventory.cjs) on scans 156 and 158 alone. It verifies the [current assignments](../../../dictionary/10-review/visual/symbols/current/locations.tsv), [runs](../../../dictionary/10-review/visual/symbols/current/words.tsv), aliases against excluded locations, split positions, variants, keys and holds. Joined positions count once. G13 stays whole. Broad groups are compared with variants pooled, retaining run boundaries including possible ones. The comparison uses the working index rather than a new reading of either photograph.

[Scan 158, cropped view 4](../../../parallel/rings/85v-86r-4-middle-left.png) · [Yale 1006231](https://collections.library.yale.edu/download/tiff/1006231) · [Scan 156 book data](../../../parallel/index.html#156/1) · [Yale 1006229](https://collections.library.yale.edu/download/tiff/1006229) · [Archived source records with hashes and dates](../../../dictionary/10-review/corpus/sources.csv#L157). The original TIFF of scan 156 was absent from the local images directory at the time of this index check. The comparison runs offline without it.
