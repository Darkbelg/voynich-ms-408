# How to audit this survey

## Selection and independence

The unit of work was a Yale scan record, in index order. There were no replacements or exclusions. The [visual assignment](assignment.md) specified a full-frame survey, original-scale details beginning with continuous writing and contrasts elsewhere. Ten readers started with separate contexts, the assignment and original images, with no supplied alphabet or readings. They chose their own detail boxes. Overlaps were assigned before their readings. The lead had prior knowledge and selected additional examples after reviewing images. The comparison with published conventions and edition headers was made separately from the fresh readers. The transcripts were never input to the image detector.

A reader's box can contain a block, a series of related labels, an entire annulus or part of a margin. Small excerpts can include neighbours outside that box. Read the narrative with it. Entries can overlap, especially in a diagram. Reader IDs are the two-digit file number and line in the original TSV. A repeated observation is not a second occurrence. Different record counts often reflect how a reader grouped a block.

| Reader | Index orders | Extra independent scan | Survey and details | Status |
|---|---|---|---|---|
| [01](readings/01.tsv) | 1–24 | 114 | third scale and native samples | done |
| [02](readings/02.tsv) | 25–48 | 206 | quarter and native samples | done |
| [03](readings/03.tsv) | 49–72 | 121 | quarter, third on foldout, native samples | done |
| [04](readings/04.tsv) | 73–96 | 3 | quarter and native samples | done |
| [05](readings/05.tsv) | 97–120 | 175 | quarter and native samples | done |
| [06](readings/06.tsv) | 121–134 | — | third and native samples including rotations | done |
| [07](readings/07.tsv) | 135–154 | 185 | third and native samples | done |
| [08](readings/08.tsv) | 155–166 | — | quarter to half, foldout tiles and native samples | done |
| [09](readings/09.tsv) | 167–182, 207–213 | — | third or half, tiles and native samples | done |
| [10](readings/10.tsv) | 183–206 | 137 | quarter and native samples | done |

Ten subagents started. The session roster showed all ten running concurrently with the lead. All ten completed and none failed. That records overlapping agent sessions, without measuring simultaneous computation.

For 01 the first validation reported `AssertionError` on scan 114. The reader corrected 56v to 57v against the index and the check passed. The agents worked independently of each other but share a model family. This is AI visual review. It does not replace paleographical review by people working independently of the model.

## What each record establishes

- [Scan register](coverage.csv) retains Yale label, dimensions, identifier, source path, URL, byte count and hash from [index.csv](../index.csv). No fresh digest comparison was needed for this survey. The automatic counts are for the whole frame, including mounts, edges and paintings. There is no completed stroke census.
- [Panel map](panels.csv) gives approximate navigation boxes. The lead inspected foldout compositions, then consulted [Zandbergen’s page index](https://www.voynich.nu/folios.html), [quire 15](https://www.voynich.nu/q15/), [quire 17](https://www.voynich.nu/q17/) and local ZL comments. The source label remains intact. Scan 165 carries the folio number and conventionally maps to f90v2. Scans 127 and 128, 131 and 132, 171 and 172, and 181 and 182 show distinct portions. We found no reason to remove a whole frame as a duplicate. Visible slips of adjacent leaves and writing seen through openings can duplicate material.
- One wide illustrated field can cross a physical crease. The map keeps diagram fields together on 68, 70 and 72. Its notes and the regional records describe folds. For 101r the two sides of the fold share a text block and carry local L/R suffixes. The two 101v views are indexed together in each edition. On 158 the upper row of physical panels is 85v2, 86r4, 86r6 and the lower row 85v1, 86r3, 86r5, following the ZL diagram. They share the edition key fRos. Use the readers’ nine-circle positions for the drawing. Panel counts include objects and subdivisions, so they cannot be used as leaf counts.
- [Panel review](panel_review.csv) joins rectangles by positive area of intersection. It is a finding aid. An overlap is no proof that every stroke in the resulting panel was examined. Readers give their own provisional panel names in [regions.csv](regions.csv). Conflicting assignments remain visible. Rectangle order is left, top, right, bottom from the unturned TIFF, right and bottom exclusive. Click an example in the viewer for native pixels. The overview is a reduced JPEG.
- [Outside cited details](outside_details.csv) is the exact complement of the visual readers’ exemplar rectangles within each panel, split into non-overlapping rectangles by horizontal bands. It includes blank space and drawing as well as writing. It does not mean nobody looked at the area. Conversely, an example box does not certify every stroke within it. No reader claimed an exhaustive inventory of faint traces, individual strokes, every label or every angle at full resolution.
- [Separate review](separate.csv) retains numbering, margins, isolated or uncertain marks, binding material, zodiac labels, the mixed final page and a text search for possible changes. A row is a candidate for inspection, never a date or assignment to a later hand. Near-invisible additions may be absent from every list. The [form inventory](inventory.csv) is a curated set of comparisons linked to boxes. Its entries overlap. More than one entry can apply to the same ink. Forms omitted from that short list remain in the regional observations.
- [Edition index](edition_index.csv) gives unmodified byte ranges and one-based starting lines under each matching page header in [ZL 3b](../handoff/sources/ZL3b-n.txt) and [IT 2a](../handoff/sources/IT2a-n.txt). The viewer shows from that header through the byte before the next header, comments included. No folding of apostrophes, apparent spaces, uncertain spaces, alternatives or markup. This is a page-level comparison. A displayed block is not a coordinate alignment. IT has no corresponding fRos or f116v heading. Missing a heading says nothing about whether ink is present.

## Automatic traces and alternatives

[Detection](detect.py) reads all TIFF pixels. At each point subtract the green value from the mean green value in a 55 × 55 neighbourhood. Keep eight-connected components at contrasts of at least 32 and 54, with at least twelve pixels per recorded component. The thresholds are exploratory. Each darker core sits within one lower-contrast component. The [trace tables](traces) record bounding boxes as x, y, width, height, area in pixels, parent ID and number of retained cores. IDs are local to a scan and contrast. The colour rule favours brown and dark edges. It loses faded strokes, can join touching writing, and does not isolate lettering from coloured surfaces, damage or drawings.

[Shape search](cluster.py) uses only lower-contrast components with area ≥45, width 6–165, height 8–155 and fill ratio strictly between 0.06 and 0.92. It scales each mask into a 12 × 12 grid, appends the two natural log size ratios to 28 px multiplied by 1.6 and fits 96 k-means centres to every eighth eligible component in scan order within each frame. The arbitrary centre count limits browsing effort. There is no rotation correction or typological interpretation. The closest two centres and Euclidean distances remain in each trace file. [Three examples per centre](shape_examples.csv) come from distinct frames. The unfiltered plates [1](shapes-1.jpg), [2](shapes-2.jpg), [3](shapes-3.jpg), [4](shapes-4.jpg) expose the many poor matches. In the catalogue, a decimal key gives centre and example rank. The visual note can describe neighbouring strokes visible in the crop as well as the component. Named boxes are [direct selections](details.tsv). Both selection routes are biased towards legible examples.

For instance the pair of tall posts in the f77r bathing label is component 10487 in [139](traces/139.csv). It splits into seven retained dark cores. The oval and linked pair close by survive individually. On [018](traces/018.csv) the pale long rail over the opening line cannot be followed as a single component and part of the writing merges into the flower. These are concrete failures of counting connected patches as characters.

## Regenerating the derived files

All commands use the project root and overwrite derived files only. The image pass used Python 3.9, Pillow, NumPy 2.0.2 and opencv-python-headless 5.1.0.95 in a temporary dependency directory. The supplied viewer works locally with no Python installation. Keep its folder structure. Run the scripts only to rebuild. Changing clustering settings requires rereading the decimal examples before reusing the descriptions.

```sh
cache=$(mktemp -d)
python3 inventory/detect.py "$cache"
python3 inventory/cluster.py "$cache"
python3 inventory/panels.py
python3 inventory/assemble.py
python3 inventory/gaps.py
```

The previous handoff inventory is a historical snapshot. All new work is under this directory.
