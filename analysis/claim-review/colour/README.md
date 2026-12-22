# Plant identification in colour

[All 86 drawings](../results/working-names.md#colour-comparison) · [Two readers’ descriptions and ranks](assignments.tsv) · [Original verdicts](../results/working-names.tsv) · [Plan](PLAN.md)

**Use colour when the same part carries it in both drawings.** In the [original comparison](../design/TRIAL.md) the judges saw greyscale pictures and ignored colour. The [new instructions](READERS.md) ask where the colour sits and how the painted part attaches. Under [P6](../../../HYPOTHESES.md#L17), blue can represent blue, violet or purple. An unfilled flower supplies no colour. The shape and attachment carry more weight.

## The nine selected plants

Two fresh readers per drawing saw the same six alternatives in colour, without the proposed names or earlier judgments. Each allocated 100 points across six panels and “none”. The pairs below give the points awarded to the proposed plant by the two readers. “None” means no close match in those pictures. The original points come from [the first review](../results/plant-final.tsv). These are separate judgments by the same model, with different readers and colour views. A change in points cannot isolate the effect of colour.

| Drawing and proposed plant | Original | In colour | None in colour | What decided it |
|---|---:|---:|---:|---|
| [f44v](../packets/drawings/H089.jpg) poppy | 25 / 11 | **49 / 38** | 21 / 28 | Both now chose D. Two swollen heads on thin stalks end in flat dotted discs, like the caps in [R282](../packets/deck/R282.jpg). The red lines run along the swollen bodies. They give no evidence for red petals. |
| [f2v](../packets/drawings/H003.jpg) water lily | 81 / 79 | **63 / 63** | 18 / 20 | The cleft leaf and broad scarred base still favour B. The trumpet is unfilled. White versus yellow remains open. |
| [f6v](../packets/drawings/H011.jpg) castor | 78 / 56 | **75 / 68** | 10 / 15 | Both chose C for divided toothed leaves and spiny heads. Green centres fit, but [R422](../packets/deck/R422.jpg) lacks the blue rim. |
| [f42v](../packets/drawings/H084.jpg) herb Paris | 27 / 24 | 42 / 31 | 24 / 34 | Both preferred E among the plants. One preferred none overall. A dark tip above leaves at one height helps, but [R008](../packets/deck/R008.jpg) differs in leaf count and root. |
| [f9v](../packets/drawings/H017.jpg) pansy | 1 / 4 | 3 / 4 | 78 / 73 | Both spontaneously suggested pansy for the target. Neither found the blue upper and pale gold lower petals in the [sole pansy example](../packets/deck/R214.jpg). Its readers called the colour orange and yellow respectively. A poor reference match leaves the identification open. |
| [f1v](../packets/drawings/H001.jpg) deadly nightshade | 46 / 34 | 22 / 15 | 36 / 58 | Both ranked B highest among plants, below none. [R139](../packets/deck/R139.jpg) has several lateral dark bodies. The drawing has one terminal dome. The older [dissent](../../session-audit/premises.md#L36) still matters. |
| [f37v](../packets/drawings/H072.jpg) black henbane | 7 / 2 | 6 / 4 | 52 / 62 | Both preferred none. A red crown on a blue body differs from a red centre between blue petals. |
| [f3r](../packets/drawings/H004.jpg) vervain | 1 / 4 | 3 / 2 | 53 / 74 | Both preferred none. Red repeats on the tiers. Neither saw a separate run of flowers that would help identify vervain. |
| [f87v left](../../plant-colour/index.html#s160) daisy | — | — | — | No earlier six-choice panel to repeat. The two saved descriptions say white. The [close view](../../plant-colour/palette.md#L10) shows no clear fill on the rays or yellow centre. Leave colour unscored. |

**The strongest change is f44v.** I would test poppy first for that picture. The [earlier objection](../dossiers/P08-H089.md) remains. The references carry leaves up their stems and the target has a low tuft. The whole drawing ranks 60th of 138 by structure. A labelled rival with the same pair of flat discs and basal leaves would weaken the choice. This comparison does not establish a species or identify a word.

[Panel order](panels.tsv) · [First reader, trials 008–038](a1.tsv) · [Second reader](b1.tsv) · [First reader, trials 039–068](a2.tsv) · [Second reader](b2.tsv) · [Reference key and source locations](../design/deck.tsv) · [Yale photographs, regions and URLs](../../herbal-index/voynich.tsv)

## How well does flower colour recover known names?

The [original ranking](../tools/ms_fit.py) used structural features. I repeated it, then added one question about flower colour from the [saved descriptions](../design/GQ.md). The comparison with labelled herbals excludes pictures from the target’s own book family. The two groups of names use weights estimated on the other group, following the [original split](../tools/fit.py). Of 436 labelled pictures, 403 had another family to compare and 161 of those had a shared flower hue.

| Labelled pictures | Correct name first, original → colour | Correct name in first five, original → colour |
|---|---:|---:|
| First half of names, 188 pictures | 45 → 46 | 98 → 99 |
| Second half, 215 pictures | 52 → 55 | 96 → 94 |
| **Total, 403 pictures** | **97 → 101** | **194 → 193** |

Six right names gained first place and two lost it. Three entered the top five and four left. [R195](../packets/deck/R195.jpg) pot marigold rose from fifth to first. [R131](../packets/deck/R131.jpg) scabiosa fell from first to second. The top-five count missed the [planned condition](PLAN.md) for adopting the extra score routinely. Keep the two columns side by side. These comparisons test consistency across historical paintings. They cannot establish a plant's natural colour.

## Which assignments change?

Only 24 of 86 have comparable flower colours on both sides. Four more have colour only on the MS 408 side, so only competing names receive an adjustment. Of 78 assignments with a labelled picture, seven move up, eleven move down and sixty stay put. Eight lack a labelled picture. No earlier verdict changes automatically.

- On f23v, borage rises from 34 to 17. On f18r, pot marigold drops from 3 to 9. Both warrant checking the placement of paint before using either as a clue to the writing.
- On f9v, pansy goes from 20 to 21 because another plant overtakes it. The pansy score itself is unchanged. The table keeps only the blue both original readers recorded. The [photograph](../../plant-colour/index.html#s20) and fresh readers preserve the lower petal contrast.
- On f44v the feature rank stays at 60. The two original readers did not classify the ribbed heads as definite flowers. The new panel choice depends on the caps.

## Reproduction

Run `python3 analysis/claim-review/colour/review.py` with NumPy, then `python3 analysis/claim-review/tools/names_table.py`. [The script](review.py) checks each available baseline against [the original scores](../results/plant-fit.tsv). The [control rows](controls.tsv) show both ranks for each picture. The [assignment rows](assignments.tsv) keep both original answers, the shared hues, the reason for missing comparisons and the score adjustment.

Require both readers to mark a definite flower and agree on a hue. The [small drawings](../design/AMENDMENTS.md#L95) had one grey view. Combine pink and crimson with red, peach and rust with orange, and the blue range under P6. Ignore white, grey, ambiguous or absent colour. Split one vote among shared hues. Within each reference family average the votes for each name. Use the same smoothed log frequency ratio as [the original features](../tools/blindid.py). Scale the weight by agreement across book families above the rate for different plants and cap it at half the strongest structural feature. This gives weights of 0.335 and 0.500 in the two tests and 0.500 for the manuscript. A whole-flower score loses the location of each hue, which is why the reader observations matter.
