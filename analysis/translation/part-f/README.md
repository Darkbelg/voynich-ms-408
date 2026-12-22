# Which parts are visible in 109 drawings?

[Observations](observations.tsv) give one judgement for each F specimen registered on scans 178–182, in order. **74 show developed blades and roots together, 23 chiefly blades, 9 chiefly roots and 3 remain open.** Only ten look like single detached blades. Nine of those are on scan 181. A comparison with the writing must allow for page and row, since the subjects are clustered.

| Scan | Both | Blade | Root | Other |
|---|---:|---:|---:|---:|
| 178 | 32 | 7 | 3 | 0 |
| 179 | 10 | 2 | 1 | 0 |
| 180 | 20 | 4 | 4 | 0 |
| 181 | 6 | 10 | 1 | 1 |
| 182 | 6 | 0 | 0 | 2 |

## Protocol

I used only the ID, scan and original pixel box from the [register](../labels/register.tsv), copied into [locators](boxes.tsv). F217 and F228 have no entries here. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png) and [late examples](../../parallel/review/late-guide/key.png) before the photographs. I checked whole pages, the lower portion of every box and closer views of uncertain junctions. I kept nearby writing in view to locate boundaries without reading or selecting on it. I had seen these pages in earlier visual work, including a separate study of leaf junctions. I consulted no prior judgements, names or transcription records.

I followed outlines through each junction, allowing unpainted blades. A substantial basal swelling, elongated taper distinct from the stem, or several clear forks counted as a developed root. A slender unbranched stalk, tiny spur or faint few lines alone did not. This is a judgement about the drawing. It cannot determine which part was used.

* **both** marks a visible connection or likely continuation between developed parts. **root** includes four bare bases and five with heads but no distinct blades. At [F148](F148.jpg) the pointed blue terminal form might itself be a blade.
* **blade** includes ten single blades on simple stalks, ten with slight basal development, one curved shoot and two with an obscured base. Compare [F177](F177.jpg) with the fine rays under [F142](F142.jpg) and [F157](F157.jpg). The latter two may be complete plants. Detachment cannot be proved from the end of a stalk.
* **other** covers [F221](F221.jpg), with uncertain orientation, and [F234](F234.jpg) and [F235](F235.jpg), with upper connections hidden by staining. Confidence is lower when ownership of overlapping parts, ink loss or distinctions between heads and blades affect the judgement.

## Photographs

Yale University Library, Beinecke MS 408, ordinary colour TIFFs retrieved 2026-12-18. [Source metadata with verified SHA-256](source.tsv) from the [index](../../../index.csv) and [source records](../../dictionary/10-review/corpus/sources.csv).

| Scan and overview | Local original | Yale |
|---|---|---|
| [178](178.jpg) | [100v and 101r](../../../images/178_100v_and_101r_1006249.tif) | [1006249](https://collections.library.yale.edu/download/tiff/1006249) |
| [179](179.jpg) | [101v, part](../../../images/179_101v_part_1006250.tif) | [1006250](https://collections.library.yale.edu/download/tiff/1006250) |
| [180](180.jpg) | [101v, part, and 102r](../../../images/180_101v_part_and_102r_1006251.tif) | [1006251](https://collections.library.yale.edu/download/tiff/1006251) |
| [181](181.jpg) | [102v, part](../../../images/181_102v_part_1006252.tif) | [1006252](https://collections.library.yale.edu/download/tiff/1006252) |
| [182](182.jpg) | [102v, part](../../../images/182_102v_part_1006253.tif) | [1006253](https://collections.library.yale.edu/download/tiff/1006253) |

[Locator script](locate.py) verifies the originals. [Base sheets](details.py) run left to right in registered order from the first number in the filename. [Larger crops](focus.py) take specimen numbers. [Assembly](publish.py) checks the [original observations](read.tsv) against every registered ID.
