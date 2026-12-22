# Development v1 locked · 17 December 2026

Ready for 05 and 06. [SHA-256 inventory](development.sha256) · [exchange format](release-interface.md) · [visible comparisons](observations.md) · [release check](gate.py). No reserve examples, answers, images or private records used. This freezes geometric retrieval only. Two contextual comparisons support partial visual recurrences. Neither establishes a written unit or a reading.

## For 05

Use Python 3.9.6, NumPy 2.0.2 and Pillow 11.3.0 as installed. Run offline from 04-families. Keep query images, manifests and predictions under your own private directory. The query tool takes JSONL and writes a new file, refusing to overwrite. Run only on a fresh output name. The first command checks the release, the second is a usage example with filenames you choose.

```sh
shasum -a 256 -c development.sha256
python3 -B retrieve.py ../05-validation/private/queries04.jsonl ../05-validation/private/predictions04.jsonl --k 5
```

Supply one line per distinct query extent. Neutral syntax with a fictitious scan

```json
{"id":"q1","scan":999,"source":"neutral.png","box":[40,80,128,164],"angles":[0,180]}
```

* `id` unique, `scan` original scan integer, `source` image path relative to the query manifest. `box` in the supplied image, upper left, right and bottom exclusive. Omit box to use the whole supplied patch. `angles` are CCW degrees to apply to that patch, default [0]. Supply all prescribed turns without inspecting predictions. If using a preturned view, supply its display coordinates and zero additional turn. For circular and oblique passages prefer an actual turned strip with an inverse map retained privately. Keep the original query location and split decisions. The code only ranks given extents. It cannot infer the intended location or automatically segment a page.
* Each query turn is scored separately. Keep misses, ties, controls and disagreements under the previously fixed test rules. No expected answer, manuscript label, page category or learned example required. The only metadata exclusion uses the linked-scan group. Use k=5 for the comparison panel, or the pre-existing protocol's list length. A single k does not imply acceptance. No threshold or trained calibration. Do not select the best turn or segmentation after seeing answers.
* Output JSONL by query_id and query_angle with ordered hits, exact original pointers, rect, orientation, score, residuals and group exclusions. `flat` means no positive filtered contrast, `outside` means an invalid rectangle and `no_eligible_hit` means no admissible candidate. Unreadable files or malformed manifests stop the run, so verify all expected query IDs and turns. Do not reuse partial output.
* For an existing index entry supply e.g. `{"id":"b-s014-001-0-116@58+3","turns":[0,180]}` instead. These are **extra** quarter turns of a stored measurement. [Tested development queries](development/queries.jsonl) include an external box at the end. [Expected output](development/ranked.jsonl) was generated with `python3 -B -W error retrieve.py development/queries.jsonl development/ranked.jsonl`. No new output belongs in the frozen tree.

## Retrieval rule

[Builder](build_index.py) measures every submitted 02 trace cell and site, plus all 03 single runs, adjacent pairs and triples, including alternate views. Use actual turned pixels with no reflection. For runs, from the first to last projected column take 48 pixels above and 36 below the rounded interpolated guide at the midpoint, clipped to the view. Ring seams wrap. The source rectangle points to core ink and can be much smaller than the compared strip. See [geometry](release-interface.md).

[Search](retrieve.py) uses 8-bit Pillow luminance, radius-12 box mean minus radius-1 box mean minus five, clipped at zero, then a bilinear 16 × 16 resize. On preindexed cells and runs filter the whole view before taking the window. For a supplied external crop or 02 site, rotate the crop with bilinear interpolation and mean-grey fill before filtering. The border effect matters. Rank by cosine of the two flattened grids minus 0.09 times absolute log2 aspect-ratio difference. Round to six decimals and break exact ties by stable ID. Scan the entire eligible matrix. Skip the query's linked group and accept at most one hit per other group, conservatively rejecting same-scan neighbours and other independent examples too. [Split metadata](../coordination/split.csv) supplies group numbers only. Incidental repeats and non-writing can remain. No independent counts. Reader notes, chosen comparisons and viewer metadata never enter this score.

A [white-margin check](padding.py) withholds an otherwise eligible candidate when at least 16 luminance-255 pixels fall inside the rectangle plus the clipped 12-pixel filter margin or the rectangle exceeds the stored flank. This was added after the 14r failure documented in [observations](observations.md). [First scores](development/results.jsonl) and the [prefilter code difference](prefilter.diff) are retained. The final pool applies the filter to index targets only. Inspect unpadded query pixels when available. External patch edges, faint marks and neighbouring lines can still dominate. Context, absolute size, colour, small gaps and local contrast can be lost. Tiny aspect differences can reorder ties. A high score is a request to inspect.

## Accounting and release limits

All 181 scans are represented. Of 916,327 measurements there are 176,338 cells, 229 sites, 257,541 single runs, 246,422 pairs and 235,797 triples. Sizes overlap. A zero-length or missing hypothesis does not prove blankness. Raw [coverage](development/coverage.jsonl) and [losses](development/losses.jsonl) account for every submission, without enlarging [01 layout coverage](../01-orientation/development/coverage.csv) or [02 close coverage](../02-components/development/coverage.jsonl).

* 169,138 initial target exclusions by primary reason include 95,347 narrower than 10 px on either axis, 20,448 with maximum grid value below 10, 99 flat, 23,371 alternate exposures or fits, 11,916 overlapping runs, 8,900 orientation warnings, 4,885 possible repeats, 2,983 unresolved cells, 943 linked cells, 17 illustration crossings and 229 query-only sites. Further white-margin losses total 44,279. **702,910 eligible targets across 174 scans** remain. 1, 209, 210 and 213 have no 01 passage. 207 has only repeat warnings. 211 and 212 have unresolved views. Unranked extents remain addressable. The one-per-group rule applies at search time.
* [02](../02-components/development-ready.md) omitted 4,955 off-frame cells upstream. [03](../03-boundaries/development-ready.md) reports 26,580,772 strong mask samples outside primary core runs and 16 no-guide views. Fixed windows can cover some such ink. No claim to exhaustive faint or covered writing. The [join](joins.py) found 449,045 same-parent cell to single-run rectangle intersections. 44,685 cells lack a core intersection. All non-spiral single runs intersect a cell. Four paired fields lack both kinds of pointer. All 55 reader intervals intersect cells, 28 lack core intersections, as expected for many gaps.
* The [viewer exchange](release-interface.md) covers 281 query turns after removing the two external demonstrations. 70 are withheld from suggestions. Of 1,055 directed suggestions, 12 have paired comparison checks, counting controls. [Selection](select_queries.py), [context crops](context.py) and [viewer export](viewer.py) are separate from retrieval. Results and directional judgments are distinct. All source data come from the [local Yale archive](../../../images/) and [indexed originals with URLs and checksums](../02-components/development/sources.jsonl), [Yale collection](https://collections.library.yale.edu/catalog/2002046).
* [Gate](gate.py) passed, including upstream input hashes, group exclusions, all totals and membership, coordinate lookup, source and note availability, and pixel recovery on a box, ring, partial arc and spiral. This is a geometry and exchange check. Generalization remains for 05 to score.

Keep these development files immutable. Only after 05 scored.md, 01 all-ready.md and the 02 and 03 all-ready.md releases will 04 extend to all data in a separate version.
