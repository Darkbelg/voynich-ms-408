# 03 · Development interchange · 17 December 2026

This section supersedes the synthetic draft below for manuscript data. Use [release and limits](development-ready.md) and [reader comparison](observations.md). Paths in JSON resolve **from 03-boundaries**. IDs are strings, scans integers, source rectangles [x0,y0,x1,y1) with x right, y down, ends exclusive. Use original ink location when comparing views. The [01 region IDs](../01-orientation/development/regions.csv) provide a stable link to the original, display transform, basis, alternatives, supporting notes and exposure warnings. [Yale index](../../../index.csv) has the original URL and checksum for each image_id. No reading order assigned.

## Search

[spans.py](spans.py) streams primary band extents. From here run `python3 -B spans.py s157-005 1` for individual runs, or `python3 -B spans.py s157-005 2` for adjacent pairs. The CLI intentionally includes flagged alternatives for inspection. Use the Python iterator for the conservative default.

```python
from spans import observations, spans
for record in observations():
    for candidate in spans(record, 2):
        if candidate['id'] == 'b-s157-005-0-94@50+2':
            print(candidate)
```

The example has an 8 px gap and a shared mask connection. Its parts are also accessible as +1 starting at 50 and 64. Use any positive group size, without wrap except on a complete ring. The output box encloses the core portions only. To compare shapes show the original context and the turned view including high/low profiles. Candidate IDs use observation ID, guide start coordinates in the displayed view, then @first-column in the trimmed view + number of runs. The suffix is neither a reading nor a sign count. A lone connection can join distinct traces or pick up the drawing. Long interval (>45 source px) is a navigation warning only.

By default skip 01 duplicate flags, explicit partial repeats, the alternate spiral, core runs reusing source pixels from earlier guides and the specifically witnessed leaf crossing in s020-006. With `include_alternates=True` retain them with warnings. Do not count distinct occurrences from these outputs. The overlap screen only detects resampled core pixels in the same frame and depends on processing order. Region-level exclusions can hide unique margins. Consult [repeats](../01-orientation/development/repeats.csv) and inspect overlapping, underlying and clipped exposures separately. Use the 01 map and angular alternatives for curves, never rotate a source bounding rectangle by a ring's ccw and assume that straightens it.

## Compact records

[relations.jsonl](development/relations.jsonl) is one JSON object per region plus one additional spiral fit. The draft's manually placed edges are replaced by recorded mask intervals and explicit alternatives. The following definitions permit reconstruction without storing every partition.

* id, scan, image_id, panel, parent_ids, source, box, view, kind. The box is the parent navigation rectangle, **not** the area of a curved line. ccw is the 01 display angle or null when unknown or spiral. basis, alternative, state and duplicate are 01 metadata. repeat_of points to another region. interruption is a text cue from 01 for context review, never a reliable negative. reading_order is null.
* u increases to the right in every displayed strip, including after a turn. v increases down. The local u used in path, body and profiles starts at zero **after** removing u_trim columns at both ends. Add u_trim to see the point in view. Add u_parent as well before using [01 to_source](../01-orientation/geometry.py) with the parent row. For partial arcs this excludes the 54-column context on both ends. For closed rings keep one revolution only and measure the final seam adjacency. For the alternate spiral use [01 column coordinates](../01-orientation/development/spiral.csv) with v−88 on the supplied normal, linearly interpolating between pixel centres, clamping the last half pixels. The spiral adds no independent occurrence.
* lines are proposed guides. id, path (ordered [u,v] vertices, including both anchors), length (source px), closed, body, between and profiles. At each column centre interpolate the path then floor v. The core is [v−12,v+12), clipped at the image. Core runs are maximal consecutive columns with at least two dark pixels. body entries hold u=[first,end), original box of sampled dark core pixels, components (8-connected mask IDs local to this record), flags and overlaps (earlier guide IDs). A cut can be a guide limit, view boundary or seam. A speck has fewer than three columns. Core edges measure projected support, not pen endpoints. Beyond a cut the continuation is unknown.
* between[i] links body[i] to its successor on this guide. gap is signed following start minus previous end along the guide in source px, rounded to 0.001 for reproduction only. These projected runs are disjoint by construction. The arclength sums one-column source chords along the interpolated guide. cover gives occupied **column counts** over that gap, ordered high, low, thin, faint, wide, narrow. Each profile is also stored as half-open u intervals, retaining alternative cuts, off-band spans over multiple lower runs and cases without projected ink. High uses [v−60,v−12), low [v+12,v+45), wide [v−60,v+45), narrow [v−6,v+6). Thin accepts one core pixel and faint uses the weaker mask. Others require two. These are comparison settings, not confidence bounds. Shared component IDs appear in shared. cross maps component IDs to multiple guide IDs within the view, including tracks that may be different parts of a single row. A mask link can pass outside the measured band. Absence of a link does not rule out contact. Off-band ownership remains open.
* [extract.py](extract.py) uses 8-bit Pillow L. Local mean over radius 12 excluding white padding minus radius 1 mean must reach 19 (weak 11) and the centre must be below 248. Box guides track peaks of dark support over 19 rows and windows up to 232 px wide at about 134 px intervals. Suppress peaks within 42 rows and pair across windows within 28 rows. A ring follows one centre-weighted peak per window within the proposed halfheight. The spiral uses v=88. A guide can follow a rule, illustration, page edge or another row. Faint or crowded rows can disappear. dark_pixels counts strong mask samples, outside counts those not covered by the body runs. Totals include repeated views.
* [coverage.jsonl](development/coverage.jsonl) has one default unexamined frame per scan for boundary work plus unresolved automatic region records with evidence, method, reason and profile counts. Overlapping records are not a disjoint surface partition. Use [01 layout coverage](../01-orientation/development/coverage.csv) separately. [close.jsonl](development/close.jsonl), compiled by [close.py](close.py), indexes independent measured gaps. plane is view (untrimmed), source or spiral. band and edges are half-open vertical and horizontal intervals in that plane. columns is the reader's measured width. source_arc is the mapped mid-band length. box encloses the interval on the original. Consult evidence for thresholds, uncertainties and unexamined portions.
* [exceptions.jsonl](development/exceptions.jsonl) preserves all no-guide reviews. [exceptions.py](exceptions.py) probes five manually selected view_box bands using L mean radius 12 minus mean radius 2 with minima 7, 9 and 11. Require three qualifying pixels per column and at least two columns per span. No padding correction in these probes. Edge results can be contaminated. These are exploratory alternatives only.

Run `python3 -B extract.py`, then `python3 -B close.py`, `python3 -B exceptions.py` and `python3 -B verify.py` in a separate copy of the development tree to reproduce. Python 3.9.6, NumPy 2.0.2, Pillow 11.3.0. Inputs are the frozen [01 development files](../01-orientation/development.sha256) and [development assignment](../coordination/development.csv). Preserve the frozen release for validation. No access to 02 or reserved evidence.

---

# 03 · Divisions and relations · draft 1

**Synthetic only.** No release or manuscript observations yet. Paths relative to this folder. [Coordination](../coordination/README.md) governs stage order. 03 consumes 01's released layout and source views independently of 02. Adapt the import to 01 at release. Join across studies by original ink location and source identifiers, never by ordinal or a guessed character.

## Exchange with 04 and 06

Planned UTF-8 `development/relations.jsonl`, later separate `reserve/relations.jsonl`. Each line contains a local observation, which can include several neighbouring traces. Nested IDs are scoped by the observation ID. Reader alternatives stay separate. See [synthetic input](synthetic.json) and [computed record](example.jsonl). Records retain the input fields below.

* `id` stable observation ID, `parent_ids` released region IDs, `scan` integer, `image_id` string, `panel`, `box` original [x0,y0,x1,y1) in pixels, x right y down. `evidence` lists paths relative to this folder. `reader`, `method`, `notes` distinguish observations, algorithmic proposals and their limits. IDs denote observations, never independent attestations of the same exposed ink.
* `patches` maps local IDs to original `box` and `note`. A patch is a pointer to ink, possibly part of a connected trace. Boxes may overlap. `relations` lists source-local observations (`ids`, `kind`, `contact`, `note`), including possible neighbouring-line contact, interference and illustration. Contact is seen, absent or unclear. Never infer it from projected distance.
* `lines` lists `id`, `parent_id`, `upright_ccw` degrees, `orientation_basis`, `orientation_alternatives`, `orientation_uncertainty`, `transform` reference or description, `path` ordered source vertices, `closed`, `band` signed offset range, `traversal`, `reading_order` (normally null), `ends` for start/end clipping. First vertex fixes the origin. Last repeats it for a closed trace. Reinspect under a different trace or band as a separate observation.
* On each trace, `body` and `spans` list ink in the local band and other relevant ink respectively. Each has a patch `id`, `edges` pair of facing source edge points in traversal order (null where lost), `error` pair of nonnegative uncertainties along the path in pixels, and optional `wrap` for a span across a closed seam. A span can project across several low patches or onto another line. Body list order is explicit. Never infer order from x.
* `between` gives one entry per consecutive body pair, including last to first on closed paths. Each entry has `contact`, `issues` and `choices` drawn from `split`, `join`. These choices describe searchable divisions only. Keep both when uncertain. Use an empty list for a blocked comparison. An illustration, lost interval or crop edge must be flagged even when both flanks are located.
* `cases` lists compatible assignments across this whole observation. Each `id` has `attach` mapping disputed patch IDs to a list of body IDs (empty for no assignment, multiple only for explicit sharing) and `note`. Search one case at a time. Never combine exclusive attachments. Split and joined results with the same physical ink are alternative views.

## Derived values

The workflow adds `length` in original pixels and `projection` at each edge, recording arc position s, signed offset v (positive toward the right when walking along the path, down for a rightward trace), segment index and fraction. A tied projection with different positions is unresolved. Each `between` entry gains `pair`, `gap`, `bounds` and `overlays`. Gap is following entry s minus previous exit s, adding one circuit at the seam as needed. Bounds use the sum of endpoint uncertainties. Negative means overlap in projection. Zero is retained. Null means unmeasured. Overlays give intersecting spans and their projected lengths over a positive gap. An interrupted interval is a distance between flanks, never an estimate of whitespace.

Planned `development/coverage.jsonl` and later `reserve/coverage.jsonl` will key scope by scan, Yale ID, panel, original box, parent ID, state, method, evidence and reason. Distinguish machine proposals from close inspection and record unresolved, obscured, blank and unexamined portions. Navigation rectangles alone do not exhaust a frame.

## Neutral example

A body ending at 20 with another starting at 26 leaves 6 px along the trace, or 4–8 px if each edge can vary by 1. A separate stroke from 18 to 28 above the band covers all 6 in projection. Search the pair together, separately or with the upper stroke attached in a specified case. None establishes a word, sign, hand or reading direction.

## Running the draft

From this directory with Python 3.9 or later, `python3 -B measure.py` prints the synthetic record. `python3 -B -m unittest -v test_method` compares it with the saved example and exercises geometry, search and scope. `python3 -B profiles.py` runs the separate NumPy strip experiment. [Independent proposals](independent.md) and [reading procedure](procedure.md) record the rationale and remaining steps.

For a new traced observation pass a dictionary with the fields in [synthetic.json](synthetic.json) to [measure(record)](measure.py). Output preserves the input. Example searches on that output, called `r`, return compatible case IDs.

```python
from measure import matching_cases
matching_cases(r, [["a", "b"]])  # one joined group
matching_cases(r, [["a"], ["b"]])  # two separate groups
matching_cases(r, [["a"], ["b"]], [("m","a"), ("m","b")])  # ["both"]
matching_cases(r, [["a"], ["c"]], [("m","a"), ("m","c")])  # []
```

Groups specify exact consecutive body anchors in traversal order. Across groups the order of the query is immaterial. Claims require positive attachment. Omitted claims leave attachment open. Barriers terminate either side without asserting a split. This helper checks proposed groupings within a record. It does not retrieve similar shapes or count manuscript occurrences.

[01 interchange](../01-orientation/interface.md) supplies `image_id` and transforms. Use `source_point(region,u,v)` on edge coordinates, with only the central revolution for rings. Empty CCW uses the supplied navigation view and stays unknown. For a circular reference replace path with `circle` holding cx, cy, radius and sense (+1 clockwise, −1 anticlockwise from the top). Its segment 0 is the full circle. `fraction` runs from 0 to less than 1. Sort body entries by start s in one revolution, keeping any seam-crossing body last with wrap true. Curves that deviate from this circle require their own trace. Null edge slots carry null errors. Crossing a trace endpoint or tying at distant branches gives no distance. Overlay lengths use point estimates only and are per span, so they may overlap one another.

[scope.py](scope.py) checks the checksum of the development assignments and exposes an accounting check on released full scans, regions and coverage rows. It reports absent frames and parents without records. An explicit unexamined row accounts for a parent without marking it inspected. This check cannot prove areal coverage.
