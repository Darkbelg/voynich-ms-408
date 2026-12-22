# What prior work can check

These comparisons followed selection of the manuscript windows and the visual rules. They did not supply the readers’ classes. No claim of novelty. References to Alex Bouchard's repository use the project’s pinned revision 816e49d. Study numbers identify the reports.

* **Detection versus expansion.** [Study 145](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-lettres-abregees/RAPPORT.md) uses abbreviated Latin spellings from five witnesses of Burchard's *Decretum*. Its rule searches for unshortened alternatives in other text. Removing previously seen spellings left just 13 test types. The [Latin table](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-lettres-abregees/resultats/latin_summary.csv) gives six correct choices and seven abstentions. Neither pair passed the requirements. The proposed Voynich ranking was withheld. That control starts with a transcription and a choice of two expansions. Ours asks the earlier question of whether an unlabelled region even attracts a shortening flag. Correctly seeing an extra stroke would still leave its expansion unknown. Neither test establishes that Voynich forms called p and f abbreviate ke and te.
* **A bar crossing uprights.** [Study 89 methods, selection and local frame](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-gestes-du-scribe/METHODS.md#L25-L39) start the manuscript comparison with ZL-labelled patterns, registered positions and estimated neighbours. The image measurement itself hides some class information. It can test geometry conditional on those examples. The [layout comparisons and known-text check](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-gestes-du-scribe/METHODS.md#L65-L88) distinguish a restricted association from recovering reading order. One validation family reached 76 when 77 of 96 were needed. That shortfall is small. Neither a pass nor a narrow miss on masked bigrams would decide how many bodies are in the f4v crossing.
* **Slants and final return.** [Study 134](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-retour-de-plume/RAPPORT.md) tested contexts of EVA length variants separately from return measurements against manual outlines. At f72r1.9 a numerical match came from the wrong end of a rotated label. This is a reason to inspect the alignment even after a correct count. Its mask test does not tell us how to divide a row of legs into letters.
* **Earlier local comparison.** [Survey reader 01](../../inventory/readings/01.tsv), index 10, describes the f4v region (665,370)–(1440,535) as two ovals and two slants followed by a return. Both new readers also describe a sloping start to that return. Counting that start as a third slant changes the label without moving the ink. [Components](../../inventory/traces/010.csv) 7425, 7426 and 7485 at the lower contrast are separate patches in the run. The same procedure divides the tall opening construction among several patches, including 5827, 6068, 6916 and 7314. Contrast and connectivity determine those cuts. The [survey method](../../inventory/method.md) explicitly treats its clusters as search aids.

## Exact editorial comparison for C

The two original files are linked in [sources](sources.md). The strings below preserve punctuation, tags and apparent spaces. The reader windows end partway through the lines. No inferred mapping beyond those windows was scored.

```text
ZL 3b
<f4v.1,@P0>       <%>pchooiin.ksheo.kchoy.chopchy.dolds<->dlod
<f4v.2,+P0>       ol.chey.chy.cthy.shkchor.sheo.cheory<->choldy
IT 2a
<f4v.1,@P0>       <%>pchooiin.ksheo.kchoy.chopchy.dolds<->dlod
<f4v.2,+P0>       ol.chey.chy.cthy.shkchor.sheo.cheory<->choldy
```

Here both use the same alphabetic convention. For example, the shared string cthy can locate the crossing on row 2. Its four printed characters cannot verify a four-sign reading. The drawing interruption farther right is outside both scored strips.
