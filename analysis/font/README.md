# MS 408 Forms

[Photographic keyboard](index.html) · [Download the font](MS408Forms.ttf) · [Dictionary](../dictionary/10-review/visual/symbols/index.html) · [Side-by-side book](../parallel/index.html) · [Research notes](notes/index.html)

Use the font directly in the offline pages. No installation is required. Select the manuscript detail on a keyboard tile to insert that form. Select its folio link to check the location in the book. **Copy line** copies plain text. Choose MS 408 Forms in a destination application with OpenType support to see the same drawings. Other fonts will display the stored Unicode keys.

## What the font records

The typeface covers the **34 assigned keys** in [groups.tsv](../parallel/groups.tsv), the extended G7 arm, and three whole G13 forms with one to three recorded slants. It also draws ten combinations of five tall forms with the two upper-left tip modifiers. The [photograph register](references.tsv) gives original pixel boxes, angles, local files, Yale links and hashes. The examples follow the [book covers](../parallel/samples.js), the [guide](../dictionary/10-review/visual/reader-guide/index.html) and the [G19 record](../dictionary/10-review/visual/readings/114.txt). A group with no assigned glyph retains its G number and photographic evidence.

At [f115r](../../images/203_115r_1006274.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006274)), line 19, x1752–2203 y1320–1466, compare inks 203019048–061. Both tall forms occur before a low pair. The first has a left loop and two shafts. The second has a free tip and one shaft. The [original readings](../interchange/crossings/row-readers.tsv) preserve doubt about the last descent. The gap helps compare the samples. A boundary between words remains open.

* A level upper-left join leaves the tip unspecified. A raised free tip and a returning loop require a recorded choice. Unclear, unreviewed and disputed shapes remain distinct in the source records. The font has no authority to settle them.
* G3 and G7 have different shaft structures. G3a and G3b describe left tips. G7a and G7b describe arm length. A low bar crossing the tall part remains one G4 or G6 location. A pair beside the shafts is separate.
* G13 in the general key represents the arch and bowl without asserting the number of short slants. For individual locations with one, two or three documented slants, the whole-form glyphs show those slants. Use the book's **Separate slants** for inspection.
* The drawings standardize proportions and some details such as right loop closure. The rarer signs, including diagram marks, follow their indexed examples. The group count, character boundaries and any linguistic interpretation remain open.

## Maintenance

Keep source IDs, keys and guide counts stable. The [stylesheet](forms.css) limits the font to sign keys and their modifiers. Put the family first on sign-bearing text and keep each modifier with its base. Native menus may use G numbers with the font preview in the page. For canvas wait for the font and use geometric precision before measuring text. The standalone gallery embeds this same font. Raw Unicode and ASCII fields are research data. The [notes reader](notes/README.md) handles Markdown displays.

From the project root, use Python 3 with fontTools 4.67.0 for the font, libvips for the colour crops, Pillow with libraqm and Fontconfig for the checks, and markdown-it-py for the notes. Chrome is optional for browser tests.

```sh
python3 analysis/font/make.py
python3 analysis/font/preview.py
python3 analysis/dictionary/10-review/symbol_gallery.py
python3 analysis/dictionary/10-review/check_symbols.py
python3 analysis/font/notes/build.py
python3 analysis/font/check.py --browser /usr/bin/google-chrome
```

The gallery generator also refreshes the dictionary exports from current decisions. After a font change, check the desktop editor, the visual book and all affected image exports against their photographed examples.
