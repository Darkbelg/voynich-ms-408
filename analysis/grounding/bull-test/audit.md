# Audit of the two runs

The visual book records **three A–B matches and no B–A match**. All three are two complete runs. None is embedded in a longer run. The two individual patterns recur widely. The pair gives us a passage to compare across three locations, without establishing the number of characters, word boundaries or meaning.

A is `G87 G3 G57 G8 G8 G9` (▲■✦▼▼▷). B is `G87 G3 G2 G87 G63` (▲■◆▲◈). B–A swaps the runs while preserving their internal order.

| Pattern | Whole run | Inside longer run | Across runs in one segment | Across segments | Total windows in file order |
|---|---:|---:|---:|---:|---:|
| A | 344 | 398 | 11 | 0 | 753 |
| B | 37 | 38 | 4 | 1 | 80 |
| A–B | 0 | 0 | 2 | 1 | 3 |
| B–A | 0 | 0 | 0 | 0 | 0 |

The cross-segment B joins 15809501 and 15809601, two separate start-to-end entries at (2034,4476–2109,4539) and (1896,4628–1968,4686). Exclude this artificial join for **79** B windows. Conversely, searching within segments alone loses f71v, where segments 34 and 35 belong to the same ring. Closing the [36 zodiac bands](../centres/rings.tsv) adds no matches of any pattern. Other circular or displaced passages may require reordering.

| Yale colour scan | Runs | Combined pixel box (left, top, right, bottom) | Gap before / between / after |
|---|---|---|---|
| [f69r](../../../images/125_69r_1006198.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006198) | 12500405 + 12500406 | 1074,603,1503,685 | clear / clear / possible |
| [f71v](../../../images/130_71v_and_72r_1006203.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006203) | 13003402 + 13003501 | 1143,1436,1337,1691 | clear / possible / possible |
| [f72r1](../../../images/130_71v_and_72r_1006203.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006203) | 13007702 + 13007703 | 2941,1259,3021,1527 | clear / possible / possible |

Reproduce with `python3 analysis/grounding/bull-test/audit.py`. [The script](audit.py) searches [display.cjs](../display.cjs) in file order for each of scans 1–213, then uses [run metadata](../../dictionary/10-review/visual/symbols/words.tsv) for locations and gaps. Requiring neither outer edge marked possible leaves 132 whole A runs, 14 whole B runs and no pairs. One embedded A in 20101511 has G9a, counted as G9. Distinguishing it lowers the embedded A count to 397. None of the matched parts is tentative or feature-flagged.

Coverage is 176,343 displayed parts across 39,506 runs, including 52 tentative parts and 2,841 unresolved entries. Scans 1–2 and 207–213 emit no parts. The viewer merges aliases and expands some outlines, and the export skips set-aside marks, folio numbers and marks lacking a run. Twelve displayed runs lack old metadata and 1,702 old runs have no displayed parts. No match depends on an unmapped run. Unresolved entries interrupt exact matching. Allowing up to five single-part wildcards adds only a four-unknown A–B possibility across a line break on f103v (18400312 to 18400401). These counts test the visual book's current assignments, without independently verifying the ink.
