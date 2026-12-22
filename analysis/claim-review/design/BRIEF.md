# Brief for the plan · MS 408 claim review

Written by the coordinator on 21 December 2026, before opening any MS 408 photograph for this review. It adds to [PROTOCOL.md](PROTOCOL.md), which was locked first (`PROTOCOL.sha256`). The goal is [VOYNICH-TRANSLATION-GOAL.md](../../../VOYNICH-TRANSLATION-GOAL.md). The writing in MS 408 stays uninterpreted.

## What was checked by script

- PLANTS.md holds 71 names. 86 drawings are assigned, 60 large and 26 small. The index has 372 drawings, 134 large (H) and 238 small (F, numbers 39, 217 and 228 unused). No drawing is missing from the record.
- The vessel tables hold 45 V rows and 22 X rows.
- 4,604 labelled or catalogued medieval pictures are on disk. For each working name `history/fresh-pictures.txt` gives the number that PLANTS.md does not already cite. *Astrantia*, *Menyanthes*, *Linnaea*, *Actaea* and *Aquilegia* have none. Moss, artichoke and cypress have one.

## Problems the plan has to solve

1. **The names were picked because they looked best.** Each came from a search through thousands of pictures and hundreds of earlier proposals. A wrong name chosen that way will also beat plants drawn at random. The project's own calibration (`analysis/medieval-plant-calibration/README.md`) found that with the true plant missing from the choices, a wrong one still scored 80 or more on 7 of 15 drawings. The coordinator proposes **decoy claims**: take about 30 labelled drawings from readable 14th and 15th-century herbals, hide the caption, and have someone who knows the true plant argue for the best *wrong* name among the other working names, with cited features, exactly as PLANTS.md does. Then send the true claim and the decoy through the same predictions, blind descriptions and line-ups as the MS 408 claims. The gap between the two success rates says what "supported" is worth.
2. **The features are used up.** PLANTS.md cites almost everything conspicuous. A prediction must use a feature that neither PLANTS.md nor the earlier notes mention, or be marked exploratory. Prediction writers must not see any MS 408 image or the descriptive columns of `voynich.tsv`.
3. **Captions.** Many comparison pictures carry the plant's name. Decide whether to mask names, and how to stop a reader from learning which option is the claim.
4. **Order test.** `tools/order_control.py` recovers the known relatives (M.873 with Wellcome 626, the three Dioscorides books, Florence with Pavia) at z above 25. `history/order-power.txt` shows that with 60 names on 134 drawings the test finds a true relative about 90 % of the time if every name is right, 60–98 % if a quarter are wrong and 20–77 % if half are wrong, less if leaves were rebound. So a failure says little unless the names are mostly right. The rule must be fixed before it is applied to MS 408.
5. **What can really be ruled out.** Physical placement (writing on another leaf), counts, sequence in a named direction, or a necessary plant part that is clearly contradicted. Most plant names cannot be excluded from a rough drawing. Do not set a quota.

## Means

- Workflow agents of the same model family, at most 14 at once and 1,000 per run. Two independent readers per drawing are affordable for all 372 drawings, all 67 objects and every diagram in question.
- `tools/look.py` cuts views from the ordinary Yale TIFFs and from the medieval pictures. `packets/drawings`, `packets/context`, `packets/pages` and `packets/grey` hold neutral views named only by drawing or scan number.
- Every agent transcript is kept, so which files each reader opened can be audited afterwards.
- Python 3.14 with Pillow, no NumPy in the system interpreter (`uv` can supply it). Do not write under `/tmp`.
