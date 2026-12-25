# Does the Ulm text supply twelve unused comparisons?

25 December 2026 · [Protocol](../first-plan.md#1-lock-the-evidence-before-asking-the-ai) · [Prior line ranges](german-prior.tsv) · [Reproduction](german.py)

**I found six leads in each direction. None has yet passed two independent readings and a check of the masked options.** The source merits review. Its size alone cannot establish a shortage or certify twelve independent families.

The strongest example is [2245–48](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2245). The text calls for *wegrich* seed with the herb, then “the leaves or seed”, then baking and giving it once to eat. A link could identify the plant behind the second mention. Copying “seed” would miss the alternative.

## What was already in view?

The [F120 selection](../../../germanic/ref/witnesses.tsv#L9) has 3,201 layout lines on 157 page sides, with jumps before ff. 70r, 86r, 93r and 104r. The [diplomatic export](../../../germanic/ref/data/ref_F120_diplomatic.txt) contains 19,773 whitespace groups on 2,952 nonempty lines. It omits headings and tagged Latin. The XML has 199 title starts, the first on line 6. I screened each title through the line before the next title.

* Withhold the [two worked questions](../../3/truth.tsv#L6) with their surrounding sections 497–504 and 1263–1305. I would also withhold [1336–66](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1336) because the lily and chamomile preparations resemble the two methods at 1270–87. See the [earlier product study](../../../sign-analogues/products/README.md#L9), [eye instructions](../../../sign-analogues/writer/README.md#L9), [water spellings](../../../rescan/distinct/retry/prior-work/README.md#L57) and [powder comparisons](../../../reference-plan/fourth/history/README.md#L18).
* I searched available project sessions from 23–25 December before 21:20 UTC on the 25th for the work, file and XML identifiers. Prior outputs contained 473 lines matching the four exports exactly after removing line numbers and outer whitespace. I kept strings over six characters unique to one layout line. Adding direct excerpt requests, [indexed examples](../../../reference-plan/fourth/history/matches.tsv#L29), [editorial exceptions](../../../germanic/ref/residual.tsv#L108) and reports gives 536 line numbers. Searches can display a line incidentally. This screen can miss short, clipped or quoted passages. Whole-corpus automated counts alone do not make a recipe a worked example.
* Of 179 title intervals before [2597](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2597), 106 touch those ranges and **73** do not. Five of the remaining 20 touch them. The other **15** are short entries on individual materials beginning [3103](../../../germanic/ref/data/ref_F120_diplomatic.txt#L3103). Their shared wording and different format deserve separate treatment.

## Contrasts to review

Read down each column. Each cell gives one lead. I selected these with the text visible, outside the prior ranges. Keep them for development.

| Same material, changed part or use | Different materials, shared measure or action |
|---|---|
| [1616–20](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1616) and [1669–71](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1669) give *ackerbluͦmē* boiled in wine or mixed with egg white. The second calls it *Agrímoníē*. | [645–48](../../../germanic/ref/data/ref_F120_diplomatic.txt#L645) gives one *quíntlín* each for mastic, frankincense and myrrh. It is a single shared expression. |
| [2047–49](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2047) and [2409–12](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2409) contrast betony as powder in an egg with roots boiled in oil for washing. | [1039–44](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1039) gives *j f③* separately for two oils, then another measure for a longer list. The glyph's expansion needs review. |
| [2173–81](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2173) offers *ꝑeterlíng ſa͗m oder ſtuden*. Check the scope of the alternative. | [1859–65](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1859) boils wormwood and chamomile together before directing the vapour into the ear. One shared verb limits the contrast. |
| [2245–48](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2245) gives the seed and leaves comparison above. | [1943–52](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1943) gives drinking after a mixture, a boiled root and hyssop with wine. Keep the three instructions together. |
| [2283–88](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2283) gives crushed seed in wine, then burning the seed. The second mention omits the plant. | [2005–18](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2005) repeats boiling and drinking with different materials and liquids. A powdered egg interrupts the sequence. |
| [2528–35](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2528) has barley cooked with food and then barley water. Compare the [worked barley water](../../3/curator.md#L33). | [2415–21](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2415) gives boiling clover in water and another herb in vinegar. The uses differ. |

Keep related formulations together even at a distance. [2051–58](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2051) and [2488–94](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2488) both dry goat blood in the sun, mix it with wine and give it lukewarm on rising and retiring. These make one family. A new heading or a change in spelling cannot supply independence.

A shared verb or an omitted name can leave too few visible comparisons. Check three unambiguous spans, five links and a meaningful reassignment per packet before scoring. This screen supplies no reading of MS 408 under [P7](../../../../HYPOTHESES.md#L19) or [L15](../../../../HYPOTHESES.md#L248).

Run `python3 -B analysis/ingredient-readings/next/history/german.py` from the repository root. It checks the hashes and maps the frozen prior ranges to XML title starts. It reads no session files. Klaus-Peter Wegera, Hans-Joachim Solms, Ulrike Demske and Stefanie Dipper, [ReF 1.0.2](https://zenodo.org/records/5793616), [archive](https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz) · [offline archive](../../../germanic/ref/originals/ReF-v1.0.2.tar.gz), member `./ReF-v1.0.2/ref-mlu/F120.xml` · [retrieval and hashes](../../../germanic/ref/sources.tsv) · [transcription notes](../../../germanic/ref/README.md) · [licence](../../../germanic/ref/LICENSE).
