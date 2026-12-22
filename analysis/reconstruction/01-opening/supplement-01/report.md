# Opening leaves · supplement 01

This is a separate development reading of Yale MS 408, scans 001–060. The original frozen release remains separate. Only positions from that release informed navigation. All new readings are from the local Yale TIFFs. [Originals and views](sources.md) links each local source, its Yale counterpart and the assigned native crops. [Provenance](provenance.csv) records the image IDs and checksums. No new external retrieval took place.

## Scope

All ten original readers returned at Low in their own contexts. The lead used High. There were no replacements or new contexts. Within each of seven batches every pair inspected identical rectangles in opposite order. Each reader saved separate reports before comparison. Resuming the same readers permits memory of earlier work. These are multiple descriptions of the same pixels. They provide no independent physical confirmation.

All 45 development surfaces with untraced rows received new bands in both B and C. The five with outstanding continuations, 011, 024, 028, 042 and 053, received B and further views. D also samples 001 and 002. In total 293 native crops gave 586 assigned inspections across 52 development scans. The eight reserved scans 007–008, 021–022, 033–034 and 059–060 are recorded as excluded only. No test images or observations were used. The [method](method.md) details the limits applied to surrounding context. Work on protected edges stops before possible adjacent material. The limits cannot identify show-through or the origin of a faint mark.

## What to open

- [Scan coverage](coverage.csv), [target positions](targets.csv) and [line envelopes](runs.csv) locate the work. [Original reader files](readers.md), [ledger](ledger.csv) and [assignment order](assignment.csv) preserve traversal and attribution.
- [New spans](new-spans.tsv) contains only supplement records, including explicit non-writing and uncertain intervals. All positions are original TIFF pixels from the upper left with exclusive ends. Reader bounds are estimates. All ten readers used the same gap convention, clear columns preceding the span in increasing x, with blanks for unmeasured gaps. No reader filled that field. [Thirteen separate probes](measurements.csv) show how apparent clear widths depend on the contrast setting.
- [Local comparisons](comparisons.md) and [25 checked landmarks](anchors.csv) trace the priority locations and conflicting cuts. [Run matches](alignments.csv) and [intervals](stretches.csv) retain unmatched and ambiguous portions. [Registration](registration.csv) follows individual records across overlapping views. These positions are candidates for comparison and should not be used to count signs or to reconstruct missing ink.
- [Uncertain or unfinished records](exceptions.csv), [crop contacts](edges.csv), [remaining selected areas](queue.csv) and [all areas outside the requests](outside-targets.csv) describe different limits. A crop contact may have another view. An unrequested region can include blank ground, art, a protected edge or a preceding release’s work. No surface has been marked complete.

## Results and remaining boundaries

The 70 reports contain 13,497 records in 1,441 local runs. They include 9,280 ink stretches, 253 isolated features, 2,688 blank intervals, 1,157 drawing intervals, 86 unreadable and 33 unfinished records. Two lower bounds exceeded the displayed area. The [adjustments](bounds.csv) limit r04 B16.3/4 to y970 from 977 and r06 D18.2/4 to y748 from 751 in the derived table only. Both report a clipped end.

Of the 9,533 ink and isolated records, 4,566 have full horizontal support from the partner including some in the same target, 108 have full support only via other targets, 4,747 have partial support and 112 have no matching readable box. These counts include overlapping descriptions. The geometric comparison can miss differently bounded observations and can pair nearby strokes falsely. Of 685 paired runs, 25 were checked at individual landmarks. Another 67 runs lack a reciprocal match. All four priority scans 005, 023, 038 and 053 have both readers at both requested locations. On 005 the two uprights near (1065,924) fall under different row numbers. On 038 the clipped trace at x1520 y870 continues into a low turn in D21, while the lower track stops short. See the [five comparisons and later boundary checks](comparisons.md).

Follow-up work can start with the following specific limits.

- On 003 the selected interior still has strips at y1320–1350 from x490 to 2580, and y1550–1580 from x470 to 2420. Faint ink in [G02](views/G02.png) near x528–640 y2840–2901 is unresolved. The offset ending around x2000 y3030 may form its own run. This face accounts for 62 unreadable records.
- On 009 the interval x400–1400 y780–835 lies outside the requests. On 010 a further strip remains at x645–2050 y970–1005. On 011, [r01 G06.3](r01/G.tsv) follows the low bodies below the target, beginning near x409 y845. [r02](r02/G.md) notes the upper lobes there. That is single-reader detail at the boundary. The discolored band at x545–573 y646–699 remains uncertain.
- On 012 check the clipped upper tips at y615 near x760, 1160, 1360 and 1980. On 024 the lowest left sweep below x880 y2460 is visible in B18 context only to the lead. On 028 use B22 and F29 for both sides of G15 before considering any join. On 044 the unreadable patch at x1204–1286 y841–896 remains in [r07 E](r07/E.tsv).
- Of 60 selected follow-up areas, 17 narrower or untouched rectangles on seven scans remain outside assigned targets. The [exact queue](queue.csv) includes thin strips and a protected cover edge. It is a selection, not the whole remaining manuscript. The broader complement has 1,037 rectangles. The 458 local edge contacts include repeats and later overlaps. Further review should use the source notes and registration together, especially where a later crop supplies context without a second full tracing.

## Integrity

The indexed sizes and hashes of the 52 originals were checked locally. All 293 unbordered native crops matched the original pixels. The supplement has its own `manifest.sha256`, covering the work here and the five public or source metadata files needed for navigation. The TIFF hashes remain in the provenance table. The original freeze is separate. No original release rows were appended or rewritten.
