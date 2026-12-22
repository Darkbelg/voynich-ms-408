# Reviewing a shelf volume

Use the repository root as the working directory. Find the shelf ID in the [catalogue](../../../manuscript-shelf/catalogue.tsv) and the [page register](../../../manuscript-shelf/views.tsv). Read the [project instructions](../../../../AGENTS.md). Use the [definitions](../../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../../dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](../../../dictionary/10-review/visual/reader-guide/variants.png) from the start. Catalogue the historical images independently of any proposed Voynich identities.

1. Screen the complete sequence in order. Run `python3 analysis/herbal-index/inputs/shelf/sheets.py jcufy2hj` for example. Optional arguments after the shelf ID are the first view, last view, columns, rows, width and height. The output shows published view numbers. Check individual candidates in the full page images. A thumbnail alone is insufficient for a caption reading.
2. Check any previous examples against the originals. Inspect the heading, captions, surrounding text, neighbouring views and archived catalogue. Record variants, gaps and uncertain links. Split separate drawings where practical. Keep one group when their boundaries remain unclear. Mark overlapping crops in the notes. Exclude decoration, show-through, duplicate exposures and text without a picture.
3. Save a UTF-8 TSV under `plates/` named after the shelf ID. Preserve underscores. Follow the [Wellcome example](plates/jcufy2hj.tsv). Use its header alone if there are no qualifying pictures. Keep rows in published view order. Within a view, the item number determines its ID. Check existing links before moving any row.
4. Save the companion account under `reviews/` using the same ID and a Markdown extension. Give the sequence screened, inclusions, exclusions, label conventions, and limits. Link any additional sources to the original and the offline copies. Check the [input format](../FORMAT.md) and [build instructions](README.md) before publishing.

| Field | Content |
| --- | --- |
| view | One-based published view in the page register |
| position | Printed page, folio or placement where useful |
| box | Left, top, right, bottom in full page pixels, comma-separated. Leave blank for the whole page. |
| status | named, unnamed, group or uncertain |
| label | Historical wording or attributed catalogue label. Mark doubtful parts with a question mark. Separate alternatives with a vertical bar. |
| common, taxon | Supply only with documented support |
| note | Evidence and location, expansions, doubts or reason no name is assigned |
