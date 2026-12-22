# Does a changed plant name predict the next phrase?

**In this Latin poem the strongest clue is the opening formula.** Two chapters share the words on either side of different plant names. A rule using only the name ending usually fails. This gives MS 408 a way to test a proposed reading, but supplies no translation.

## What the crops actually establish

I recorded [the three details](first-look.md) before reading Bouchard. The filenames supplied the names. The [historical note](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/README.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/README.md)) dates the poem to the late eleventh century and Wellcome MS.458 to Italy, 1478. These are verse excerpts. No crop shows an illustration. The two visible rubrics identify chapters. Neither establishes that an inscription by a drawing works the same way.

* [3r](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/ms458_f3r_urtica.jpg) ([Wellcome](https://iiif.wellcomecollection.org/image/b19209113_ms_458_0009.JP2/520,1460,2310,347/1400,/0/default.jpg)). Under *De vrtica*, *Dicimus urticā quam grecus* puts the plant second. The short bar above the last vowel at x591–621 y116–131 is consistent with final m.
* [22r](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/ms458_f22r_eruca.jpg) ([Wellcome](https://iiif.wellcomecollection.org/image/b19209113_ms_458_0047.JP2/500,2010,2300,310/1500,/0/default.jpg)). Under *De eruca*, *Erucam* comes first with full m. The bar is over the **next** word (x618–650 y114–133). I initially wrote *calidā*. Two tall strokes at x498–548 support Bouchard’s *callidā*. Expanding the bar gives agreement with *Erucam*, as the edition’s *calidam* predicts.
* [25v](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/ms458_f25v_pastinaca.jpg) ([Wellcome](https://iiif.wellcomecollection.org/image/b19209113_ms_458_0054.JP2/1100,1490,2140,168/1500,/0/default.jpg)). *Qui pastinacam fert aut* ends around x916. At x932–1239 I see the barred group immediately, with no second *qui* as in the edition. The plant has full m again. Bouchard specifically [targeted the first accusative](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/PREDICTION_MS458.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/PREDICTION_MS458.md)) and [places the heading on 25r](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/RESULTAT_MS458.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/RESULTAT_MS458.md)), outside the crop. In the edition the chapter opens *Est pastinacae* (1421) and reaches the photographed passage at 1430. Treating this as a third opening would misplace the test.

## Fixed positions in the expanded edition

[Rule recorded before checking these contexts](test.md) · [Bouchard’s list](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/premieres_formes.tsv) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/premieres_formes.tsv)) · [Baudet 1845 via Corpus Corporum](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz) ([Latin Wikisource 272959](https://la.wikisource.org/w/index.php?title=De_viribus_herbarum&oldid=272959)). Numbers count decompressed lines including blanks.

IV and XXXI give *urticam quam Graecus* and *Erucam calidam dicunt* (140, 1149). For each remaining first mention in **-am** on the list, predict **-am** immediately after it and, separately, **dic-** two words after it. Punctuation and verse breaks do not count.

| First mention | Next two words | Same slots after next chapter’s first mention |
|---|---|---|
| IX Althaeam 411 | malvae speciem | X et dicunt 444–45 |
| XI Betonicam 482 | soliti sunt | XII vocata latine 549 |
| XIV chamomillam 615–16 | dicimus haec | XV vulgari more 661 |
| XV nepetam 661 | vulgari more | XVI vis siccaque 699 |
| XVIII acidulam 792 | quam Graecus | XIX latine dicitur 833–34 |

Only XVIII matches the first ending. No target matches the second prediction, while two neighbours do. XV serves both roles. These are small, dependent contrasts. Even *quam* takes its case from its own clause, so treating both training endings as forced agreement was risky.

**Exploratory follow-up.** The only two chapter openings with *Dicimus* are *Dicimus urticam, quam Graecus acalyphe dicit* and *Dicimus acidulam, quam Graecus dicit aizon* (140, 792). “We call [plant], which the Greek calls …” survives the change of name. The verb switches sides of the Greek name. *Enula, quam Graecus* (1674) also lacks the proposed -am trigger. There is no third *Dicimus* opening to verify the narrower rule.

## A check for MS 408

Following the [plant comparison](../../03-plants/report.md) and [gap audit](../../02-assumptions/report.md), fix a repeated opening from training leaves, a single allowed inscription change in slot two and the two expected following groups. On fresh drawing pairs selected without text, mask slots two to four. Require both the changed inscription and the continuation at their exact positions. Compare with adjacent inscriptions swapped in, rival drawings and the opening alone. Keep alternate gap readings visible. If only the continuation survives swapping labels, we have evidence for a formula alone. No plant has been identified.

[Source register and limits](sources.csv)
