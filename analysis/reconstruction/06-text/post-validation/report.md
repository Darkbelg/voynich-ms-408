# MS 408 · Post-validation reading of scans 187–190

All four faces carry dense writing. The four original readers filed separate accounts in the assigned opposite scan orders. They recorded **3,247 short spans**, including **151 separate entries** for side figures, tails, additions and isolated details. The register has 168 low-row anchors and one offset passage. All 169 locations have two accounts. There is no known whole row left unvisited within the available field. These counts describe the reading work. They do not establish units, production order, language, or an exact inventory of strokes.

| Scan and panel | Pair | Low anchors | Offset | Reader spans | Other entries included | Visual gap estimates |
|---|---|---:|---:|---:|---:|---:|
| 187 · 105r | 01, 02 | 36 | 1 | 766 | 38 | 41 |
| 188 · 105v | 01, 02 | 38 | 0 | 798 | 34 | 41 |
| 189 · 106r | 03, 04 | 47 | 0 | 844 | 42 | 215 |
| 190 · 106v | 03, 04 | 47 | 0 | 839 | 37 | 201 |

[Original TIFFs, Yale links and locators](source-links.md) · [SHA-256 and metadata](sources.csv) · [reader ledger](ledger.csv) · [assignment](assignment.csv) · [brief](brief.md)

## Reading the evidence

Use [spans.tsv](spans.tsv) with [provenance](provenance.csv), [the geometry guide](guide.md) and each reader's key. All coordinates refer to the unscaled original TIFF, upper-left origin, exclusive right and lower limits. The shorthand differs by reader. For example, a question mark in reader 03's sketch can denote a high arc. Counts of literal question marks would misstate uncertainty.

| Reader | Filed observations | Key and report | Hand records |
|---|---|---|---|
| 01 | [table](readers/01/spans.tsv) | [notes](readers/01/notes.md) | [187](readers/01/187.raw), [188](readers/01/188.raw) |
| 02 | [table](readers/02/spans.tsv) | [notes](readers/02/notes.md) | [both](readers/02/raw) |
| 03 | [table](readers/03/spans.tsv) | [notes](readers/03/notes.md) | [both](readers/03/raw.txt) |
| 04 | [table](readers/04/spans.tsv) | [notes](readers/04/notes.md) | [both](readers/04/raw.txt) |

The most consequential difference is on 187, x1590–2450 y1064–1259. Reader 01 continues line 10 into the upper part at right, leaving the low continuation as line 11. Reader 02 puts the upper part on its own and extends 11 from the left. The lower bowls give a plausible continuous level, while projecting stems also reach the high run. [Native context](plates/187-1005.png) and the [crosswalk](guide.md) retain both possibilities. The opening crossbar also has different counts depending on inclusion of the end loops. The [location notes](exceptions.md) describe these and the remaining uncertainties across all faces. Reader agreement does not add another physical witness.

## Measured limits

[Coverage](coverage.csv), [row windows](rows.csv) and [horizontal intervals](stretches.csv) separate paired, single and uncovered positions. Across the four scans 1,012 intervals have two windows, 1,090 have one and 47 small intervals within the approximate guide have neither. The largest of the latter is x1980–2017 on 188 row 31, beyond the visible upturn. The 21 px interval at x2273–2294 on 189 row 30 similarly follows the descending end. See [checks](checks.jpg). The others are at most nine pixels. These differences at the edges of estimates are retained. The [adjacent overlaps](overlap.csv) and [separate marks](other.csv) include regions that cannot be assigned uniquely. No broad box is evidence of a complete tracing.

[Field map](regions.csv) gives exact remaining rectangles outside detailed inspection. [Edge observations](periphery.csv) are lead-only where they fall beyond the supplied strips. The masked upper part of 188, the extremities of the support and any other exposed layer remain unassigned. Twelve first-row windows intersect the 188 mask. The foot fields contain a few indistinct flecks and curves. No additional clear sequence was found there. Faded portions, crossings, uncertain contacts and potential later additions remain unresolved at the locations in [exceptions](exceptions.md). There is no consensus substitution for those details.

All **498 reader gap values** are estimates to preceding ink on the left in increasing x. See [conventions](gaps.csv). Empty means unmeasured. No gap was derived from boxes. Separately, the lead measured [initial](lead-gaps.csv), [follow-up](extra-gaps.csv) and [last](lastprobe.csv) openings on 19-pixel slices. Of 170 selected intervals at grayscale threshold 151, 103 still passed the same positioning and width criteria at 167. The stricter criterion can detect texture or faint projecting ink. This sensitivity prevents treating any threshold as evidence of a division. The [lead sketches](lead/notes.md) are separate from the paired export.

## Release status

The original sessions recovered after delayed resumes. The assembly check caught two order restarts on 189. Only 11 continuation orders were advanced in the combined table. [Flags](flags.csv) and [execution notes](incidents.md) preserve all exceptions and interruptions. [Release check](release-check.txt) records the structural and offline checks. The SHA-256 manifest covers the files in this directory except itself. The four original hashes were verified at preparation. All work here is specific to the post-validation release. The earlier development exclusions and releases stand unchanged.
