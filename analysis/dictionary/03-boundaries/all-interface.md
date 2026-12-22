# Combined 03 exchange

Use the first section of the [development interface](interface.md) with the following additions. Paths in JSON resolve from 03-boundaries. [01 regions](../01-orientation/all/regions.csv), [scan ledger](../01-orientation/all/scans.csv), [layout coverage](../01-orientation/all/coverage.csv) and [ring windows](../01-orientation/all/rings.csv) now include every scan. The frozen development files form a byte-identical prefix of each combined JSONL. New records follow them. Join by IDs and original coordinates.

* [Relations](all/relations.jsonl) keep the same guide, run and gap fields. The extra spiral is still a second fit of the same location. For [close observations](all/close.jsonl), view edges are measured in the displayed PNG, before trimming. On s134-011 add 3187 to those u coordinates for 01's parent transform. For the automatic runs add 54 first. The new uncertain_colour_edge flag warns when the reader explicitly measured up to or through colour. A false value offers no assurance of a clean edge.
* [Boundary coverage](all/coverage.jsonl) is a ledger of frame defaults and overlapping region observations, not the disjoint 01 layout. Reserve rows add layout_state at region level. Seven keep state obscured. [Exceptions](all/exceptions.jsonl) describe all locations without a guide. No missing row implies blank support.
* New records intersecting obscured sites give obscured_sites keyed by ID with the original caution rectangles. A core run whose source box intersects one gains occlusion-risk, even in a larger neighbouring view. The whole region remains visible. Neither the flag nor a missing flag identifies which individual pixels were lost. The frozen iterator returns flagged material for comparison. Check state, flags and the whole candidate's context before treating a gap as clear.
* [Repeated views](../01-orientation/all/repeats.csv) retain repeat_of. Five new fragments add reference_blocks, including the lower blocks for R2 and R3. The 05 local R1 reference 170 is among the three fragments now pointing to s157-005. Do not mask an entire reference block or count these as separate occurrences. [Physical contexts](../01-orientation/all/physical-repeats.csv) and [limits](../01-orientation/all/overlap.md).
* Two unresolved boxes retain a clipped_alternative object from [arcs.csv](../01-orientation/all/arcs.csv), with view rebased to 03. Scalar CSV values are strings. Use the [01 display map](../01-orientation/all-ready.md) for these secondary views. White pixels outside the source window have no evidentiary value. No extra guide or occurrence for these companions. The three continuous partial ring windows are separate from these two clipped box projections.

For the combined data pass the file explicitly. The frozen CLI still defaults to development. The example compares a single projected run to its merged neighbour.

```python
from spans import observations, spans
for record in observations('all/relations.jsonl'):
    if record['id'] == 'b-s197-001':
        for size in (1, 2):
            for item in spans(record, size, include_alternates=True):
                if item['id'].startswith('b-s197-001-0-109@1150+'):
                    print(item)
```

Reproduce from 03-boundaries with the frozen development and integrated 01 inputs in place. Run `python3 -B integrate_boundaries.py`, `python3 -B new_notes.py` and `python3 -B verify_all.py` in order. The first step calls the original [extract.analyze](extract.py) on the 32 additional scans only. Only provenance and caution flags are added. [Manual measurements](reserve/readers) are separate from the machine proposals. The [combined checksums](all.sha256) include the frozen development manifest.
