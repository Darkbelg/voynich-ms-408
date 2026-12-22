> Retired automated study. The instructions and counts below describe the earlier experiment. Its proposed locations are disconnected from the active [visual dictionaries](../visual/README.md). Do not rerun it or reuse the proposed groups. The source manifest, ordinary colour overviews and independent layout notes remain available.

# Manuscript dictionary · First pass across the scans

[Comparisons](dictionary.png) · [Similar sets](sets.png) · [Scan view](scan.png) · [Source log](sources.csv) · [Editor](../README.md)

Open **Voynich Dictionary** on the desktop and choose **Manuscript**. Start with **Comparisons**. The other views are for checking the evidence. Nothing requires a vote to continue. Only a save in the editor records your decision. The earlier Board keeps its own numbered examples.

## What changed for reading

We can now retrieve the following two shapes without assuming where a letter ends. A useful next test is whether the surrounding forms stay the same when the tail, low hook or upper bar varies. These are working groups. Neither establishes a new letter or a translation.

**Group 799** has a raised loop with a low left hook and a thin descending tail on the right. [Compare the photographs](readings/detail.png) using the [panel coordinates](readings/detail.csv) and [independent notes](readings/new.md). The first two examples end lines just after a low angular arch. A terminal flourish on Group 64 would explain that. Panel 5 has more writing to the right, with a different preceding form. This weakens a strictly line-final explanation. Its lower hook might include a stroke from its neighbour. In panel 2 the short stroke looks separate and the upper curl looks open. I kept that example aside. The most useful future evidence would show the same configuration in mid-line with a visible gap on the left. The index includes eight candidates in this group.

| Panel | Number | Original coordinates | Evidence |
| --- | --- | --- | --- |
| 13 | 799 | 1125,2126–1159,2196 | [f1v, line 4](../pages/004-04.json) · [TIFF](../../../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077) |
| 14 | 813 | 2460,1990–2501,2090 | [f1v, line 5](../pages/004-05.json) · [TIFF](../../../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077) |
| 5 | 3738 | 1272,1758–1317,1843 | [f6v, R27](scan.png) · [TIFF](../../../../images/014_6v_1006087.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006087) |
| 2 | 24421 | 1857,656–1904,731 | [f43r, G8.8](../../../../images/085_43r_1006158.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006158) |

**Group 296** retrieves twenty small open cups. Compare [835–836](../pages/004-07.json) at 1763,2134–1813,2156 with [899–900](../pages/004-11.json) at 817,2500–864,2527 on [f1v](../../../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077). The two bends lack a clear bar above them. The old 595 guide on f1r contains both bends together. A lost bar or a low extension of the neighbouring form could produce a similar outline. The separate numbers preserve the option to compare one bend at a time. Ten f1r locations moved out of the provisional holding group. Saved assignments take precedence.

**337** stays in Group 13 with the inner arch unresolved. The [earlier photographs and disagreement](../pages/README.md) remain available. No cross-line interpretation is used. Overlapping ink can obscure an outline. No sequence continues across a line break.

## How much is covered

Two independent readers assessed the layout of all 213 exposures. See [A by scan](readings/ov-a.tsv), [B in reverse order](readings/ov-b.md) and the [overview sheets](overview/). Scans 1–2 and 207–213 show covers, flyleaves or edges without clear main text. An inside cover has later writing. Scans 3–206 have indexed locations. The final leaf, scan 206, has 64 candidates left aside as a separate passage. Several photographs overlap. For instance, compare the right panel of [156](overview/156.jpg) with the left panel of [157](overview/157.jpg). The totals below count locations, including repeated views, splits, joined forms and possible false detections. They cannot be used as sign frequencies.

| Source | Locations | In a working group | Held aside |
| --- | ---: | ---: | ---: |
| f1r, 24 lines | 682 | 602 | 80 |
| f1v, 20 lines | 314 | 300 | 14 |
| Other scans, image search with selected corrections | 129,163 | 91,170 | 37,993 |
| Total | 130,159 | 92,072 | 38,087 |

The first 996 locations were indexed individually. On f1v two readers saw an [unlabelled rectangle](readings/all.png) at 350,1670–2660,2980. [A](readings/a.md) and [B](readings/b.md) describe the ink separately. Three guided passes compared [upper](readings/v_index_top.md), [lower left](readings/v_index_left.md) and [lower right](readings/v_index_right.md) against the earlier dictionary. Their local numbers count from one within each line. These are several readings of the same pixels. G2.1 is the edge of a leaf and was retained in the map.

Scans 5–206 were searched photographically in the areas and orientations indicated by the [earlier map](../../09-structures/boxes.csv). No transcription supplied input strings or evaluation labels. The map influences which areas are found. Of 35,994 regions, 34,569 were the best-overlapping region of at least one result. In **Scans**, use **Map → No indexed match** to inspect the other 1,425. A hit can cover only part of a region. A missed area can include a drawing or an edge. Faint ink, rings, non-horizontal labels, rare forms and signs unlike those on the first leaf are especially vulnerable to errors. The search cannot establish a complete sign inventory. The original study files and their exclusions remain separate. This search has seen the full manuscript, so its outputs cannot serve as blind evidence for that study.

## How to use the uncertainty

**Similar sets** collects 37,917 unresolved search locations in 144 visual sets. The first view shows a single set per reference pairing. Open related sets to see other examples. The central samples come from different scans where possible. Grouping by visual similarity alone can gather unrelated strokes. A decision changes one location. **Held aside** also includes 94 individually indexed entries, 64 locations on the last leaf and 12 linked views of earlier unresolved Board examples. Each has two visual references. Other Board-only uncertainties remain on the Board.

**Groups** keeps the sixteen current lookup groups beside their closest comparisons. **Scans** can show one group on a single page. Clicking a tile opens the original surrounding lines with the coordinates. Small rotated previews follow the map's quarter turns, while enlarged context uses Yale orientation. **Lines** preserves the local order for f1r and f1v only. The numbers assigned by the search are addresses, never a reading order.

## Checks and reproducibility

The [source register](sources.csv) gives the institutional source, Yale image ID, original URL, project-relative file, dimensions, retrieval and verification dates and SHA-256 for each TIFF. Fifteen scans were already present when the full download began, including the newly restored f1v. See the [page register](../pages/sources.csv) and [earlier log](../../../opening-forms/loop-review/sources.csv). Fifty-seven were fetched directly. For 141, [archive-01](https://github.com/Darkbelg/voynich-ms-408/releases/tag/archive-01) supplied the identical Yale bytes after direct requests failed. The [archive index](../../../../archive-index.tsv) and [checksums](../../../../SHA256SUMS) identify each package. All originals in [images](../../../../images/) match the [project index](../../../../index.csv). Overviews and contact sheets are derivatives.

A small detector trained on 592 f1r examples was tested on f1v before including f1v in training. In the 13 supported groups, 246 distinct matches agreed in group and overlapped by at least 0.40 intersection over union among 256 detections passing the two-scale 0.40 score cut. There were 287 eligible f1v examples. [Results](check.txt) list the group, eligible count, hits over detections at 0.20, 0.40, 0.50, 0.60, 0.70, 0.80 and then all detections. These checks helped choose the thresholds. They do not measure performance across the rest of the manuscript. The model was weak on the rare returns. Group 1, 296 and 799 were outside the detector's classes.

The second detector used 879 locations from both sides of the leaf. The search used local contrast and two scales. [Packing rules](build.py) require scale agreement, score, margin, map coverage and a matching nearest group. On rotated and selected complex pages the score requirement increases. Scores are uncalibrated. The two return classes went to review. [Clustering](cluster.py) uses image features, size and model outputs, with 144 sets chosen for browsing. No set count estimates alphabet size.

The spot checks preserve the [early notes](readings/early.md) on [assigned](readings/random.png) and [held](readings/uncertain.png) and [later notes](readings/late.md) on [assigned](readings/late.png) and [held](readings/uncertain2.png). Each sheet has a CSV key by tile number. The readers saw unlabelled crops. A tick gives horizontal position only. The [selected comparisons](readings/chosen.png), [further sample](readings/checkset.png), [tails search](tails.csv) and [larger context](readings/around.png) were used to check specific matches. The [detail sheet](readings/detail.png) shows 174 × 150 pixel rectangles at double size. The wider context uses the same centres with 165 left, 185 right, 140 above and 165 below. For panel 2 the target is to the right of the initial search centre. The selection favours similar forms, so the resulting agreement does not prove that the forms are interchangeable.

[Review corrections](review.py) apply after search and retain the [initial rows](before-review.json). Of 74 links to earlier Board numbers, 45 met the overlap threshold and 29 were checked as narrower or partial views. The broad forms at 70 and 71 keep their partial views separate. [Atlas](atlas.json) rows store number, scan, original rectangle, proposal, two comparison groups, two reference numbers, region, clockwise degrees and rounded score. Coordinates use an exclusive right and bottom edge. The file also records group names, links, notes, manual comparisons and set membership. [Decisions](../decisions.json) remain the user's record.

The viewer needs only the [editor dependencies](../README.md). To reproduce the search in a separate project copy, use Python 3.12 with CPU PyTorch 2.16.0, NumPy 2.5.5, OpenCV 5.1.0, scikit-learn 1.10.0 and Pillow 13.0.0. Run from the review directory. Keep the saved model weights, raw results and initial set numbers for any later correction. Retraining or changing search order can change IDs. Never reuse live decisions against a renumbered result.

```sh
python corpus/check.py corpus/verify
python corpus/prepare_refs.py
python corpus/build.py corpus/raw
python corpus/cluster.py corpus/raw
python corpus/review.py
python -m unittest -v
```

[Training run 1](train.log) used 900 steps on scan 3. [Run 2](second.log) used 850 on scans 3 and 4. To regenerate raw proposals independently, use `python corpus/search.py corpus/locator.pt new-results 5 206`. The two sides of the leaf share handwriting and appearance. Testing on them cannot settle readings elsewhere.
