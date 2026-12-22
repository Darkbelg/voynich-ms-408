# Page checks from Yale Medical MS 28

All these files are renders of the [offline Paneth PDF](../originals/paneth/volume.pdf) ([Yale](https://collections.library.yale.edu/pdfs/16960307.pdf), [checksum](../sources.tsv)). Numbers in filenames refer to PDF pages, beginning with the title sheet.

- [174](sample-174.png) shows the water carrier and the rubric above him.
- [684](sample-684.png) includes *ligni aloes* in the left column.
- [1215](sample-1215.png) shows the list, the heading and a line break in *su / co* in the description of aloe.

These three details use Poppler's `pdftoppm -scale-to 3400 -x 560 -y 540 -W 1050 -H 1000 -singlefile -png` on each indicated PDF page. The `large-` JPEGs are whole-page renders with the long side at 1800 pixels. The `page-` JPEGs use 670 or 740 pixels to locate titles and check changes in pagination. See [the findings](../findings.md) for links to Yale's full-size scans.
