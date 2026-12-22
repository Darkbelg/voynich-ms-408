# Checking the reserve cup counts against the two reports

**On the same scan, a larger distance between the left edges of the shafts and the double loop is a useful reason to look for two open cups.** Both readers marked two at all three places where the book puts both cups under one ink number. This supports counting the curves separately for comparison. Their linguistic status remains open.

On [f81r, row 9](../../../../../analysis/reading-book/index.html#147/147009008/0), ink 147009008–019, x719–1154 y1230–1337, the two reports place the left edges of the first pair of bodies at x790 and 847, 57 px apart. The second pair is at x1016 and 1091, 75 px apart. They give one open cup in the first interval, though both question the following loop and tail. In the second, both give two cups at x1046 and x1069–1070 with separate upper tips and nearly meeting feet. The book groups both at ink 147009017. The first interval measured from book box edges was 70 px because the G3 box starts 14 px left of the reported body. [Report 1, lines 8–20](../../../../../analysis/reading-book/evidence/cupnumber/quill/1.tsv#L8-L20) · [Report 2](../../../../../analysis/reading-book/evidence/cupnumber/quill/2.tsv#L8-L20) · [Local photograph](../../../../../images/147_81r_1006220.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006220)

## What can be scored

I parsed the original 22 TSV reports for 59 rectangles on ten reserve scans. Three rectangles contain two consecutive frames. Across 61 of 62 frames, both readers give the book count if bracketed G296 readings are included. Four of those 61 have at least one bracketed cup. The subsets below require the stated condition in **both** reports. Firm means unbracketed group assignments. An unresolved G3 tip can remain. Matching counts do not imply matching tip readings.

| Included readings | One | Two | Book count matches | Book left edges | Reader 1 left edges | Reader 2 left edges | Book interior points |
|---|---:|---:|---:|---:|---:|---:|---:|
| Include tentative cups and anchors | 30 | 31 | 61/61 | 48/61 | 54/61 | 54/61 | 58/61 |
| Firm cups | 30 | 27 | 57/57 | 45/57 | 51/57 | 51/57 | 55/57 |
| Firm from G3 through G64 | 24 | 21 | 45/45 | 37/45 | 42/45 | 42/45 | 44/45 |
| Firm from G1 through G75 | 21 | 19 | 40/40 | 34/40 | 38/40 | 38/40 | 39/40 |

One unresolved case affects every denominator. On [f81v, row 18](../../../../../analysis/reading-book/index.html#148/148018022/0), ink 148018022–027, x1771–2135 y1457–1558, both reports tentatively give G87 at x1867. Both rims meet the next loop at x1888. A cup closed by its neighbour remains possible. I left the first count blank and retained the second frame in the rectangle. A prediction of one cannot settle whether the trace is a cup at all. [Report 1, lines 20–25](../../../../../analysis/reading-book/evidence/cupnumber/sage/1.tsv#L20-L25) · [Report 2](../../../../../analysis/reading-book/evidence/cupnumber/sage/2.tsv#L20-L25) · [Local photograph](../../../../../images/148_81v_1006221.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006221)

## Which rule fails

Using the development midpoint of 64.25 px between the left edges of G3 and G64, each reader's measurements miss the same seven doubles and no singles. Four misses are on f80r. In all 85 unlike pairs on the same scan the double has a larger interval for reader 1. Reader 2 has 84 larger and one tie at 54 px between ink 145006008 and 145030032. Reader 2 questions the second cup in the former. Requiring firm cups leaves 69/69 larger for both readers. Pairs reuse sites from only eight scans. They test relative width given two unlike counts. They cannot supply a count in isolation.

The [book interior measure](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry.md) tries two above 46.625 px from three quarters across G3 to the centre of G64. The reports supply no right edges for this calculation. Its clearest miss is [f107v, row 8](../../../../../analysis/reading-book/index.html#192/192008038/0), ink 192008038–043, x1829–2027 y516–618. At 46.75 px it suggests two. Both readers give one open cup with a lower stroke touching the next lobe and place the two body edges 58 or 59 px apart. The other misses, 145006008 and 199034038, have doubtful G64 readings. [Report 1, lines 8–13](../../../../../analysis/reading-book/evidence/cupnumber/umber/1.tsv#L8-L13) · [Report 2](../../../../../analysis/reading-book/evidence/cupnumber/umber/2.tsv#L8-L13) · [Local photograph](../../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263)

This check reuses book-selected locations. The readers saw the cups while measuring, and the boxes may reflect the decisions under test. Two curves may simply occupy more room. To test restoration, a reader would need to locate the anchors with the intervening ink hidden, and the cutoff would have to be fixed before scoring a new passage. These reports alone yield no translation.

## Reproduction

Run `python3 -B analysis/reading-book/evidence/cupnumber/independent/readers.py`. The [script](../../../../../analysis/reading-book/evidence/cupnumber/independent/readers.py) finds G3 variants and G64 in each packet report before matching [rectangles](../../../../../analysis/reading-book/evidence/cupnumber/areas.tsv) to [book cases](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-cases.tsv) in left-to-right order. G13 is expanded in the book selection. Each assigned G296 part counts, even when two share an ID. The [case table](../../../../../analysis/reading-book/evidence/cupnumber/independent/readers.tsv) preserves both source line ranges, original group labels, brackets and x coordinates. The [reader instructions](../../../../../analysis/reading-book/evidence/cupnumber/task.md) specify measurement at body height. This audit used the reports without a fresh visual reading.
