# Venetian cooking as a comparison

[Simone Pregnolato’s edition](https://corpus.atliteg.org/testi/libro-per-cuoco/11) ([offline transcription](originals/cuoco-reading.html), HTML line 267) gives *Libro per cuoco*, Rome, Biblioteca Casanatense 255, ff. 1r–51v. The [AtLiTeG record](https://corpus.atliteg.org/opera/libro-per-cuoco/11) ([offline](originals/cuoco.html), lines 305–319) assigns the copy to Venice in the late fifteenth century. Use this date for the witness. [Source log](sources.tsv).

[Pregnolato, chapter 7, pp. 131–132 and 148–149](https://iris.unito.it/bitstream/2318/2156030.2/3/2026_Ricette%20e%20ricettari.pdf#page=160) identifies strong Venetian language features but notes that a full linguistic study is pending. A related late fourteenth-century fragment, Marciana Lat. XIV 232 (4257), no. 142, mixes Tuscan and Veneto features. Keep the two in the same culinary tradition. The study could be checked online only. See the [download record](sources.tsv).

Run [check.py](check.py) with Python 3 to verify checksums and count blocks. The index lists 272 cards with duplicated bodies. The edition in manuscript order has 136 recipe blocks, starting on f. 5r and ending in an incomplete item on f. 51v. Nine blocks contain the literal spelling *olio* after replacing HTML tags with spaces, ignoring case and retaining headings and notes. This preliminary count omits variant spellings. Exclude the opening index, headings, editorial notes and numbering from running text and preserve them separately. Roman headings and leading numbers can disagree.

* On ff. 16r–v, XXXVI, *Herbetella de Quaressima*, oil appears both with herbs in the opening and with a cooking step later. On ff. 35r–v, XCV, *Torta de pesse*, the cook switches between words and Roman numerals for measures.
* On ff. 50v–51r, CXXXIV, the quince preparation distinguishes a version for the sick. Flag dietary material before comparing culinary and medical instructions.

Use this as a genre control for I9 and N4. If a method recovers the same words across genres it may detect shared recipe language. That alone cannot identify a specifically medical instruction in MS 408. No claims about the manuscript have changed.
