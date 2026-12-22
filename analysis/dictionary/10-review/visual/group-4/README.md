# Group 4 in the visual dictionary

[Compare the photographs](index.html) · [All 1,921 assigned locations](index.html#all) · [74 held comparisons](index.html#held) · [Comparison plate](comparison.png) · [Independent observations](readers.md)

Two differences recur together on both leaves below. A tip or a projecting curve can appear on the upper left. The right upright can reach the low bar or turn left above it. Keep the two details separate in comparisons. For example, a match on the upper left alone would conflate the first and third columns of the plate. The raised turn might belong to a taller element written across a separate low pair. The photographs do not tell us how many signs to count or give us a reading.

## Where to look

The table gives the original pixel bounds in plate order, left and top inclusive, right and bottom exclusive. Search the gallery by ink number to see each in context. Details on the plate have different magnifications.

| Source | Ink | Line | Left, top, right, bottom |
|---|---:|---:|---|
| [f113r](../../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270) | [199035045](../readings/199.txt#L403) | 35 | 1753, 2207, 1817, 2273 |
| f113r | [199040026](../readings/199.txt#L448) | 40 | 1271, 2517, 1353, 2590 |
| f113r | [199034019](../readings/199.txt#L386) | 34 | 1074, 2127, 1142, 2196 |
| f113r | [199037018](../readings/199.txt#L415) | 37 | 968, 2307, 1037, 2373 |
| [f58r](../../../../../images/115_58r_1006188.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006188) | [115036011](../readings/115.txt#L463) | 36 | 1136, 2510, 1212, 2573 |
| f58r | [115036018](../readings/115.txt#L465) | 36 | 1496, 2519, 1575, 2578 |
| f58r | [115037013](../readings/115.txt#L474) | 37 | 1032, 2587, 1109, 2666 |
| f58r | [115037015](../readings/115.txt#L475) | 37 | 1150, 2578, 1231, 2665 |
| [f87r](../../../../../images/159_87r_1006232.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006232) | 159005003 | 5 | 618, 738, 727, 825 |
| [f3r](../../../../../images/007_3r_1006080.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006080) | 7001014 | 1 | 984, 522, 1077, 616 |
| [f42v](../../../../../images/084_42v_1006157.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006157) | 84001004 | 1 | 1057, 613, 1164, 718 |
| [f84v](../../../../../images/154_84v_1006227.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006227) | [154109002](../readings/154.txt#L387) | segment 109 | 2466, 2607, 2577, 2685 |

One counterexample to a strict four-way division is [f108r](../../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264), [193045003](../readings/193.txt#L519), x527–588 y2800–2848. Only one short upright is clear. On f84v the hook rises above the lower bar. A distinct mark touching the bar is plausible. Look for an equivalent hook with clear daylight below it before treating it as integral.

## Scope and reproducibility

- The [reviewed key](../symbols/key.tsv) uses ◣ for the connected form. The [cover](../203-03.json#L28) is ink 131222 on [f115r](../../../../../images/203_115r_1006274.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006274), x1061–1142 y343–403. The selection follows the reviewed sign assignments, including saved decisions, cross-checked against the [word index](../symbols/words.tsv). All 1,921 match by ink number, run and guide count. The [74 unresolved entries](../symbols/held.tsv) explicitly cite 131222 among their comparison references. Other visually similar writing may have been filed elsewhere.
- The [viewer outlines](../../../../parallel/outside.csv) remove six of the 1,921 locations, leaving 1,915 inside. The gallery retains all six. Overlapping views can show the same ink. Nothing was reclassified in the dictionary.
- In the index, 1,903 have two internal guides and 18 have three. Fourteen of the latter come from [f83v](../../../../../images/152_83v_1006225.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006225). For example [152019003](../readings/152.txt#L193) and [152019024](../readings/152.txt#L198) have separate left, central and right guides despite differing tops. Every example in the first two rows of the plate has two guides.
- The [location file](locations.js) preserves scan, run, segment, angle and original rectangles. The upper-left sort is an exploratory visual judgment. L includes open, closed and filled curves, I includes short spurs, and ? marks uncertainty. Four readers divided the 20 sheets in order, five sheets each. For 63 angled entries the first sort is preserved under beforeTurn. I examined them turned to the recorded angle. The [gallery script](gallery.js) lists the additional high turns and possible examples. Unflagged locations include unclear joins. These browsing filters are not a validated frequency study.
- The [manifest](../../corpus/sources.csv) provides the ordinary Yale TIFFs, institution, original URLs, dates and SHA-256 digests. All 196 source files passed the checksum check. The PNG sheets retain the photographed pixels with up to 9 px of margin. Only the displayed details turn. The surrounding lines use the existing full-size [colour JPEGs](../../../../parallel/plates/) at the original orientation.
- Open the gallery locally without a server. After restoring the TIFFs, use `bash rebuild.sh` here with Node.js and libvips to recreate the untracked PNG sheets from this snapshot. The [parallel viewer notes](../../../../parallel/README.md) describe restoring context plates. No external transcription or image matching was used.
