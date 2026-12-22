# How to compare a visible detail

This stage addresses a potential obstacle to reading. If a short trace can vanish under one contrast setting or belongs to the neighbouring drawing, grouping all examples without checking it could erase a distinction or invent one. Locate each comparison on the original. Ask later whether a proposed distinction recurs in similar contexts. The artificial work here cannot tell us what any manuscript mark means.

## Reproduce the preparation

From this directory use Python 3 with Pillow and NumPy. Tested locally with Python 3.9.6, Pillow 11.3.0 and NumPy 2.0.2. No network or project images required.

```sh
python3 -B check.py
```

[Check](check.py) regenerates the [artificial dataset](demo/) using [controls](controls.py) and the two saved independent first passes [A](demo/a.jsonl) and [B](demo/b.jsonl). To regenerate derivatives alone use `python3 -B catalogue.py demo`. Both readers saw the same original [drawing](demo/canvas.png), [4× nearest-neighbour view](demo/context4.png), window coordinates in row-major order and questions. Neither was given the construction notes or the other answers. Shared prompts can induce the same mistake. This pilot tests recording and comparison, with no estimate of manuscript accuracy.

### Where the artificial cases break easy assumptions

| Source location in canvas.png | Result | Consequence |
|---|---|---|
| 01–02, x=116…124 at y=25 in 02 | Both readers saw the faint nine-pixel line in 02. The local mean dropped its contrast to 4. A separate paper patch gave 11. The matching area in 01 had no such line. | A miss at all three local thresholds cannot establish absence. Keep the colour original. |
| 03–05, x=200,280,360 at y=36 | Only the middle pixel between two dark portions changes in each window. Both readers saw separation in 03 and contact in 04. In 05 A saw an uncertain bridge and B saw a gap. Against nearby paper, 05 connects at 6 and disconnects at 18 and 36. Against the local mean it never connects. | Keep 05 unresolved. The paper comparison was added after the initial local-mean miss and is a diagnostic on these examples. |
| 06, (0,109) | Both left the clipped continuation open. | Frame edge cannot establish termination. |
| 07–08, y=104,111,118 | Two versus three runs throughout. B also gave separations where A left that field inapplicable. | Field differences can reflect the measurement requested. Specify which two traces to compare. |
| 09–10, y=124 | Leftmost lower pixels at x=279 and 347 respectively. Both pass a midpoint test. Only 10 passes by more than a pixel. | Preserve coordinates before choosing a cutoff. |
| 11–12, (40,181) and (120,181) | Identical pixels produced by straight paths and by two bends. Four intervals persist around both centres. | No way to pair the arms using these pixels. |
| 13–14, (199,181) and (279,181) | An erased line and two separate lengths have identical pixels. | The one-pixel break is visible. Its cause is undecidable. |
| 15, [328,152,392,208) | Both saw an upper stroke meeting the adjacent upright at (396,169), outside the window. | Inspect the surrounding passage before associating a mark with what lies below. |

The full [construction log](demo/constructions.jsonl) and [reader comparison](demo/comparisons.jsonl) retain separate histories. All 15 windows cover 53,760 distinct pixels, leaving 32,640 contextual pixels outside those inspection windows. The [checks](check.py) also compare inverse locations to an asymmetrical rotated pattern, reject padded corners and duplicated circular seams, and test a strip crossing, conflicting overlapping reviews, diagonal contact and a missing reader.

## From the orientation release to the catalogue

1. Check [01's interface](../01-orientation/interface.md) against the release. Confirm the source links, IDs, dimensions and hashes against the [Yale collection](https://collections.library.yale.edu/catalog/2002046) [offline index](../../../index.csv) for the released split only. The preparation used no manuscript images. The [workflow](catalogue.py) reads the locked split, requires the stage marker, matches released scan IDs and region sources, checks for views and checks image dimensions on extraction. Index verification and visual checks of real mappings remain release tasks.
2. Run `python3 -B catalogue.py extract`. This builds the [source grid](interface.md) over every pixel, including outside navigation boxes. The [measurement code](measure.py) compares Pillow L greyscale to a 25 × 25 local mean before applying thresholds of 6, 18 and 36 grey levels. Whole-frame counts continue across 32-pixel cells and 512-row processing strips. The thresholds are diagnostic settings. Shading, colour, drawings, dense strokes and weak or single-pixel links can all mislead this measure. No cell earns a human inspection state through extraction.
3. Before consulting those measurements, allocate continuous passages across every released surface from 01, including sparse writing, margins, isolated labels and drawings. Track which regions lack a close pass. Give fresh readers the turned view and adjacent context with the original location. Keep prior judgments and each other's notes separate. Inspect the whole neighbourhood for omissions, then compare fixed locations. For view pixel indices use `python3 -B catalogue.py locate --pixel REGION COLUMN ROW`. This returns the original centre in continuous edge coordinates or null for padding or repeated seam columns. Floor to find the containing pixel. For curves use a series of anchors along the trace and inspect the original extent. A turned box's opposite corners do not define its source extent. Retain all plausible orientations.
4. Save `development/sites.jsonl` using [the schema](interface.md). Use stable IDs based on scan, source location and a persistent question identifier. Record the visible opportunity independently of its outcome. For example, identify each comparable base curve in a passage with space above, including the borderlines, before asking whether a raised trace is visible. Match within the same passage, scale and visibility, never on the outcome being tested. Where this cannot be done leave the comparison unmatched. Include an explicit pool, parent and wide context. Record each alternative alignment and nearby stroke without promoting components to signs.
5. Save independent files in `development/readers/*.jsonl` as in the pilot. Describe the visible strokes and named endpoints, alternative counts, bends and returns. State which two portions bound each gap, the cut and whether a contact could belong to an adjacent line, drawing, ornament or correction. Use unobservable for clipped or obscured opportunities. Withhold absence whenever visibility is insufficient. Leave pen order open. Store measurements only after the independent descriptions. Test bridge windows for detours and shift the cuts to either side. For angled writing, direct axis cuts can miscount. Recheck the rotated view and source anchors and keep competing counts. A return does not imply closure.
6. In `development/reviews.jsonl` use one row per actual close inspection, for example `{"scan":0,"box":[8,8,72,64],"reader":"A","state":"inspected"}` on the fixture. Restrict rectangles to inspected pixels. Record obscured, blank and unresolved areas separately. Run `python3 -B catalogue.py annotate` to validate and combine notes, retain unpaired locations, produce all clear local negative IDs, measure probes and recompute coverage. The files with the independent notes remain authoritative. A state conflict in overlapping coverage is unresolved. A detail can be uncertain within an inspected region.
7. Report uncovered scans, regions, pixel area, opportunities lacking pairs, missing controls and repeated exposures separately. Area alone can hide a missed label. Check both weak and apparently empty cells outside selections against neighbouring material and record misses. Preserve the development procedures and results for 04 and 06. Only after 05 has closed scoring and 01 has released all views use the same commands with `--phase extension` and the separate `extension/` inputs. Preserve links between repeated views across the two sets. No cross-split tuning.

## Development reproduction

Run in 02-components. Preserve the released version through scoring. Commands below rebuild derivatives in place. The independent [raw TSVs](development/readers/) are inputs, not generated judgments.

```sh
python3 -B provenance.py development
python3 -B catalogue.py extract
python3 -B passages.py development
python3 -B traces.py development
python3 -B detail.py
python3 -B assemble.py development
python3 -B audit.py
python3 -B probes.py
python3 -B margins.py
python3 -B gate.py development
```

[Provenance](provenance.py) checks only assigned sources. [Passages](passages.py) orders each panel's candidates by avoiding known linked fragments, exact panel, inspected state, absence of duplicate warning, long ring then area capped at 1200 by 260. Ties keep input order. At the first third of a broad view or the middle of a narrow one it seeks a dark 41-row neighbourhood near the upper part of long views or the middle of short views and rings. This favours dense marks and may select pictures or other rows. It never uses the raised-return question to select the initial field. A frame without an available region contributes a centre field. Original pixels supply the reader views. [Traces](traces.py) uses the complete release separately. [Detail](detail.py) records the supplementary choices and exact local controls. In [assembly](assemble.py) sheet and slot join raw notes to stable source IDs. Only the first judgment per reader and identical site is retained in comparisons. Repeated notes stay available. Assembly uses catalogue.py directly. The generic annotate CLI in the preparation instructions is for JSONL inputs only. [Audit](audit.py), [probes](probes.py) and [margins](margins.py) are targeted development follow-ups. [Gate](gate.py) checks coverage, IDs, paired notes, angle anchors, trace samples and paths.

After scoring and 01 all-ready use the same phase-aware commands with extension, skipping the development-only directed examples. Preserve the same reader question and selection rule. If one panel has no unique field, preserve the duplicate, assign a supplemental field within the missing panel and obtain independent records before finalization. Use fresh locations for directed checks under the same comparison rules. Do not overwrite development tables. Derived images here come from already archived Yale TIFFs or 01's local orientation views. No new external sources.
