# Key to the seven strips

Prepared 20 December 2026. Give readers only the [picture packet](blind/) with the illustrated guide. Keep this key and the [crosswalk](crosswalk.tsv) separate until readings are recorded. The codes conceal catalogue entries and work numbers. Readers can still recognize a page by sight, including its original foliation. The person who prepared the strips saw the first records while checking the source table and did no visual scoring.

The sample consists of every canister with exactly five rows in the primary [slot list](../../recipe-parallels/formulas/slots.tsv), including the two groups flagged uncertain. Each has slots 1 through 5. No name or plant assignment entered the selection or coding. No alternative arrangement was added. The historical claim that these drawings form a set of five ingredients remains open.

| Strip | Canister | Drawing numbers | Folio and local TIFF | Original |
| --- | ---: | --- | --- | --- |
| [P710](blind/P710.png) · [context](blind/context/P710.png) | 1 | 1–5 | [f88r](../../../images/161_88r_1037112.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1037112) |
| [P514](blind/P514.png) · [context](blind/context/P514.png) | 14 | 50–54 | [f89v2](../../../images/163_89v_part_1006234.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006234) |
| [P564](blind/P564.png) · [context](blind/context/P564.png) | 25 | 109–113 | [f99v](../../../images/176_99v_1006247.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006247) |
| [P463](blind/P463.png) · [context](blind/context/P463.png) | 28 | 126–130 | [f100r](../../../images/177_100r_1006248.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006248) |
| [P928](blind/P928.png) · [context](blind/context/P928.png) | 40 | 207–211 | [f102r2](../../../images/180_101v_part_and_102r_1006251.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006251) |
| [P334](blind/P334.png) · [context](blind/context/P334.png) | 43 | 229–233 | [f102v2](../../../images/181_102v_part_1006252.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006252) |
| [P813](blind/P813.png) · [context](blind/context/P813.png) | 44 | 234–238 | [f102v1](../../../images/182_102v_part_1006253.tif) | [Yale](https://collections.library.yale.edu/download/tiff/1006253) |

## Limits of the grouping

- P514 has a fold and very faint upper outlines, especially around D679. The lower extension on the right is connected to D984. A sliver of the next row below the writing is outside the targets.
- P813 has a large stain across the two leftmost upper forms. D815 is the long striped body nearest the vessel. D153 is the adjacent angular fan. The stain makes their upper attachments uncertain.
- On P334, D462 and D603 identify the two lower bodies at the left. The broad green area above them is difficult to partition. D467 lies at a darkened edge.
- On P928, the upper edge includes strokes of the row above. D548 lies on a fold and D251 lies beside the page edge. Check the context before attributing upper strokes to either one.
- Separating the five drawings by rectangular cutouts would duplicate some outlines. The strips retain one continuous view, its original orientation and native scale. The codes beneath the photograph mark the five body positions without imposing vertical dividing lines.

## Reproduction

The [builder](build.py) uses the existing Yale University Library ordinary colour TIFFs. The [index](../../../index.csv) has their SHA-256 values and original URLs. The index omits retrieval dates. No photographs were fetched for this packet. The crosswalk preserves the source boxes and adds the actual strip and context rectangles as half-open bounds in original pixels from the upper left. Context views are at half scale. Each full strip has a 96-pixel white footer. All seven photo regions were checked pixel by pixel against the TIFF crops using libvips subtraction. Every channel difference was zero.

Run `sha256sum --check freeze.sha256` here to check the source list, builder, crosswalk and 14 PNGs. The script `python3 build.py` reproduces them with the libvips CLI and DejaVu Sans Bold, including a regenerated checksum list. It uses Python's random sample with seed 40820261220 for the seven group identifiers followed by the 35 drawing identifiers in source order. The accompanying Markdown file is outside the checksum list.
