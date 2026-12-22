# What changed when only separators could differ?

The old rule guesses which of two **already selected** strings follows a preceding group. It guesses `aiin` after EVA `r` or `s`, and `daiin` otherwise. It cannot say whether either occurs in the first place. See [the original computation](../../aiin/compare.py#L18), lines 18–59, and [its saved choices](../../aiin/occurrences.csv). The [handoff](../../../handoff/03-handwriting-and-prior-work.md#L36) pointed to f35v. Bouchard already records [the different divisions](../../bouchard-overlap/originals/research/2026-12-12-initiales-masquees/resultats/12-espaces/uncertain.csv#L79) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-12-initiales-masquees/resultats/12-espaces/uncertain.csv#L79-L80)). This is a retrospective sensitivity check.

## Evidence at the disputed break

[View f35v](case-35v.png) · [TIFF](../../../images/070_35v_1006143.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006143). On line 12, x1110–1480 y1455–1535, I see two narrow stacked-loop shapes followed in each case by a low rounded start, two slants and a return. There is visible space after both stacks. The second low start is mottled. There is also space before each stack. Compare line 17 at x887–1225 y1880–1947, where the second run appears shorter. These are plausible places to draw divisions. No visible delimiter settles which are words.

| Source | Full text after locus identifier | First run | Second run |
|---|---|---|---|
| [ZL 1494](../../../handoff/sources/ZL3b-n.txt#L1494) · [original](https://www.voynich.nu/data/ZL3b-n.txt) | `dchaiin.d.aiin.d.aiin,dal,s` | After `d`, rule guesses `daiin` and misses | Commas disqualify the field |
| [IT 909](../../../handoff/sources/IT2a-n.txt#L909) · [original](https://www.voynich.nu/data/IT2a-n.txt) | `dchaiin.daiin.daiin.dal.s` | After `dchaiin`, correct | After `daiin`, correct |

[Aligned rows 118–119](aligned.csv#L118) and original occurrence rows 218, 1045–1046 show that the preceding group and the target both depend on segmentation.

## Scope of the effect

[New script](sensitivity.py#L56), lines 56–86. For 4,118 shared paragraph identifiers remove only paragraph markers `<%>` and `<$>`, then require both lines to contain only lowercase letters, dots and commas and identical letter streams after dropping those separators. This leaves 1,850 loci. Score each edition separately using its own dots and excluding pairs with commas. Align targets by count of letters through their last letter. The [430 positions](aligned.csv) are the union eligible in either edition. Blank means unscored. Raw locus texts, file lines and offsets are retained.

* 316 agreed on target and outcome, with 262 joint hits and 54 joint misses. Only f35v.12 changed target among the 317 scored by both.
* 111 positions were scored only in IT (80 hits) and two only in ZL (one hit). A count of wins alone conceals which positions were available. Identical letters were required by design, so the 316 cannot estimate manuscript-wide agreement or independent correctness.

## Does punctuation explain the whole pattern?

[Lines 19–54](sensitivity.py#L19) separately reconstruct the earlier firm pairs and assert equality to every saved target and preceding spelling in order. As before, comments and braces disappear, bracketed alternatives become unknown, and breaks across drawings are barred. For the sensitivity check set aside pairs containing an apostrophe in either field before apostrophe deletion. [Three ZL pairs](apostrophes.csv) are affected, just one in the target itself. This checks only apostrophes retained after comment removal.

[Results](sensitivity.csv), lines 2–25. The rule scores 662/778 for ZL and 893/1066 for IT. After setting marked pairs aside it scores 660/775 and 893/1066 against majority guesses of 525 and 648. Even excluding one-letter predecessors it scores 625/735 and 849/1013. The same rule on the project's existing comparison pairs also beats the more common spelling in ZL, with 154 vs 117 for `ain/dain`, 287 vs 209 for `ar/dar` and 207 vs 153 for `al/dal`. IT agrees in direction. This supports a wider constraint on adjoining forms. Both spelling conventions and the writing itself could contribute.

Run `python3 sensitivity.py` in this directory to regenerate the three CSVs. No fitted model, new held-out sample or test of meaning is involved.
