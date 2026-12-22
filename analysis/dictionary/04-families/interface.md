**For manuscript data use [development v1](release-interface.md) and [the lock](locked.md). The artificial draft below is historical.**

# 04 · Visual retrieval interface · draft 0.1

17 December 2026. Artificial data only. Paths below are relative to this folder unless stated. No release yet. Do not send examples, answers or query data to 04. Team 05 will run the frozen query locally after `locked.md` is published. Only the public interface is needed now.

## Exchange

Planned public files in `development/` and later, separately, `all/` are `occurrences.jsonl`, `matches.jsonl` and `losses.jsonl`. UTF-8, one JSON object per line. Join on stable IDs. Do not count lines as distinct forms. The synthetic equivalents will be in `demo/index/` and `demo/results.jsonl`. Fixture scan numbers exceed the manuscript range.

Example input to the index or query, with a synthetic image path relative to the input JSONL file

```json
{"id":"test-a","scan":901,"image_id":"mock901","panel":"mock","source":"a.png","box":[10,10,42,42],"context":[0,0,120,64],"angles":[0,180],"basis":"both views retained","scale":"window","parents":["span-a"],"alternatives":["cut-b"],"uncertainty":["endpoint"],"group":"g901","support":[]}
```

* `id` identifies one proposed extent. `scan` is an integer, `image_id` a string, `panel` a location label. `source` points to the original. `box` and surrounding `context` are half-open original pixel rectangles [x0,y0,x1,y1], x right, y down. No cropping to panel bounds.
* `angles` lists CCW display degrees, `basis` records why. Report each query angle separately. No inferred order. Preserve upstream geometry, inverse maps and evidence by reference for curved views.
* `scale` is a descriptive extent, never a character count. `parents` links enclosing IDs, `alternatives` links competing extents. `uncertainty` lists unresolved issues. `group` links potentially repeated exposures. `support` lists shared physical ink IDs only if completely mapped across views, otherwise []. These fields describe locations, not labels for matching.
* Occurrences retain input metadata and add view and indexing diagnostics. Losses include ID and reason. Each result names `query_id`, `query_angle`, `status`, ordered `hits` with `id`, `angle`, `score` and difference diagnostics, and suppression counts. Similarity is a retrieval aid. No family membership follows from rank.

Upstream adapters and definitions for actual ink will follow 01, 02 and 03 development releases. Join by scan and original ink location, retaining unmatched rows and competing spans. Viewer should resolve hit IDs to occurrence metadata and show the source and neighbours, with image orientation and uncertainty. A query may supply a new source box without any training ID, class or expected match. No simulation of held-out observations is required from 05.

## Running the prototype

Use Python 3.9.6 with Pillow 11.3.0 and NumPy 2.0.2 as tested locally. From this directory, choose a **new** output directory or filename. There is no network step.

```sh
python3 -B synthetic.py another-demo
```

This generates fixtures, builds the index, queries it and checks the cases described in [methods.md](methods.md). To use the two operations separately on the supplied [inputs](demo/input.jsonl) and [queries](demo/queries.jsonl) run

```sh
python3 -B matcher.py build demo/input.jsonl another-index
python3 -B matcher.py query another-index demo/queries.jsonl another-results.jsonl --k 20
```

These commands operate on the specified manifests only. The prototype has no split enforcement. Do not use it on research data. The default limit is five hits per query view. Use distinct stable IDs across datasets, except to query an existing occurrence by supplying its same record. Input paths are resolved relative to their manifest and rewritten relative to the output occurrence file. Each input must have a unique ID, a readable local image and the fields above. Angles must be distinct in [0,360). Use one input per proposed extent, including rival cuts. Preserve links both ways when known. A shared `group` alone never proves correspondence. Empty `support` means no complete registration. Do not populate it with guessed features. No query needs an answer, a dictionary lookup key, or a proposed reading.

* [Occurrences](demo/index/occurrences.jsonl) include failures with empty `views`. Within each view, `offset` addresses a row of [vectors.npy](demo/index/vectors.npy) for storage only. `turned_size` is [width,height], `grid_box` is the scaled content rectangle on the 32×32 grid. `paper` and `peak_darkness` are greyscale intensities before normalization. [Losses](demo/index/losses.jsonl) have `angle` null for a rejected extent or numeric for a failed view. Invalid structure, duplicate IDs and unreadable files stop processing.
* [Results](demo/results.jsonl) have one record per query turn, or one with a null angle for a rejected extent. `view` gives query diagnostics. A `ranked` status means only that an eligible neighbour was found. Other states are `no_eligible_hit`, `no_dark_contrast`, `noninteger_coordinates`, `outside_context_or_frame`, `invalid_angles`, `missing_exposure_group`. Report these as losses. Do not infer blankness from the search.
* Each hit carries the winning display angle, `turn_scores` pairs [degrees,score] for every indexed turn of that candidate, and `query_excess` and `hit_excess` for the strongest positive difference in each direction. These are null or objects with zero-based grid `xy` and normalized `excess`. They are prompts for source inspection, never original coordinates. `exclusions` gives candidate ID, angle, reason and the conflicting ID (`against`). `suppressed` counts these by reason up to the stopping rank. Neither field counts unvisited rows.
* For 06, self-query results will use occurrence IDs on both ends. In the demo alone `new` is an out-of-index query in [queries.jsonl](demo/queries.jsonl). Keep result directions distinct. For 05 the intended contract is a read-only index plus fresh manifests and a new local results file. Final parameters, adapters and tested instructions must accompany the lock.
