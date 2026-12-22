# Wagner’s comparison figures

[Inventory](../wagner.tsv) · [Coverage and exclusions](coverage.tsv) · [Figure coordinates](figures.tsv) · [Reviewed identifications and crops](readings.py)

Eva-Maria Wagner, *Untersuchungen zu Lesbarkeit und Aussagekraft von Pflanzendarstellungen in mittelalterlichen Kräuterbuchhandschriften am Beispiel des Codex latinus monacensis 28531* (Freiburg, 2006). [Saved dissertation](../../../north-italy/herbals/originals/wagner-study.pdf) · [FreiDok 2936](https://freidok.uni-freiburg.de/files/2936/ETC8E6ksNFx7t_Bv/Diss_Eva_Wagner.pdf) · [register, line 1224](../../../north-italy/herbals/sources.tsv#L1224) · [saved text](../../../north-italy/herbals/derived/wagner.txt).

## Coverage

All 157 figures listed on printed pp. 206–208 ([PDF pp. 216–218](../../../north-italy/herbals/originals/wagner-study.pdf#page=216)) occur in the audit. Of these, 125 yielded one entry and 12 yielded two entries. There are **149 records in 13 manuscripts**, including 59 from Clm 28531. A second plant in fig. 3.5 remains unnamed. In fig. 3.93 the scene is called Artemisia but the presence of a recognisable plant is uncertain. We include the medieval depictions of fungi, arils and parasitic plants within the herbal series. A shared illustration of host and parasite stays together. The notes distinguish cases where only the host appears. Neighbouring fragments at the edge of a reproduction have no separate entry.

We excluded the transmission diagram, nine printed illustrations, Gesner’s 16th-century manuscript drawing and nine repeat views of the same drawings. The audit links six repeats to [Purdue JAC](../purdue.tsv), one Sloane 4016 illustration to [plates](../plates.tsv), and one each in Egerton 747 and Basel K II 11 to [other sources](../others.tsv). The 78 rendered pages include PDF p. 119 as evidence for the Basel repeat. Printed pages are ten lower than PDF pages. The inventory covers illustrations reproduced in the dissertation. A plant that appears solely in an appendix listing has no picture row here.

## How to read the entries

Wagner’s figure list supplies manuscript, location and historical name. Table 2 on [pp. 43–44](../../../north-italy/herbals/originals/wagner-study.pdf#page=53) describes the comparison witnesses and naming conventions. Her historical spellings can derive from an edition. They are not new readings of the photographs. Dates also follow pp. 28 and 164 for Clm 28531 and Vienna 2277. We use the shared century for Vienna 93 with Wagner’s narrower date in each note. We leave the date of Plut. 73.41 open.

Wagner’s chapter discussions and [table 1, p. 20](../../../north-italy/herbals/originals/wagner-study.pdf#page=30) supply comparisons and proposed identifications. We checked the Munich entries against [appendix 2, pp. 222–229](../../../north-italy/herbals/originals/wagner-study.pdf#page=232) and Vienna 2277 against [appendix 4, pp. 245–246](../../../north-italy/herbals/originals/wagner-study.pdf#page=255). Scientific names are historical study attributions. Where Wagner distinguishes the plant drawn from the one named or supplied as a drug, consult the note before using the taxon field. Names separated by pipes may denote alternatives, variants, host and parasite, or distinct readings of picture and name. The case of Grias illustrates an insecure name attached to a repeated drawing, pp. 149–151.

We retain discrepancies. Clm 28531 Cimbalaria appears at 39v in fig. 3.73 and appendix 2 but 38v in table 1. Ypericon is 151v in fig. 3.87 and 151r in appendix 2. Vienna 2277 fig. 4.4 gives 28r while appendix 4 gives 38r. Clm 28531 fig. 4.3 has competing Ruscus identifications.

## Rebuild

From the repository root, run `python3 -B analysis/herbal-index/inputs/wagner/build.py` with Pillow and Poppler. It checks the source digest, figure count, cross-references, crop bounds and identification coverage. It uses the saved coordinates and renders missing page JPEGs with pdftoppm at 122.4 dpi. The 12 split figures have additional reviewed coordinates relative to the original figure. Some rectangles overlap to preserve crossing branches.

To regenerate [figures.tsv](figures.tsv) first, run `python3 -B analysis/herbal-index/inputs/wagner/extract.py`. It reads the saved text of the figure list, locates each caption independently in Poppler XML at scale 1.7, joins adjoining image strips, and requires one corresponding figure on the listed page. We inspected the rendered figures for duplicate views, adjacent drawings and position within paired images. The [coverage table](coverage.tsv) records whole-figure coordinates, including each exclusion. The [inventory](../wagner.tsv) gives the final crop for each included entry.
