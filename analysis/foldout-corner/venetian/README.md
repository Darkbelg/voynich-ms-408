# Do the marks beside the small circle look like Venetian abbreviations?

There is a plausible position for a mark of omission on the left. The strongest candidate for a whole abbreviated word there is *chon* (with), but the crossbar meets the wrong part of the loop. I cannot read either stretch as ordinary abbreviated Venetian. This tests one writer's conventions. It leaves the language and location of origin open.

![Both flanks of the small circle in the colour photograph](../views/labels.png)

[Beinecke MS 408, 85v–86r, Yale 1006231](https://collections.library.yale.edu/download/tiff/1006231) · [ordinary colour TIFF](../../../images/158_85v_and_86r_foldout_1006231.tif). Left and right here refer to this picture, turned about 42° clockwise from the TIFF. Coordinates below are original pixels from top left. The curl and stepped loop are parts of the **same** stretch on the left. The first oval on the right, near (1309,6371), might go with the writing around the rim. Nor is it clear if the group beside the striped opening names the small circle, the opening or something else.

The [Museo Galileo account](https://brunelleschi.imss.fi.it/michaelofrhodes/life_writing.html) ([offline, line 80](originals/life_writing.html#L80)) dates the start of Michael of Rhodes's manuscript to 1434 and identifies its main language as Venetian. The dates on the plate identify entries about voyages. Michael's own medical astrology gives us a less speculative vocabulary than a modern translation of the diagram. The service record gives us repeated phrases whose spelling can be checked. These are witnesses from one hand. Three separate readers recorded the [foldout](reader.md), [service record](mariner.md) and [medical and zodiac pages](medical.md). The last two first attempted the photographs and then checked the edition. The edition expands words and cannot tell us on its own how many strokes the writer made.

![Three comparisons with Michael of Rhodes](views/venetian.png)

## Trying the readings

1. **A missing n, possibly in the word *in*.** On 93a, the entries for 1432 and 1437 have the same title before the same name, Nichola de Chandia. The former shows *paron* with a final n at baseline. The latter ends in o with a broad stroke above, giving *paro(n)*. The 1434 entry has the same short form with a different name. On 103b a very short stroke under an arch is read *in* before *quel segno*. At (985,6645) on the foldout, a much narrower curl turns in over two low cups. The short dash near (1005,6629) looks separate. There is no unambiguous single i under the curl, nor a clear boundary after it. An omitted n is worth testing, but the same ink could contain a raised part of an ordinary sign. Treating curl and dash as one long bar would conceal the difference.
2. **Chon or per.** At (1021,6576) a tall loop rises to the right of a lower shaft. A short connecting stroke makes a step below the loop, near (1026,6615). The nearby dash fades out before that step. Compare the high bar cutting the loop in *chon* in the 1432 and 1434 entries on 93a. On 93b the 1441 entry repeats the high crossing in *chon* and also has a high bar on *hom[o]* in the same line. That feature alone would not select *chon*. A different candidate, *per*, has a stroke through the foot of a descending p. Contrast the plain p immediately after it on 92a. Neither the stepped form nor the paired uprights on the other side of the small circle show that low crossing.
3. **La luna.** I tried this because it occurs in the relevant context on 103b, not because the drawing securely depicts the Moon. The two stems near (1293,6339) and (1307,6309) carry outward loops. Michael puts a low a between his two l strokes on both 103b and 125b. No such low body is visible between the foldout stems. The oval before them cannot fill that position. The paired long s strokes in *Pissis* and *fusse* also show that two shafts can be ordinary letters. Those extend well below the adjacent low letters in Michael's hand. I would not read either double s or *la luna* here.

![Other examples and counterexamples in Michael's hand](views/controls.png)

The useful test now is whether another instance of the same low forms, with matching neighbours, replaces the curl with a consistent extra baseline stroke. Repetition of the curl alone would not distinguish abbreviation from a regular part of the sign. This comparison yields no translated word. The earlier proposed Latin gloss for the diagram remains an interpretation of its geometry.

## Inspection guide

Photograph coordinates on the plates are recorded as left, top, width, height in [comparison.py](comparison.py). Sizes vary for legibility. The following references give the lines of the saved HTML with the expanded readings.

| Page | Photograph and edition | Locations |
|---|---|---|
| 92a | [Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_92a.html) · [photo](originals/092a_o.jpg) · [text](../../route-hands/sources/michael/page_92a.html#italian) | Line 92, first two p forms at x148–228, y78–105 |
| 93a | [Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_93a.html) · [photo](originals/093a_o.jpg) · [text](../../route-hands/sources/michael/page_93a.html#italian) | Lines 93–94, 101, 115, *paron* near (644,123), (497,354), (487,742). Lines 92 and 100, *chon* near (481,86) and (609,317) |
| 93b | [Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_93b.html) · [photo](originals/093b_o.jpg) · [text](../../route-hands/sources/michael/page_93b.html#italian) | Line 110, near (515,578) and (667,577) |
| 103b | [Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_103b.html) · [photo](../words/originals/103b_o.jpg) · [text](../../route-hands/sources/michael/page_103b.html#italian) | Lines 92–93, *Pissis* near (97,76), *la luna* near (489,93), *fusse* near (549,95) and *in quel* near (604,96) |
| 125b | [Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_125b.html) · [photo](originals/125b_o.jpg) · [text](../../route-hands/sources/michael/page_125b.html#italian) | Line 92, *la luna* near (471,75) |

[Bouchard's earlier comparison](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-17-f69v-abbreviations/RAPPORT.md) ([saved report, lines 12–16](../../bouchard-overlap/originals/research/2026-11-17-f69v-abbreviations/RAPPORT.md)) tests abbreviated names of lunar stations on 69v using selected transcriptions. That is a different folio and test. It gives no independent reading of this ink. No Voynich transcription was used here.

[Source register](sources.csv) gives file paths, original addresses, institutions, versions, dates and SHA-256 digests. The HTML stores the Italian text locally. Open the linked photos directly offline. The register also includes the other facsimiles in the service record and the zodiac page inspected separately.
