# Blind leaf split · 2026-12-17

Use [split.csv](split.csv) by integer Yale order. Keep **all** test faces, panels, other captures, extracts and descriptions away from development until predictions are locked. Development includes administrative views and old material. It is not a claim that every scan carries writing. Never count multiple views as independent trials.

## Selection before viewing ink

Two fresh High assignments independently proposed selection and audited leakage. The lead reproduced the selection and applied the conservative overlap exclusions. No images, manuscript readings, earlier outcomes or model votes determined inclusion. Local inputs were the [Yale index](../../../index.csv) for [MS 408](https://collections.library.yale.edu/catalog/2002046), [panel metadata](../../../inventory/panels.csv) and only the scan and folio fields of the [pilot](../../ink-pilot/pilot.csv) and [reserve](../../ink-pilot/reserve.csv).

A group ID is G followed by its first scan padded to three digits. Take transitive unions over the numeric folio prefix of each panel, including both faces and every folio sharing a scan. Use the panel inventory for 165 despite the Yale side label. Merge these additional inclusive scan blocks for exposure risk or non-text views. These are conservative isolation groups and do not imply shared parchment.

- 001–004 include the page edge on the lining. 207–213 include flyleaf, cover and binding views.
- 099–102 include the opening onto another face. 121–124 include a possible exposed edge.
- 153–166 cover the uncertain neighbouring strip on 155, the large folded sheet and later reappearances of the edge of 160. 167–172 cover the uncertain strip on 170 and overlap on 171.
- 177–184 include the strip from 183 behind 181. Multi-folio unions already bind 125–128 and 129–132.

Quarantine every group touched by either earlier sample in development. Choose only groups consisting of a single numbered leaf with exactly two scans, wholly inside one range. This excludes ambiguous multi-leaf views even if unused. All 213 index image IDs and recorded TIFF hashes are distinct. Metadata cannot rule out unrecorded slivers, show-through, prior exposure elsewhere or similarity between separate leaves.

| Scan range | Eligible leaves | Test leaves |
|---|---:|---:|
|001–060|25|4|
|061–104|18|3|
|105–134|7|2|
|135–158|5|2|
|159–182|1|1|
|183–213|5|2|

The allocation gives the larger ranges more leaves and keeps replication in smaller ones where possible. Within each range sort the n eligible folio numbers ascending. For k slots use zero-based half-open slices [floor(i*n/k), floor((i+1)*n/k)) for i from 0 to k−1. In each, take the smallest SHA-256 digest of UTF-8 `MS408-blind-v1:` followed by the decimal folio number without padding or newline. Assign both scans to test. Keep every other scan in development.

The ranges sample illustrated and text-heavy parts by position. The metadata cannot certify usable writing, pictures or labels per leaf. Record actual types separately after lock, including absences and unclear cases. No substitution after viewing. No inference to excluded foldouts, an unobserved type or whole scans from sampled windows. The 14 leaves are the test units. Nearby leaves may share hands or subject matter. This is a fixed check within this reconstruction, not a random estimate for the codex.
