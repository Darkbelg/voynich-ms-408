# Plant inventory inputs

Each TSV at this level supplies one collection of illustrated material. A book can appear in more than one file. Coverage tables, name lists, extraction scripts and audit notes live in the corresponding subdirectory. Follow that directory’s README to rebuild from the repository root.

Each tab-separated UTF-8 row records a picture or a missing catalogue position. Separate distinct drawings where practical. Keep combined subjects together when their boundaries are unclear. Multiple names for one illustration belong to a single row. Retain uncertainty and conflicting labels. Do not assign a plant solely on the basis of its similarity to MS 408.

| Field | Meaning |
| --- | --- |
| id | Stable unique key for the illustration, using lower case ASCII letters, digits and hyphens |
| book | Shared short code for the manuscript or source collection |
| title, date | Institution and shelfmark, historical date when known |
| location | Folio, scan or page with position where applicable |
| status | named, unnamed, group, uncertain subject or missing image. The stored codes are named, unnamed, group, uncertain and missing |
| label | Historical name, catalogue or edition wording, including variants where available |
| common, taxon | Vernacular or scientific identifications, possibly supplied by a later editor. A vertical bar often separates alternatives |
| image | Local page image, possibly a rendering from a PDF. Empty for a missing picture |
| box | Left, top, right, bottom in pixels of the page image, excluding the right and bottom limits. Empty for the whole image |
| original, url | Original local recording and online source. PDF locations use one-based page numbers |
| register | Existing source record with original checksum, including its physical starting line |
| note | Attribution, competing names, qualifications and image limits |

All local paths start at the repository root. The [main builder](../build.py) adds the input filename and row location, writes [the merged table](../plants.tsv) and generates the comparison views from the supplied rectangles. The [archive checker](../archive.py) verifies the original bytes against the earlier registers.
