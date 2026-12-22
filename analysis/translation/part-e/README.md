# Drawn parts on ordinary Yale scans 178–182

[Observations](observations.tsv) cover all 109 supplied F positions. I found 59 with developed foliage and root, 37 with foliage alone or a slight root, 11 with root and no evident developed blade, and two indeterminate. Twenty-four calls have low confidence. These distinctions provide a test of references to plant parts. They establish no word meaning.

## Protocol

I opened the dictionary definitions, both illustrated sheets and the late guide at the outset. I fixed the [rule](protocol.txt) before this inspection. I used only id, scan and box from the [register](../labels/register.tsv), preserving them in [targets](targets.tsv). I inspected continuous sections of the photographs with neighbouring writing in view and revisited difficult joins at native size. I did not read or select on inscriptions. Coordinates are left, top, right, bottom from the upper left of each TIFF. No added positions for absent F217 and F228.

* **blade** means a leaf or spread of leaves with at most a slight basal stub, fine fibres or small tuft.
* **root** means a swelling, sideways stock or spreading system of root arms with no clear developed blade. A stalk or flower may be present.
* **both** requires both kinds of developed part. **other** leaves the nature of the upper part unresolved when neither a developed root nor a blade is clear.

The extent column describes the drawing. Among the 37 blade cases, 21 look like whole plants with a modest base, 12 like single blades and four like shoots with no certain complete base. Single need not imply deliberate detachment. Base denotes a dominant root with at most a stump or bare branching. Unclear covers obscured joins or uncertain structures.

Earlier exposure matters. I had previously inspected F144–172 and considered named comparisons for them. I also saw brief catalogue snippets for other parts of 178 during that work. I rescored from fresh views without reopening those reports, names, transcriptions or catalogues. I do not recall a prior identification assignment for 179–182. A check excluding 178 and another excluding low-confidence cases would be useful. Borderline size, stains at F234–235, the folds at F185–186 and shared outlines at F229–230 limit confidence. F207's green stalk extends into F208's rectangle. I followed its connection to the left-hand root.

## Photographs

The [archived source record](../../alternation/sources.tsv#L158-L162) gives 2026-12-18 for these five ordinary colour TIFFs from Yale University Library, Beinecke MS 408. [Source details and verified hashes](sources.tsv) · [input checksums](inputs.sha256).

| Scan and extent | Local and original |
| --- | --- |
| 178, 100v and 101r | [TIFF](../../../images/178_100v_and_101r_1006249.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006249) |
| 179, 101v part | [TIFF](../../../images/179_101v_part_1006250.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006250) |
| 180, 101v part and 102r | [TIFF](../../../images/180_101v_part_and_102r_1006251.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006251) |
| 181, 102v part | [TIFF](../../../images/181_102v_part_1006252.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006252) |
| 182, 102v part | [TIFF](../../../images/182_102v_part_1006253.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006253) |

[prepare.py](prepare.py) rebuilds the labelled overview sections from the TIFFs. [summarise.py](summarise.py) joins the [manual calls](decisions.txt) to positions and checks coverage and source hashes.
