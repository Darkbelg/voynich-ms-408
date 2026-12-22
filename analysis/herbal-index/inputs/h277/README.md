# Montpellier, BU Historique de Médecine H 277

I found three named plant drawings in 334 scans. The [index](../h277.tsv) gives bounding boxes in original pixels. The [scan audit](coverage.tsv) accounts for each canvas in order, including covers. Calames names the same three drawings in [Description physique, line 88](../../../north-italy/origins/originals/calames.html#L88) ([ABES record](https://calames.abes.fr/pub/ms/D01041393)). I kept its rubric spellings and the catalogue's century for the collection. The English names translate the entries. I leave the species and precise dates of the drawings open.

| Drawing | Check the association |
| --- | --- |
| Betony | [2r](../../../north-italy/origins/originals/h277/009.jpg) ([SCDI](https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/01385940/doc/first/original)). De betonica appears immediately above the sprig at the foot of the left column. |
| Greater centaury | [12r](../../../north-italy/origins/originals/h277/029.jpg) ([SCDI](https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/01385857/doc/first/original)), upper left. The rubric ends [11v](../../../north-italy/origins/originals/h277/028.jpg) ([SCDI](https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/01385773/doc/first/original)), right column. The text begins below the tall sprig on 12r. |
| Lesser centaury | Same 12r, upper right. The rubric ends the left column. A small, pale branching top survives above the right column, around (650,110). The catalogue and page layout support this association. Very little of the plant is visible for comparing shapes. |

The local [previous study](../../../north-italy/origins/findings.md#L25) and [comparison](../../../rescan/readers/h277.md) pointed to 2r and 12r before screening. I viewed all scans on contrast-adjusted sheets and checked scans 008–067 again on sheets highlighting yellow marks using green minus blue in the ordinary RGB JPEGs. I checked candidates in the original colour photographs. The yellow patches on 11v at (805,447)–(966,606) occupy space below a heading but lack a clear stem or leaf outline. I excluded them and the many unfilled spaces under rubrics. Tiny or faded additions could escape this screen. These three illustrations supply named examples for comparison. They do not establish a reading in MS 408.

The [photograph register](../../../north-italy/origins/images.tsv) and [source register](../../../north-italy/origins/sources.tsv) give provenance, retrieval dates, URLs and checksums. The [local manifest](../../../north-italy/origins/originals/manifest.json) ([Montpellier SCDI](https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/012583/manifest.json)) supplies the folio labels. All canvases are available locally as JPEGs.

From the repository root, run the first command to verify the sources and rebuild the tables. The second regenerates the screening sheets for inspection.

```sh
python3 analysis/herbal-index/inputs/h277/build.py
python3 analysis/herbal-index/inputs/h277/sheets.py /tmp/h277-sheet
```
