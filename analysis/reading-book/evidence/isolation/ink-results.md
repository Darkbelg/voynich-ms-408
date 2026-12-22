# Do reusable halves predict a visible gap?

**Keep the proposed cuts as leads.** In the 16 matched pairs where the previous book printed no space on either side of the comparison, both readers saw a clear gap at one target and one control. The target was wider in eight pairs and narrower in eight. This gives no general reason to add spaces or read the two pieces as separate words.

The [plan](../../../../analysis/reading-book/evidence/isolation/plan.md), [label tests](../../../../analysis/reading-book/evidence/isolation/tests.tsv) and [control selection](../../../../analysis/reading-book/evidence/isolation/controls.tsv) refer to the [frozen previous book](../../../../analysis/reading-book/evidence/arms/before.js.gz). Each half had to recur as a detached label and a bounded span of running text across four distinct witness scans. G13 stays expanded at one physical site, with tip tags pooled. [Controls](../../../../analysis/reading-book/evidence/isolation/controls.py) match the book’s two flanking G numbers and scan band. For instance, both readers question the last sign before the clear gap at [131064003](../../../../analysis/reading-book/evidence/isolation/blue4/1.tsv#L9). [The second reader](../../../../analysis/reading-book/evidence/isolation/blue4/2.tsv#L9) also distinguishes the wide body gap from a much smaller interval at hook height.

## Two readers per cut

The 42 reviewed cuts make **20 pairs and two unmatched targets**. Clear and close require agreement. Split keeps every disagreement open. Of 11 splits, six were clear versus doubtful, three clear versus close and two close versus doubtful. Unmatched targets 130070005 and 130099005 were split and clear respectively.

| Matched cuts | Target clear / close / split | Control clear / close / split | Target wider | Median paired difference |
|---|---:|---:|---:|---:|
| Through scan 134 | 3 / 8 / 2 | 1 / 8 / 4 | 10/13 | +4 px |
| After scan 134 | 1 / 5 / 1 | 0 / 4 / 3 | 2/7 | −4 px |
| All | 4 / 13 / 3 | 1 / 12 / 7 | 12/20 | +2 px |

Averaging the two estimates at writing height gives approximate widths. The 16 same-scan pairs divide 8–8 on width. Three pairs had a clear target and close control, one the reverse, seven both close and nine at least one split. Counting unanimous clear against all other outcomes gives four target-only and one control-only, two-sided exact sign test *p* = 0.375 assuming independent, exchangeable pairs. Several pairs share scans. Counting either reader’s clear call gives 7/20 against 6/20. These are exploratory comparisons.

## Two unmarked pairs to check

- On [f101v and f102r](../../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), [180103004](../../../../analysis/reading-book/evidence/isolation/latejoint1/locations.tsv#L5-L6) has a 16 px interval by both accounts, against 10 and 9 px after 180109004. The [first](../../../../analysis/reading-book/evidence/isolation/latejoint1/1.tsv#L5-L7) and [second](../../../../analysis/reading-book/evidence/isolation/latejoint1/2.tsv#L5-L7) observations support checking the division after the fourth location. The second reader leaves a possible continuation across the plant head.
- On [f70v](../../../../images/127_70v_part_1006200.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006200)), [127041004 and 127047004](../../../../analysis/reading-book/evidence/isolation/blue0/locations.tsv#L12-L20) reverse the result. Both readers give the target 8 px and call it close. They call the control clear at 17 and 12 px. Both agree on the flanking signs.

Run [compare.py](../../../../analysis/reading-book/evidence/isolation/compare.py) with Python 3 to rebuild the [42 records](../../../../analysis/reading-book/evidence/isolation/ink-results.tsv) and print paired counts. The batch and ink number identify the original locations and both reports under the [reader instructions](../../../../analysis/reading-book/evidence/isolation/task.md). The table retains both readings, coordinates and box distances separately. Paired outcomes and differences repeat on both rows, target first. [Yale source register](../../../../analysis/dictionary/10-review/corpus/sources.csv#L122-L181)
