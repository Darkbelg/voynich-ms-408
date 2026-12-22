# Verification against the visual book on 20 December 2026 at 15:01 UTC

The [original audit](../audit.py) passed. I reran [the same comparison](../compare.py) on a fresh export after the book's [cup readings](../../../parallel/audit-cups.tsv) changed. The [24 changed sky entries](changed-sky.tsv) include two with unresolved marks. The original viewer keeps its earlier results. Compare sequences by their signs, since the table numbers can change.

| Measure | Original | Recheck |
|---|---:|---:|
| Current sky and zodiac entries accounted for | 3,251 | 3,251 |
| Complete occurrences used for exact matches | 2,830 | 2,830 |
| Distinct sky and zodiac forms | 1,296 | 1,295 |
| Distinct forms shared with large plant pages | 528 | 528 |
| Shared forms also found elsewhere | 445 | 446 |
| Shared forms absent elsewhere as whole groups | 83 | 82 |
| Of those, at least one firm occurrence on each side | 21 | 20 |
| Also absent elsewhere inside longer groups or across doubtful spaces | 11 | 11 |

Both passes compared 10,773 complete groups on 129 plant panels and 23,744 elsewhere, including 2,563 in the separate root and jar section. Four forms left the shared set and four entered. I verified the [same 11 sequences](eleven.tsv) survived both passes by comparing their signs. [Their positions](eleven-locations.tsv) include ink numbers and boxes in original pixels. None has two firm occurrences on each side. The rerun checks indexed recurrences. It cannot verify a translation.

The [register](sky-register.tsv) records 388 unresolved entries, 25 containing features, seven edge entries and one duplicate visible through a hole. [Readable portions](known-stretches.tsv) were searched separately. See [all per-section counts](groups.tsv), [panel coverage](pages.tsv), [control comparisons](controls.tsv) and [Yale image records](../../sources.tsv). The SHA-256 of the visual book export was `18f048936ee1eb1f91317eda0b77de604af54e1d6e7a31b631fb91c4f3f0f4a7`.
