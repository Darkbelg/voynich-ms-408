# Prague Bible, 1488

One Old Czech print from Prague supplies a regional control for [D9](../../../../HYPOTHESES.md#ranked-assumptions). An equal or better fit in Czech would weaken the specificity of a Germanic comparison. A difference could also reflect biblical vocabulary, print layout or spelling conventions. These selections alone cannot identify the language of MS 408.

Anna Michalcová and colleagues, Vienna HTR Winter School 2024, [Medieval Czech, Prague Bible (1488), v1.0](https://zenodo.org/records/14524858), CC BY 4.0, [local metadata and transcriber credits](originals/zenodo14524858.json), [complete released archive with photographs, PAGE XML and text](originals/Bible_prazska_1488.zip). The copy is Vienna, Österreichische Nationalbibliothek, Ink 13.C.5. The ZIP agrees with the repository's published MD5. The [ledger](sources.tsv) records direct URLs, versions, retrieval date and SHA-256 digests.

The [page map](pages.tsv) lists all 31 supplied plain text files in scan order, including the exact output lines and excluded running titles and signatures. The eight discontinuous selections cover Genesis, Joshua, Judith, Psalms, Ezekiel, Luke, Hebrews and Revelation. Use the actual files for coverage, since the advertised folio spans sometimes imply more pages. There is a blank row between selections. Flattening the sample creates seven artificial transitions.

Run `python3 analysis/germanic/alps/czech/extract.py` from the repository root to verify the local archives and rebuild the [two representations](works.tsv). Both use the corrected semi-diplomatic text, preserve case, long s, combining marks, abbreviation symbols and embedded punctuation, and retain chapter rubrics. Whitespace is regularised and tokens with no letter or number are dropped, including a detached continuation mark on scan 1045. Five incomplete endings at the limits of selections remain.

* [Printed, 19,540 tokens](data/czech_prague1488_printed.txt#L5) keeps line divisions and attached continuation signs.
* [Joined, 18,364 tokens](data/czech_prague1488_joined.txt#L5) joins only 1,176 attached final ¬ signs to the following token in the same selection, removing the sign and placing the word on its starting line. The first example joins the two pieces of *nieho*.

Only the Zenodo release above contributes text. The [parallel GitHub archive](originals/2024.zip) from the [2024 project](https://github.com/HTR-School-Vienna/2024--medieval-czech) includes a template citation pointing to an unrelated [Carolingian Latin record](https://zenodo.org/records/10589561) ([local metadata](originals/zenodo10589561.json)). The [following year's corpus](https://github.com/HTR-School-Vienna/2025--medieval-czech) ([revision](originals/2025.json)) concerns a later witness. Neither was counted.
