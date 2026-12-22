# Catalogue plates

These PNGs are full-page renderings with Poppler, including the publication captions and surrounding context. They carry no extra visual detail beyond the source PDFs. The original catalogue photographs are embedded in the complete unmodified volumes. To reproduce them from the ricettari folder, use the commands below.

```sh
pdftoppm -f 291 -l 291 -singlefile -png -scale-to 1750 originals/napoli.pdf derived/napoli
pdftoppm -f 58 -l 58 -singlefile -png -scale-to 1800 originals/bellezza.pdf derived/padova47r
pdftoppm -f 59 -l 59 -singlefile -png -scale-to 2300 originals/bellezza.pdf derived/fanzago
pdftoppm -f 114 -l 114 -singlefile -png -scale-to 2000 originals/bellezza.pdf derived/padova55r
```

[Chiara Ponchia, Naples plate 42c](https://www.bv.ipzs.it/bv-pdf/007/MOD-VP-24-01-015_7224_1.pdf#page=291) · [local PDF](../originals/napoli.pdf#page=291) · [Naples 7v–8r](napoli.png)

[Chiara Ponchia, Padua figures 4, 6 and 26b](https://bupd.cultura.gov.it/wp-content/uploads/2023/07/0cd0b741de10d55bc025d869c46a93fd.pdf#page=58) · [local PDF](../originals/bellezza.pdf#page=58) · [604, 47r](padova47r.png) · [Fanzago, 1r](fanzago.png) · [604, 55r](padova55r.png)
