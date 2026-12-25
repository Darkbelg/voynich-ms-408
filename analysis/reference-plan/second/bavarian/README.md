# Does one recorded bar stand for two abbreviations?

24 December 2026 · [Question D55](../../../../HYPOTHESES.md#ranked-assumptions) · [Early plant comparison](../../review/README.md) · [XML archive](https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz) · [Offline archive](../../../germanic/ref/originals/ReF-v1.0.2.tar.gz)

**The most promising parallel in this search fails an important check.** Two Erfurt passages concern the announcement of a new council on a Sunday. Their spellings differ by exactly the space and first bar. But the editor records **two black strokes** above the apparently single-mark spelling. The German evidence leaves us without a secure example of one bar doing both jobs.

## The Erfurt example

The manuscript *Regimentsordnung und Zuchtbriefe Erfurt*, Jena Ms. Sag. q. 2, is early sixteenth century, later than the period proposed for MS 408. In ReF v1.0.2, member `./ReF-v1.0.2/ref-mlu/F252.xml`, the header specifies page numbering.

* [Page 131, lines 16–17](contexts.tsv#L33), layout row 2055, [tokens 14867–14868](F252-t14867.txt), XML lines 184906–184919. The transcription has *uff den Sontag ephiē dm̄* before the announcement of the new council.
* [Page 134, lines 11–12](contexts.tsv#L39), layout row 2137, [token 15512 and comment](F252-t15512.txt), XML lines 192799–192805. The transcription has *uff den Sontag nach ephiedm̄* in another passage about publicly announcing the new council. This time *nach* (“after”) precedes the expression.

Two later instructions support a shared reference to Epiphany, while leaving the abbreviation unresolved. In the same XML, p. 135 lines 2–4 (t15660–15675) describes the Sunday after the Twelfth. Page 138 lines 6–10 (t16363–16400) says that when Three Kings’ Day falls on a Sunday, the council should be announced on that very day. See the [original transcription extracts](calendar.tsv), separately from the normalized text. The automatic fields *ephien dem* and *ephiedem* lack lemmas and parts of speech. I would leave the exact expansion open. The [editor’s note at line 192805](F252-t15512.txt#L7) reads **“ephiedm\-: rot unterstrichen, zwei schwarze Striche üdZ”** (“underlined in red, two black strokes above the line”). Counting one encoded macron would conceal the extra stroke. The note alone does not establish whether both strokes abbreviate anything. I have not examined the original leaf.

## A clear false match and a spelling variation

**Munich Cgm 38, Middle Bavarian, c. 1350–75.** Konrad von Megenberg’s *Buch der Natur*, `./ReF-v1.0.2/ref-mlu/F001.xml`. In [f109ra, line 3](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2698), t13008–13009, *vn̄ dē* expands to [*vnd den*](../../../germanic/ref/data/ref_F001_marked.txt#L2698), “and the,” between the body and tail. Remove the first bar and space and [f103rb, line 30](../../../germanic/ref/data/ref_F001_diplomatic.txt#L1805), t8956, has exactly *vndē*. The [expanded reading](../../../germanic/ref/data/ref_F001_marked.txt#L1805) is *vnden*, “below,” about the position of a dolphin’s mouth. The [editorial lemmas](readings.tsv#L2) distinguish conjunction and article from adverb. The same geometry can join unrelated words in an index search.

**Munich Clm 14908, North Bavarian, 1455–61.** In [F007 f80v, lines 16, 18 and 20](../../../germanic/ref/data/ref_F007_diplomatic.txt#L707), a wine problem repeats *wen mā*, *wen̄ man* and *wen̄ mā*. The [edited version](../../../germanic/ref/data/ref_F007_marked.txt#L707) gives *wen man* each time. The space persists. The editor adds no letter to *wen̄*. This illustrates variation and cannot demonstrate joint scope.

## Counts and caveats

The primary search uses the exact UTF values of adjacent diplomatic XML elements on the same layout line, within each CorA witness. The first token needs two code points before its final U+0304. The second needs three including its final U+0304. Delete the first terminal macron and the division only. Require that the complete result also be a single diplomatic element anywhere in the same witness. This retains case, punctuation, unusual spellings and any interior marks. It does not imply a common hand. The labels “macron” and “bar” describe transcription codes.

| Raw XML sample | Witnesses | Eligible pair occurrences | Different pairs counted within each witness | Matched pair types within witness | Matched site combinations |
|---|---:|---:|---:|---:|---:|
| Original project selection | 12 | 721 | 612 | 1 | 1 |
| Additional regional selections | 31 | 1,851 | 1,654 | 0 | 0 |
| Rest of ReF | 147 | 6,087 | 5,136 | 6 | 21 |
| Total | 190 | 8,659 | 7,402 | 7 | 22 |
| Manuscripts only, included above | 97 | 6,104 | 5,183 | 4 | 4 |
| Printed texts only, included above | 93 | 2,555 | 2,219 | 3 | 18 |

[Counts by witness](raw.tsv) · [All comparisons](raw_matches.tsv) · [Editorial readings](readings.tsv) · [Contexts](contexts.tsv) · [Metadata and archive paths](../../../germanic/alps/ref/census.tsv). The 22 site combinations reuse the same material. A chain of three eligible tokens contributes two pairs, with 1,074 shared middle positions. Only four manuscript witnesses yield matches. Besides F001 and F252, F094 has the joined lemma *unten* and F155 uses a piece of *ver endē*, edited as one verb. The printed matches in F081, F163 and F164 account for 2, 7 and 9 combinations respectively. One F163 token is just part of *dē ſeluē*. The automatic F081 lemma for *vndē* conflicts with a possible locative reading in the [foot passage](contexts.tsv#L27). Editorial divisions and expansions require checking.

[Earlier derived texts](../../../germanic/ref/README.md#reproduction) produced [754 plus 2,047 eligible pairs](selected.tsv) in those first 43 witnesses. They omit selected material, remove certain punctuation and rejoin fragments across lines. [Only F001](selected_matches.tsv) matched there too. These overlapping versions supply one body of evidence. A genuine historical example would require the same reading in context and independent confirmation of how many marks apply to each part. German spellings cannot establish the language or an expansion in MS 408.

## Offline verification

Run `python3 -B analysis/reference-plan/second/bavarian/check.py` and `python3 -B analysis/reference-plan/second/bavarian/excerpt.py` from the repository root. [Counts](check.py) · [Exact XML extracts](excerpt.py). Source is K.-P. Wegera, H.-J. Solms, U. Demske and S. Dipper, *Referenzkorpus Frühneuhochdeutsch (1350–1650)*, v1.0.2 (2021), [original](https://zenodo.org/records/5793616) · [offline record](../../../germanic/ref/originals/record.html) · [retrieval dates and SHA-256](../../../germanic/ref/sources.tsv) · [licence for derivatives](../../../germanic/ref/LICENSE). No fresh manuscript readings or outside downloads.
