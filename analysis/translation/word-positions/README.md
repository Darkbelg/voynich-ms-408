# Can paragraph position recover oil or numbers?

22 December 2026 · [Start the statistical study](../../../VOYNICH-WORD-POSITIONS-GOAL.md#current-batch) · [Veneto source notes](../../../VOYNICH-VENETO-PILOT-GOAL.md#why-these-texts) · [Parallel assignments](assignments.md) · [Irish sources](sources.tsv)

**Correction, 22 December.** The original pilot dropped all 59 ounce signs and three scruple signs in its two Irish samples. It also read struck-out text as running words. The tables below reproduce the old word-position experiment. Do not use them to estimate the frequency of measures or to infer adjacency around them. See [which text to count](#which-text-to-count).

**Position alone recovered few words.** In two readable medical works it placed 6 of 294 shared English forms and 5 of 170 shared Irish forms in the top five. Among the English successes were “liver”, “the” and “from”. The first is a useful reminder that a hit may concern anatomy. The other two show how ordinary grammar can supply a good match. This pilot supplies no MS 408 translation. The larger search and all visual verification remain for later.

## What changed between the books?

For each form in *An Irish Materia Medica*, rank all eligible forms in *Rosa Anglica* by how closely they match its distribution across paragraph thirds. Smaller ranks are better. The two English translations are compared separately from the Irish editions of the same two works. Each language provides a different view of the same material.

| Exact English form | Materia Medica count | Rosa Anglica count | Rank among 554 |
|---|---:|---:|---:|
| one | 28 | 85 | 332–333 |
| two | 72 | 54 | 51 |
| three | 63 | 29 | 69 |
| four | 20 | 23 | 476–477 |
| oil | 78 | 33 | 401–407 |
| wine | 263 | 62 | 401 |
| water | 264 | 125 | 135 |

“Oil” landed in the first, middle and final thirds **18, 27, 33** times in the first translation and **15, 10, 8** in the second. The direction reverses. The exact Irish form *ola* ranks 447 of 516, with counts of 14, 20, 25 versus 13, 9, 4. We did not combine spellings or assume that each occurrence of a number is a dose. The paragraph containing the first English occurrence in each sample starts at [line 5952](../../recipe-parallels/targeted/originals/G600005.html#L5952) and [line 420](originals/T600008.html#L420).

Use the [profiles](profiles.tsv) and [all recovery ranks](recovery.tsv) as a baseline for the next session. First test whether the same neighbours, actions or substitute ingredients identify a liquid. Then force a choice among oils and other liquids. For numbers, separate lists of names, quantities and time expressions. No word in the table earns a reading from its rank alone.

## Reproduce the baseline

Run `python3 analysis/translation/word-positions/pilot.py` from the repository root. The [script](pilot.py) verifies the archived checksums, reads the body ranges below and regenerates both tables. This is exploratory work. Treat these texts as development material.

| Work and layer | Local HTML lines | Original | Paragraphs | Tokens |
|---|---|---|---:|---:|
| Ó Cuinn, Irish | [1079–2666](../../recipe-parallels/targeted/originals/G600005.html#L1079) | [CELT G600005](https://celt.ucc.ie/published/G600005.html) | 317 | 51,430 |
| Ó Cuinn, English | [5942–7400](../../recipe-parallels/targeted/originals/G600005.html#L5942) | [CELT G600005](https://celt.ucc.ie/published/G600005.html) | 291 | 57,259 |
| Rosa Anglica, Irish | [757–2667](originals/G600008.html#L757) | [CELT G600008](https://celt.ucc.ie/published/G600008.html) | 379 | 43,499 |
| Rosa Anglica, English | [113–2145](originals/T600008.html#L113) | [CELT T600008](https://celt.ucc.ie/published/T600008.html) | 384 | 43,565 |

Start Ó Cuinn at entry 2 to avoid an inserted contents list. Remove superscripts, page labels, headings, right-aligned closings, braced annotations and HTML tags. Decode entities and fold case. Count alphabetic strings, retaining internal apostrophes and treating the ampersand as its own token. Hyphens split forms. Digits drop out, so this check says nothing about Arabic numerals. Some Latin material, abbreviations and editorial expansions remain. A markup paragraph of at least ten tokens is an observation. Paragraphs can differ by editor and genre and may contain several remedies.

Represent each eligible form by the proportions of its tokens in the three equal thirds, using the midpoint of each token. Keep forms with at least ten tokens in the relevant work. Distance is half the sum of absolute differences between the three proportions. Spelling is used only to group occurrences within each book and to judge whether the retrieved form is the same across books. Report the lowest and highest rank in a tie. The success counts above use the highest numerical rank. A match can represent two senses of the same spelling. The test makes no claim of independence between related traditions.

## Other material available for the next session

The [source register](sources.tsv) includes authors, versions, dates and checksums. The additional editions were inspected for availability and structure only. Keep the language layers together when splitting by work. The original HTML pages have no embedded figures. Their shared [stylesheet](originals/celt.css) ([CELT](https://celt.ucc.ie/celt.css)) is preserved. External navigation and pop-up notes are outside the pilot and may require a connection. Local HTML line numbers refer to source text.

* *De Dosibus Medicinarum* — [Irish](originals/G600021.html#L103) · [CELT G600021](https://celt.ucc.ie/published/G600021.html) · [English](originals/T600021.html#L103) · [CELT T600021](https://celt.ucc.ie/published/T600021.html)
* *A Mediaeval Handbook of Gynaecology* — [Irish](../../recipe-parallels/targeted/originals/G600011.html#L499) · [CELT G600011](https://celt.ucc.ie/published/G600011.html) · [Latin comparison](originals/L600011.html#L92) · [CELT L600011](https://celt.ucc.ie/published/L600011.html)

## Which text to count

Use the historical wording for statistics. Prefer a transcription of one identified manuscript that records the distinctions being tested. Check the editorial policy before comparing spelling, divisions or abbreviations. Use modern translations for checking meanings after scoring. A medieval translation can tell us how a medieval reader expressed something in that language, even when the work originated in a different language.

| Historical edition | Scope of evidence |
|---|---|
| [Ó Cuinn, editorial notes lines 20–52](../../recipe-parallels/targeted/originals/G600005.html#L20) · [CELT](https://celt.ucc.ie/published/G600005.html) | The Irish compilation uses Trinity College Dublin MS 1343 as its base. Corrections and expansions are marked. Words can be moved across folio breaks. |
| [Rosa Anglica, lines 25–52](originals/G600008.html#L25) · [CELT](https://celt.ucc.ie/published/G600008.html) | The historical Irish translation is based on Royal Irish Academy MS 457. The editors changed some hyphenation and marked supplied text. Its order is evidence for Irish. |
| [De Dosibus, lines 35–56](originals/G600021.html#L35) · [CELT](https://celt.ucc.ie/published/G600021.html) | The editor combined several copies of a medieval Irish translation of a Latin work. The original Irish translation does not survive. Keep this out of single-scribe spelling and abbreviation tests. |
| [On Wounds, lines 471 and 516](../../recipe-reverse/v38/controls/general/originals/G600012.html#L516) · [CELT](https://celt.ucc.ie/document/G600012/) | Royal Irish Academy MS 23 F 19 is the main text. The edited Irish includes restored letters, apostrophes and hyphens. |
| [Handbook of Gynaecology, Latin lines 34–57](originals/L600011.html#L34) · [CELT](https://celt.ucc.ie/published/L600011.html) | The Latin wording is available. The digital editor standardised some letters and distinguished numerals from other text when normalising spellings. |

### A check on actual units

In *An Irish Materia Medica* §12, compare [Irish p. 77, source line 1163](../../recipe-parallels/targeted/originals/G600005.html#L1163) ([CELT](https://celt.ucc.ie/published/G600005.html#p77)) with [English p. 460, line 6002](../../recipe-parallels/targeted/originals/G600005.html#L6002) ([CELT](https://celt.ucc.ie/published/G600005.html#p460)). The edited Irish gives the ounce symbol before agaric. The English expresses the same quantity with an article, unit and preposition before the ingredient. The [pilot tokenizer](pilot.py#L23) removed the symbol and discarded the distinction between ordinary and struck-out text.

Run `python3 analysis/translation/word-positions/check_notation.py`. The [check](check_notation.py) compares the three encoded apothecary signs by source line and order. The Irish pilot ranges contain 16 ounce, 11 dram and 2 scruple signs in Ó Cuinn and 43, 38 and 1 respectively in *Rosa*. The old parser retained the dram signs only. Call `check(key, tokens)` with the full historical extraction before filtering. The check covers the archived editions, leaving any differences from the handwritten pages for later review.
