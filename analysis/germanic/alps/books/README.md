# Old Czech medicine and the Vodňany herbal

23 December 2026. Could related readings for a heading and the opening of a plant entry identify the language? The [Czech Language Institute's description](https://ujc.cas.cz/cs/publikace/knizni-publikace/staroceske-knihy-lekarske/) ([offline](originals/ujc.html), [cover](originals/cover.jpg)) describes a mid-fifteenth-century collection with both medicine and zodiac material. For the actual wording below I used Alena M. Černá's electronic editions at the Institute, [catalogue](https://vokabular.ujc.cas.cz/moduly/edicni/seznam-edic/datace-asc/strana) ([offline](originals/list.html)). Each [edition page](locations.tsv) has an original link, local path and folio references.

## A Latin name can accompany Czech prose

**KNM II F 2, around 1410.** [Charles University](https://manuscripta.cz/manuscript/KNM_II_F_2/) ([offline lines 106–108](originals/vodnany.html#L106)) records Czech origin and Vodňany municipal ownership on f2r. The place of copying is open. [Herbaria manuscripta](https://herbaria.phil.muni.cz/cs/node/292) ([offline](originals/herbaria.html#L476)) identifies ff. 259r–285v. Dana Stehlíková [pp. 180–181](https://www.phil.muni.cz/inet-doc/1020037#page=180) ([offline](originals/prachatice.pdf#page=180)) traces the dependency on Latin, distinguishes referrals from full entries and describes the position of Latin names, often in remaining space after the previous entry.

- [f262r](https://vokabular.ujc.cas.cz/moduly/edicni/edice/1c50e040-5397-4ee0-bb45-31970e9f5f35/plny-text/s-aparatem/folio/262r) ([offline](originals/LekVodn/006.html), [line 7](data/LekVodn.txt#L7)) has *Iusquiamus* and *Blén* for henbane.
- [f264v](https://vokabular.ujc.cas.cz/moduly/edicni/edice/1c50e040-5397-4ee0-bb45-31970e9f5f35/plny-text/s-aparatem/folio/264v) ([offline](originals/LekVodn/011.html), [line 12](data/LekVodn.txt#L12)) has *Plantago* and three vernacular alternatives beginning with *Jitrocěl*.
- [f273v](https://vokabular.ujc.cas.cz/moduly/edicni/edice/1c50e040-5397-4ee0-bb45-31970e9f5f35/plny-text/s-aparatem/folio/273v) ([offline](originals/LekVodn/029.html), [line 30](data/LekVodn.txt#L30)) has *Papaver* and *Mák*, followed by a distinction between black and white poppy. The conception reference immediately **before** *Papaver* belongs to the preceding passage.

These editorial juxtapositions show why a plant name need not recur with the same spelling in prose. They do not identify [any Voynich drawing](../../../../PLANTS.md) or establish that a given inscription is a name. Test an independently anchored pair of labels against the order of the associated descriptions before assigning a language.

## Coverage and checks

| Edition | Source extent in the catalogue | Extracted words before scoring |
|---|---|---:|
| [LékVodň, 2012](https://vokabular.ujc.cas.cz/edice/LekVodn/) · [first page](originals/LekVodn.html) | KNM II F 2, ff. 259r–285v | 16,218 |
| [LékFrantMuz, 2021](https://vokabular.ujc.cas.cz/edice/LekFrantMuz/) · [first page](originals/LekFrantMuz.html) | Anonymous Franciscan, KNM IV H 28, ff. 27r–92v, 1444 | 14,083 |
| [Urine and pulse, 2021](https://vokabular.ujc.cas.cz/edice/LekMuz_O_moci/) · [first page](originals/LekMuz_O_moci.html) | Same volume, ff. 1r–26r | 5,696 |
| [Remedies attributed to Křišťan, 2025](https://vokabular.ujc.cas.cz/edice/LekYale/) · [first page](originals/LekYale.html) | Mellon MS 9, ff. 69r–76v, around 1440 | 4,237 |
| [Women and children, 2011](https://vokabular.ujc.cas.cz/edice/LekZen/) · [first page](originals/LekZen.html) | Moravská zemská knihovna A 112, 122 leaves, second half of the 15th century | 25,725 |

[Source register](sources.tsv) covers all 191 successive HTML pages in the five editions with their critical apparatus. [Download script](download.py) follows their Next links. Select by passing the five work IDs from [works.tsv](works.tsv). The [separate short text](https://vokabular.ujc.cas.cz/edice/LekNeduh/) ([local entry page](originals/neduh.html)) served only to check navigation. No claim about its wording is used.

Run `python3 -B analysis/germanic/alps/books/extract.py` to verify the pages and regenerate the texts offline. Each row corresponds to one web page, which may span several folios. The last visible folio markers for the last two editions are 76r and 118r. The site gives repeated or skipped page labels in places, including 76v to 79v for A 112. I used the complete linked reading sequence as published. I did not reconstruct omitted material. Nine identical split words shared by adjacent pages with the same boundary folio count once. See *split_word* in [locations.tsv](locations.tsv). Headings, foreign words, supplied readings and punctuation remain in the extracts. Apparatus, tooltips, marginal and interlinear annotations identified by the site, page numbers and picture placeholders drop out. Spaces at folio breaks follow the website. These edited spellings cannot measure the original abbreviation inventory.
