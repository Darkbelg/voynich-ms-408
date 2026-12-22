# The Carrara Herbal

[Inventory](../carrara.tsv) · [Scan audit](coverage.tsv) · [Reviewed boxes and notes](pictures.txt)

The inventory covers 59 plant pictures on 52 pages of British Library Egerton MS 2020, Padua, c. 1390–1404. Run `python3 analysis/herbal-index/inputs/carrara/build.py` from the repository root. The script checks the catalogue and all 600 image checksums, reconciles each catalogue entry, checks crop coordinates and writes both TSVs.

## Evidence

The [British Library catalogue](https://searcharchives.bl.uk/catalog/032-001982947) ([offline copy, line 448](../../../garda-languages/books/originals/carrara.html#L448), “Decoration”, beginning “The plants depicted are”) credits Sarah R. Kyle for the names. The [source register](../../../garda-languages/books/sources.csv) records the catalogue on line 4, the [IIIF manifest](https://bl.digirati.io/iiif/ark:/81055/vdc_100165162636.0x000001) ([local copy](../../../garda-languages/books/originals/carrara.json)) on line 5 and the images on lines 337–936. It gives the British Library URLs, retrieval date 2026-12-19 and SHA-256 checksums. Every inventory row links to the original scan, local and online, and its register line.

I consulted the catalogue and previous [project review](../../../rescan/readers/carrara.md) and [Bouchard review of f. 161](../../../bouchard-overlap/originals/research/2026-11-18-ordre-des-noms/lecture/carrara/LECTURE.md) before screening. I viewed all 600 local scans in order on six 10-by-10 sheets, enlarged the illustrated pages and checked all resulting crops. The audit includes the excluded pages. Very faint marks could escape this screen. Decorative borders, foliage on initials, blank picture spaces, show-through and slivers of facing pages do not count as separate plant pictures.

Labels reproduce the catalogue's quoted forms. Common and scientific names are catalogue proposals. They retain the source's capitalization and uncertainty, with pipes separating multiple values and question marks for qualified identifications. The audit preserves the underlying wording. A named row may still lack an individual species assignment. These images provide historical comparisons and establish no reading in MS 408.

## Decisions

* The catalogue puts both “Del citron” and “Macis” on f. 4v. The citron heading at the top and the fruit tree below are on [f. 4r](../../../garda-languages/books/originals/carrara-018.jpg) ([BL](https://bl.digirati.io/images/ark:/81055/vdc_100165354197.0x000007/full/785,1024/0/default.jpg)). [F. 4v](../../../garda-languages/books/originals/carrara-019.jpg) ([BL](https://bl.digirati.io/images/ark:/81055/vdc_100165354197.0x000008/full/717,1024/0/default.jpg)) opens with Macis and a different tree.
* Of 54 catalogue entries, one repeats the same violet on [f. 94r](../../../garda-languages/books/originals/carrara-198.jpg) ([BL](https://bl.digirati.io/images/ark:/81055/vdc_100165354197.0x0000bb/full/728,1024/0/default.jpg)). The [bath sponge on f. 14r](../../../garda-languages/books/originals/carrara-038.jpg) ([BL](https://bl.digirati.io/images/ark:/81055/vdc_100165354197.0x00001b/full/790,1024/0/default.jpg)) remains in the audit only.
* Separate specimens receive individual boxes on ff. 7v, 27v, 28r, 46r, 52v and 161r. Some boxes overlap. On [f. 7v](../../../garda-languages/books/originals/carrara-025.jpg) ([BL](https://bl.digirati.io/images/ark:/81055/vdc_100165354197.0x00000e/full/712,1024/0/default.jpg)) I infer left-to-right correspondence with the three catalogue names from the pink heads, serrated leaves and yellow flowers. The pairs on ff. 52v and 161r retain both proposed taxa on each row because the catalogue gives no positions. The three proposed wormwoods on f. 12v accompany one continuous drawing.
* Repeated stalks in a single stand or row count as one illustration on ff. 5v, 11v, 17r and 32r. Each crop is a rectangle in the supplied 1024-pixel-high image. Some plants run to an edge of the parchment.
