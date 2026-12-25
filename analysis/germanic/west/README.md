# Historical Middle Dutch and Middle Low German controls

The [six works](works.tsv) allow comparison of herb and remedy writing with other prose and verse. For [D9](../../../HYPOTHESES.md#ranked-assumptions), a pattern shared with chronicles or dependent on an editor’s divisions would give little reason to infer Germanic vocabulary. A diagnostic inflection predicted independently in a new passage would matter. These controls supply no MS 408 reading on their own.

Run `python3 analysis/germanic/west/extract.py` from the repository root. This verifies the [archived files and SHA-256 digests](sources.tsv) and rebuilds the derived files offline with Python's standard library. The repository excludes originals from version control. The ledger contains direct retrieval URLs for restoring that directory.

## Middle Low German

The ReN-Team's [ReN 1.1 at Universität Hamburg](https://www.fdr.uni-hamburg.de/record/9195) ([metadata](originals/ren.json), [complete CorA XML archive](originals/CorAXML_1.1.zip), CC BY 4.0) gives dates and folios in each XML header. All members below start with `CorAXML_1.1/`. The extracts use the entire supplied text of each member, including embedded Latin and marginal text.

| Work and supplied extent | Member and local transcription |
| --- | --- |
| M101, *Arzneibuch aus dem Kloster Abdinghof*, Paderborn V V a 3, ff. 1r–100r, second half of the 15th century | `ReN_trans_2021-01-06/ArznB_Abdingh..xml` · [opening herbs and menstruation](abdinghof_dipl.tsv#L31) |
| M89, Dietrich Engelhus, *Chronica nova*, Wolfenbüttel Cod. 30.8 Aug. 4°, ff. 1r–35v, 1435 | `ReN_anno_2021-01-06/Engelh._Chr._1435.xml` · [opening](engelhus_dipl.tsv#L2) |
| M59, Ludolf von Sudheim, *Reisebericht*, Münster MS N.R. 1501, ff. 1v–28v, first half of the 15th century | `ReN_anno_2021-01-06/Lud._Sudh._Hs._Ms.xml` · [opening](sudheim_dipl.tsv#L2) |

[Handmer’s sampling script](../../handmer/originals/repo/scripts/langbank/extra/ren.py) points to this archive. It samples annotated texts only. The two narrative controls therefore overlap that sample. The Abdinghof book is in the transcribed subset, with unchecked editorial word divisions. Its [opening](data/west_abdinghof_editorial.txt#L8) introduces *Arthemesia* and mentions menstruation, making it a subject comparison without identifying any drawing in MS 408.

Each work has three alternative representations of the same text. Each output row corresponds to one ReN layout line. Empty rows preserve numbering.

* **expanded** uses `dipl/@utf` with transcription divisions, including split words.
* **editorial** uses `mod/@utf` with editorial divisions. A token crossing a line goes on the line where its raw transcription starts. The [first split](abdinghof_dipl.tsv#L9) becomes [one unit](data/west_abdinghof_editorial.txt#L3). Both UTF fields retain some division signs such as `=` and supply letters for abbreviations.
* **marked** keeps expanded divisions, replacing each surviving brace group in `dipl/@trans` by [one private-use code point per prefix category](markers.tsv). Compare [va{R_n}](abdinghof_dipl.tsv#L35) with [Menstru{R_m}](abdinghof_dipl.tsv#L63). Both get the same marker despite different expansions. The script checks against UTF before substitution and omits deleted material absent there. This is a sensitivity test. Prefix categories need not match distinct marks in the manuscript. Each local transcription table preserves exact XML attribute values, including material excluded from scoring.

## Middle Dutch

All three DBNL editions derive from the 1998 *Cd-rom Middelnederlands*. The first two share one manuscript. Treat that dependence separately from their different contents and editors.

| Work | DBNL edition, source description and text |
| --- | --- |
| *Herbarijs*, Brussels KBR 15624–41, ff. 91r–107r, dated 1351 by DBNL, ed. L. J. Vandewiele 1965 | [DBNL](https://www.dbnl.org/tekst/_her008lvan01_01/colofon.php) · [local description](originals/_her008lvan01_01.html) · [XML](originals/_her008lvan01_01.xml#L67). [Editorial changes](originals/_her008lvan01_01.xml#L28) include expanding abbreviations, treating the apostrophe as *-er*, converting weight signs to letters and omitting marginal words. |
| Johan Yperman, *Medicina*, same manuscript, ff. 54r–73r, ed. L. Elaut 1972 | [DBNL](https://www.dbnl.org/tekst/yper003medi02_01/colofon.php) · [local description](originals/yper003medi02_01.html) · [XML](originals/yper003medi02_01.xml#L133). The ampersand is retained as a token. |
| Jacob van Maerlant, *Der naturen bloeme*, Detmold, Lippische Landesbibliothek 70, 1280–1300, ed. M. Gysseling 1981 | [DBNL](https://www.dbnl.org/tekst/maer002dern02_01/colofon.php) · [local description](originals/maer002dern02_01.html) · [XML](originals/maer002dern02_01.xml#L455). The edition regularises verse initials, reorders misplaced lines and supplies bracketed reconstructions. |

Only body paragraphs in the prose and body verse lines in the poem enter the extracts, one per output row. Headings, tables, page labels and prefatory apparatus are excluded. Inline text is concatenated before splitting whitespace. Across both corpora the extraction keeps case, combining marks, attached punctuation and editorial notation in retained tokens. Isolated punctuation and gap-only tokens drop out. Each retained token contains a letter, number or ampersand in the expanded source. The XML preserves omitted material and the original spacing.
