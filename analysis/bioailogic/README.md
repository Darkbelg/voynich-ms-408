# BioAILogic’s Voynich research, offline

[Open the explorer](offline/index.html) · [Compare five passages in the ink](review/passages.html) · [Unmodified edition](originals/README.md) · [Pinned GitHub source](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f)

**Keep the little curl before the tall strokes in the reading.** On [f1v, row 7](inputs/scans/f1v.jpg) ([Yale 1006077](https://collections.library.yale.edu/iiif/2/1006077/full/full/0/default.jpg)), ink 1001–1004 at x1530–1672 y2492–2590 repeats at 1012–1015, x1999–2143 y2522–2603. The first run follows a stem. The second follows an ordinary space. Both have a low curl descending left, a pair of tall shafts, a ring and a crossed loop. Both fresh readers identified the same four outlines, G75 G3 G87 G54. The editions record `ykol` at both positions. A drawing alone cannot explain the presence of the curl. Removing it by rule risks losing a written distinction. No sound, meaning or secure word boundary follows.

The local explorer adds an **Ink** button to all 253 interruptions. Arrows mark the mapped gap, including its margins. Hide the arrows to check the strokes. **Yale** opens the full local photograph. **Compare ink** opens our follow-up. The work above and the follow-up below are this project’s assessment. The seven linked studies are BioAILogic’s.

## What changes when we change the count?

BioAILogic starts with Herbal rows where Zandbergen–Landini 3b and Takahashi 2a agree on the neighbouring strings. With at least two EVA characters on each side there are 330 interruptions. A unique map match and a visible obstacle leave 253. Spaces are weighted to match the page and the third of the row in which each gap occurs. The thirds use token positions. These comparisons do not control for gap width.

| Opening recorded in EVA | After a drawing | Matched spaces | Difference in percentage points, 95% leaf interval |
|---|---:|---:|---:|
| `y` followed by `k`, `t`, `p` or `f` | 35/253, 13.83% | 3.31% | +10.53 [6.46, 14.85] |
| Starts directly with one of those four | 0/253 | 6.66% | −6.66 [−8.65, −4.78] |
| Either opening, our follow-up | 35/253, 13.83% | 9.97% | +3.86 [−0.58, 8.52] |

The largest difference is in **what accompanies a tall opening**. Combining the two categories tests whether tall openings themselves become commoner. The screened sample leaves this open. The broader 330 give a smaller positive difference of 4.54 points [1.13, 8.09]. I would retain both descriptions. The broader sample has weaker visual checks. We used the original leaf resampling procedure, 9,999 draws with seed 18122026, on the joint outcome. [Original counts, lines 5–6](originals/plants/position.csv) · [GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/plants/position.csv#L5-L6) · [Local calculation](review/check.py) · [Results](review/results.txt)

Three limits matter for reading.

- **Selection changes the zero.** On literal inspection of the transcriptions both have bare tall initials after interruptions at f28v.7 and f40r.8. Both fall on paragraph-opening rows. ZL gives `t{co}` and `ai[g:m]` within those pairs, blocking clean agreement. These are editorial exceptions. [Raw audit](originals/plants/raw.csv) · [GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/plants/raw.csv#L2-L5)
- **The longest accepted blank is 78 pixels.** Of 253 plant gaps, 233 are wider. Only ten have a clear blank on the same page within five pixels. Width, a drawing, a change in writing habit and a choice of different words remain possible explanations. [Matched comparisons, lines 2–3](originals/spacing/matched.csv) · [GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/spacing/matched.csv#L2-L3)
- **A continuous stroke looks unlikely as a general explanation.** Only one of 35 mapped pairs touches. At f10r.10.w6 the apparent bridge depends on the darkness threshold. All 35 assignments are automatic. The image test uses the same masks to locate the strokes. A separate preparatory mark remains possible. [Reader notes](review/readers.md) · [Pen study, lines 24–38](originals/pen/README.md) · [GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/pen/README.md#L24-L38)

## Is the same text written with and without the curl?

[Compare the scans](review/passages.html#cross). We asked whether holding the whole preceding transcription fixed would leave convincing examples. BioAILogic already paired f48v.11 and f66v.12 in [its height comparison, line 62](originals/pen/matches.csv) ([GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/pen/matches.csv#L62)). We used the 330 shared gaps and 3,181 ordinary spaces before the map filter. We looked up the right string without one initial `y`, keeping at least two characters and requiring the same left string and assigned section, hand and Currier group on another numbered leaf. The search did not modify the source text.

| Search | Matches | Transcribed comparison | ZL / IT file lines |
|---|---:|---|---|
| After a drawing | 1 of 47 eligible | f48v.11 `chckhy<->ykal` and f66v.12 `chckhy.kal.kal` | 2089 / 1282 and 2811 / 1765 |
| After a space | 1 of 105 eligible | f39v.2 `chdy.ykar` and f40r.6 `chdy.kar` | 1665 / 1015 and 1692 / 1034 |

On f48v ink 96025001 is an extra descending curl. On f66v the corresponding interval is empty. The previous ending on f66v, ink 120012027, is doubtful. The visual index calls it a ring. Two readers leaned towards a curl. The later repetition on f66v also changes the context. The [ordinary-space example](review/passages.html#control) shows a similar contrast away from a stem. These two examples cannot distinguish a spelling change from different words. A more decisive test would seek several longer repeated runs with the same visible neighbours on **both** sides, comparable distances and different gap contents. Record curls and gaps before comparing the editorial readings.

The sources use related EVA conventions. The register derives from Allen’s map. Neither source pairing supplies independent photographs. The transcriptions selected the comparisons. The readers had only the illustrated guide and original colour scans. [Separate observations, coordinates and uncertainties](review/readers.md) · [ZL 3b](inputs/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) · [IT 2a](inputs/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)). For f1v.7 see lines 73 / 41. For f28v.7 and f40r.8 see 1185 / 720 and 1695 / 1036. The [parser](originals/plants/study.py) ([GitHub](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/plants/study.py)) removes inline comments and metadata for comparison, uses explicit stops and drawing breaks, and excludes uncertain forms and comma spaces at the target. All marks survive in the input files.

Bouchard’s earlier [study 91](review/bouchard/2026-12-14-place-du-mot/RAPPORT.md) ([GitHub](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-place-du-mot/RAPPORT.md#L3-L9)) tests whether space predicts where writing continues. [Study 92](review/bouchard/2026-12-14-autour-des-tiges/RAPPORT.md) ([GitHub](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-autour-des-tiges/RAPPORT.md#L3-L13)) tests whether the two edges resemble the inside of a written group. Of its 255 [isolated cases](review/bouchard/2026-12-14-autour-des-tiges/resultats/03-sites/group-sites.csv) ([GitHub](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-autour-des-tiges/resultats/03-sites/group-sites.csv)), 204 match the 330 by row and flanking spellings, 150 match the screened 253. Those are our overlap counts. The studies reuse many locations and ask different questions.

## The seven studies

| Local study | What to use it for |
|---|---|
| [Plant interruptions](offline/plants/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/plants) | Locate writing on both sides of drawings. The strict test found no shared case of simply moving one `y` across the division. |
| [Pen contact](offline/pen/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/pen) | Check distances between assigned strokes and inspect the three same-page spelling matches. |
| [Spacing](offline/spacing/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/spacing) | Test how much depends on width and f48v. |
| [Line breaks](offline/phrases/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/phrases) | One shared exact three-token recurrence among 2,896 windows, at f77r.14–15 and .42 on the same page. None among 2,866 with matched metadata on a different leaf. |
| [Cross-space association](offline/corpus/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/corpus) | Compare `qo…` and `o…` after the same or different endings. The large bathing-section odds ratios are conditional transcription statistics. |
| [Botany](offline/botany/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/botany) | Find 363 viewing units and 1,089 organ records. One AI reader used a preselected list. The ratings cannot supply plant names as known readings. |
| [Baden and Zurzach](offline/baden/README.html) · [GitHub](https://github.com/BioAILogic/voynich-research/tree/5ebbdb9d7cb0a772632b98328b95c3b040db408f/baden) | The author discusses a 1553 account citing a 1489 source. It supplies no identifying manuscript label. The historical witnesses were not independently examined here. |

## Offline archive and checks

Retrieved 20 December 2026. Research edition 1, 18 December, with the 20 December licence update. All 95 tracked files at `5ebbdb9d7cb0a772632b98328b95c3b040db408f` are unchanged in [originals](originals/README.md). [Git bundle](voynich-research.bundle) contains the advertised main branch and all three commits. A fresh clone from the bundle passed Git’s integrity check and matched the extracted files. [Source manifest](sources.csv) gives file paths, URLs, publishers, versions, dates, SHA-256 digests and Git blob IDs where available.

The separate [local viewer](offline/index.html) uses 143 full-size ordinary Yale JPEGs. The four scan manifests require 88 unique files. The plant browser adds 55 more. All matched the published register. The study inputs include the two unchanged transcriptions above, [Ryan Allen’s map](inputs/glyph-map.zip) ([original](https://ryanallen.com/voynich/glyph-map/glyph-map.zip), 22 November 2026) and [Bouchard’s register](inputs/register.json.gz) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-12-unites-de-lecture/references/allen-2026-11-22/register.json.gz)). The six TIFF references in the manifest point to the existing parent project. The portable copy uses the JPEGs. Background bibliography links can still require internet access. The two Bouchard reports include their direct file references. For deeper cross-references use the existing project archive in `analysis/bouchard-overlap`. BioAILogic does not distribute its underlying botanical survey notes.

BioAILogic’s verifier passed. [All 32 generated CSVs matched byte for byte](review/reproduction.txt). The run reuses the supplied visual judgments and the code’s fixed exclusions. It cannot independently recover the initial ratings. The explorer, search, scan details and comparisons were tested with the browser offline. No server is needed.

From this directory, the following commands check the inputs and rebuild the viewer, reproduce the studies in a temporary directory, run the exploratory comparisons, and optionally restore an editable Git checkout. Analysis requires Python 3, NumPy and Pillow. The recorded run used 3.14.4, 2.5.3 and 12.3.0 respectively.

```sh
python3 localize.py
sh reproduce.sh
python3 -B review/check.py
git clone voynich-research.bundle restored
```

[BioAILogic licence](originals/LICENSE) · [GitHub licence](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/LICENSE) · [Source credits and reproduction instructions](originals/SOURCES.md) · [GitHub credits](https://github.com/BioAILogic/voynich-research/blob/5ebbdb9d7cb0a772632b98328b95c3b040db408f/SOURCES.md). The repository identifies its original contributions as MITNC-1.0 and preserves separate third-party terms. Ryan Allen, Voynich glyph map, ryanallen.com/voynich, CC BY 4.0. The local close views use BioAILogic’s derived positions. Yale University Library, Beinecke MS 408, supplies the photographs.
