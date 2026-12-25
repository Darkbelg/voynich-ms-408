# North Germanic comparison texts

[D9](../../../HYPOTHESES.md#ranked-assumptions) concerns a language family. A feature found across medical and nonmedical books in different Germanic languages but uncommon in comparable books outside the family would warrant testing on new passages. A feature following recipes or editorial decisions across languages would favour those alternatives. These six works sample **Old Swedish and Old Danish** only. The Danish pairs each count as one work. They test sensitivity to expansion. This collection supplies no reading of MS 408.

## Sources and coverage

[Source ledger](sources.tsv) gives each archive and each selected member, URL, date, credited institution, revision and SHA-256. Dates for texts follow the Swedish file headers and Danish TEI descriptions. The [line index](locations.tsv) maps each output line to a one-based Swedish file line or Danish body paragraph, counting skipped paragraphs as well.

| Work | Period | Tokens | Scope |
|---|---|---:|---|
| [Läkebok 2](data/swe_med2_HistCorp.txt) | Late 15th c. | 8,205 | Entries 1–225, ending before the later horse text |
| [Läkebok 3](data/swe_med3_HistCorp.txt) | Early 15th c. | 22,434 | Codex Huss, including calendar, medical and plant material |
| [Sju vise mästare](data/swe_svm_HistCorp.txt) | 1440s | 11,964 | Narrative from Holm A 49 |
| [Harpestrengs skrifter](data/dan_k48_expanded.txt) | c. 1300 | 21,363 | K 48, herbal and following material including bloodletting |
| [Lægebog fra top til tå](data/dan_d600_expanded.txt) | 1450–1500 | 6,354 | Uppsala D 600, treatments arranged by body part |
| [Jyske Lov](data/dan_lov_expanded.txt) | c. 1325 | 20,930 | NKS 295 8vo, legal prose |

**Swedish.** Eva Pettersson, Uppsala University, [HistCorp III](https://zenodo.org/records/10017247), [local metadata](originals/swedish-record.json), [plain-text ZIP](https://zenodo.org/records/10017247/files/swedish-fornsvenska-txt.zip?download=1) and [local ZIP](originals/swedish-fornsvenska-txt.zip). The record lists CC BY 4.0. The headers credit Fornsvenska textbanken, Gothenburg and Lars-Olof Delsing at Lund, and state that abbreviations may have been expanded. [Handmer’s script](../../handmer/originals/repo/scripts/langbank/c1400/histcorp.py) supplied the lead and groups the medical books under Klemming. I follow the individual file headers for attribution and preserve the two books separately. They overlap that earlier comparison.

**Danish.** Det Danske Sprog- og Litteraturselskab, [pinned repository](https://github.com/dsldk/middelaldertekster/tree/73083f0341a2f38b3058ead8eda18c5e8b55e02d), [local ZIP](originals/middelaldertekster.zip). Marita Akhøj Nielsen edited the two medical texts. Jonathan Adams and Nielsen edited the law. TEI headers mark the editions copyright DSL 2015 and restricted. Preserve these notices and check rights before redistribution. The archive includes introductions under `html/` with corresponding base names, using `harpestreng.html` for K 48.

## Offline build and limits

Run `python3 analysis/germanic/north/extract.py` from the repository root. It checks all three source hashes and regenerates [works.tsv](works.tsv), the ledger, line index and text files. Original downloads are local under the repository’s ignored `originals/` directory.

- Swedish lines lose metadata, leading entry numbers, two embedded entry numbers (105 and 118) and Roman headings in book 3. The later section starts on line 886 of book 2. Internal quantities and Latin alongside Swedish remain. See book 3 lines 46–47 for a mixture of languages.
- Danish paragraphs exclude headings, contents lists, register tables and marginal notes. Apparatus entries use the editor’s `lem` alone. The table counts the expanded version. The `without_ex` version deletes nonspace content inside `ex`, occasionally losing a whole token. Compare the first line of [D 600](data/dan_d600_expanded.txt) with its [shortened counterpart](data/dan_d600_without_ex.txt). These deletions cannot recover the actual abbreviation marks.
- Source whitespace separates tokens. Page and line tags add no space. Danish line breaks sometimes fall inside a word and sometimes lack spaces between distinct words. See Jyske Lov line markers 99 and 114. Some false joins therefore remain. Danish stops, commas, colons, semicolons, slashes and paragraph signs also divide tokens. Swedish outer punctuation is trimmed. Tokens without a letter or digit are omitted. Case, combining marks, apostrophes, attached uncertainty marks and bracketed restorations remain. No Unicode or spelling normalisation is applied.
