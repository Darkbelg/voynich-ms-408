# Manuscript shelf illustrations

[Browse the pictures](../../index.html#index/shelf) · [Latest 29](../../index.html#index/latest) · [Search all reviews](../../index.html#shelf) · [Coverage by shelfmark](coverage.tsv) · [Drawing locations](locations.tsv)

## Scope

The review follows the [shelf catalogue](../../../manuscript-shelf/catalogue.tsv) through all three acquisitions. The [first 15](../../../shelf-study/README.md), [next 13](../../../shelf-comparison/README.md) and [latest 29](../../../manuscript-shelf/latest.html) include 12,819 published views. These count covers, blanks, calibration targets and repeated exposures. The index counts pictures. A manuscript can contribute no pictures or several hundred, and one view may have several entries.

Readers screened the numbered views of each volume in order and inspected candidate pictures and inscriptions at larger sizes. Each [review](reviews/) states how the entries were chosen. Very small and faint drawings can escape a contact-sheet screen. The project keeps separately rooted pictures apart where practical, and treats an inseparable group or a harvest scene as one entry. Interleaved plants can have overlapping crops. A group can repeat a species shown elsewhere. A picture count is never a count of species.

We included later illustrated comparators with their dates, including [LJS 278](reviews/ljs278.md) from 1595. We excluded incidental vegetation, ornaments, show-through, repeated photographs and names occurring only in prose without a corresponding picture. A zero records the outcome of that search. It says nothing about which plants the author knew or described. The [review of Wellcome MS.575](reviews/g3zxd4t8.md) illustrates this distinction.

## Reading the evidence

Each file under [plates](plates/) records one book in published view order. The first field is the one-based view. Boxes use left, top, right and bottom in the full shelf page image, measured from the upper left and excluding the final limits. An empty box selects the entire page. The view and item within it form the new picture ID. Keep their order stable when correcting readings. The shelf viewer lets readers turn the page from the picture to a heading on the next side.

The [Wellcome MS.335 openings](well335-openings.tsv) connect each picture to its entry. In 49 of 116 cases the opening is on the next page. For example, [view 273](../../../manuscript-shelf/books/jcufy2hj.html#273/6) ([original picture](https://iiif.wellcomecollection.org/image/b21366408_MS_335_0273.JP2/full/1600,/0/default.jpg)) leads to *Nenufar* on [274](../../../manuscript-shelf/books/jcufy2hj.html#274/6) ([original entry](https://iiif.wellcomecollection.org/image/b21366408_MS_335_0274.JP2/full/1600,/0/default.jpg)). The comparison page links directly to the opening whenever it falls on the next side. See the [placement review](reviews/jcufy2hj.md).

Names are working readings or attributed catalogue terms, with vertical bars separating variants and alternatives. A question mark can concern a single letter, a label or its association with the picture. Some entries preserve only a fragment or qualifier. Names can occur in a later hand. Check the note in the plate table and the linked source. Common and scientific names require separate support. The index searches non-Latin scripts directly without transliterating them. The existing [name comparison](../../match.py) uses Latin spelling keys and supplied glosses. Every picture participates in the [visual comparison](../../pictures.md), including entries without a usable label.

For [Sloane 4016](reviews/sloane4016.md), the [mapping](sloane.tsv) preserves 19 older comparison IDs, earlier image crops, names and sources. The corresponding view, box and new reading remain in the [full review table](plates/sloane4016.tsv). Both sets of labels participate in name search. The 475 illustrations in this review contribute 456 new records. The 19 mapped subjects enter the visual comparison only once.

## Source trail and maintenance

The [page register](../../../manuscript-shelf/views.tsv) gives each local original, source URL, rendered page and image checksum. The [source register](../../../manuscript-shelf/sources.tsv) supplies institution, retrieval date, version and original checksum. The shelf’s [edition notes](../../../manuscript-shelf/README.md) cover reproduction, page order, image credits and rights. Oxford photographs are © Bodleian Libraries, University of Oxford, CC BY-NC 4.0. Crops and thumbnails are derived files. The British Library digitised Sloane 4016 with support from M. Moleiro and describes it as public domain in most countries other than the UK.

Run the following from the repository root with Pillow and NumPy installed.

```sh
python3 analysis/herbal-index/inputs/shelf/build.py
python3 analysis/herbal-index/inputs/shelf/build.py --check
OPENBLAS_NUM_THREADS=2 python3 analysis/herbal-index/build.py
python3 analysis/herbal-index/check.py
```

The [importer](../../shelf.py) regenerates [new rows](../shelf.tsv), the coverage table and locations from the reviewed inputs. The main build calls it automatically. Both build and check require one plate table and one review per shelfmark, even when the table contains only its header. A new volume without a review stops publication. Use [sheets.py](sheets.py) with the shelf ID to produce temporary numbered contact sheets. The [input instructions](WORK.md) give the row format.
