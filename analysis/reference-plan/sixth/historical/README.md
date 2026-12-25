# When does a doubled letter change the reading?

24 December 2026 UTC · [D76, D77 and D80](../../../section-questions/pools.md#does-one-cup-shorten-two-on-f76v) · [Earlier suspension example](../../fourth/larger/README.md) · [Source and reproduction](#source-and-reproduction)

**Keep both counts available.** In one German manuscript the difference between single and double *n* changes what the reader expects next. In another manuscript single and double *m* alternate in the same phrase. Both comparisons have short and full spellings. I used the ReF diplomatic transcriptions. I have not inspected the German ink.

## Two abbreviated words with different jobs

Marquard von Lindau, *De Nabuchodonosor*, Berlin, Staatsbibliothek, mgq 193, mid-fifteenth century, ReF F067.

| Passage | Transcription | My reading |
|---|---|---|
| [f15v line 16, t5329](F067.tsv#L19) | mit allen ſinnē vnd kreftē | with all senses and powers |
| [f47r line 10, t18305](F067.tsv#L42) | mit allen ſinē kreften | with all his powers |
| [f56r line 17, t22010](F067.tsv#L53) | allen ſinē kreftē | all his powers |

The bar supplies a final *n* in each reading. In the first line I read *ſinnen* as a noun coordinated with *kreften*. In the other two, *ſinen* qualifies *kreften*. The third passage keeps even the short spelling of “powers” from the first. The verbs differ across the three sentences.

Compare the words written out. On [f4r lines 18 and 22](F067.tsv#L3) we find *zü allen ſinen frogen* (“to all his questions”) and *zü allen ſinē groſſen werken* (“for all his great works”). On [f7r lines 14–15](F067.tsv#L8) we find *ob ſinnen / vnd vernunft* (“above the senses and reason”). ReF tags all four full *ſinnen* as *sein* (“his”). That reading leaves “his” without a noun on f7r. The contexts on [f3v](F067.tsv#L2), [f10r](F067.tsv#L13) and [f24r](F067.tsv#L29) also favour faculties or senses.

Of the [53 forms](F067.tsv), I see no clear reversal between possessive and noun. The exact following word *vnd* occurs after 3/4 full and 1/3 short double-*n* forms, compared with 0/5 full and 0/41 short single-*n* forms. Including capital *Vnd* raises 1/3 to 2/3 but [the capital begins another thought](F067.tsv#L48). These are retrospective counts. *ſinnē* can also concern [hidden meanings](F067.tsv#L7). A noun need not introduce a list.

## One abbreviated word with two spellings

Klosterneuburg, Stiftsbibliothek Cod. 713, *Märterbuch*, early fifteenth century, Middle Bavarian, ReF F024. The header describes a loop-shaped *r* abbreviation represented by the editor's apostrophe, displayed as ˢ.

* [f250rb line 5](F024.tsv#L5) *vnd zergat auch nimmˢ* and [f263vb line 3](F024.tsv#L11) *da ſein frewd zergat auch nimˢ* both say something never passes away. The first concerns a kingdom, the second joy.
* [f252va line 27](F024.tsv#L6) *Johannes ſein nimmˢ ſach* and [f263va line 15](F024.tsv#L10) *Silueſtˢ ſein nimer ſach* both mean the named man saw him no more. [f253ra line 31](F024.tsv#L7) also has *nimˢ ſach*. [f144va line 5](F024.tsv#L4) gives full *nimmer*.

Both short forms occur three times. ReF supplies *nimer* and *nimmer* respectively, yet tags all six as *nehmen* (“take”). The clauses support the adverb. The precise number of letters a reader mentally supplied remains open. [One further spelling](F024.tsv#L3) has a medial bar.

## What this would let us test

For the [repeated one- and two-cup groups on f76v](../../fifth/README.md#one-change-twice-in-a-single-line), seek a separate passage where both have plausible written-out partners. Fix the partner spellings and any intervening group from that passage. Test whether **the same contrast in what follows survives the change from short to full** elsewhere. In Berlin the useful clue is the extra “and” before “powers”. In Klosterneuburg “saw” follows both spellings. A prediction working only in the short forms could reflect an ordinary grammatical distinction. Even the Berlin example supplies only one omitted letter. Neither comparison establishes a long omission, a value for G75 or a Voynich word.

## Source and reproduction

Klaus-Peter Wegera, Hans-Joachim Solms, Ulrike Demske and Stefanie Dipper, *Referenzkorpus Frühneuhochdeutsch*, v1.0.2 (2021). [Zenodo](https://zenodo.org/records/5793616) ([offline record](../../../germanic/ref/originals/record.html)) · [XML archive](https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz) ([local copy](../../../germanic/ref/originals/ReF-v1.0.2.tar.gz)) · [retrieval and SHA-256](../../../germanic/ref/sources.tsv) · [member paths and SHA-256](members.tsv) · [CC BY-SA 4.0 for derived tables](../../../germanic/ref/LICENSE). Both headers are at XML lines 4–31.

Run `python3 -B analysis/reference-plan/sixth/historical/check.py` from the project root. [Code](check.py) searches the 23 handwritten [ReF selections](../../../germanic/alps/ref/census.tsv) coded 15,1 plus F002 and F008, whose dates touch the period. Among single tokens identical in diplomatic and annotation fields, [eleven pairs](pairs.tsv) differ by one doubled internal letter before a shared final mark and both ASCII expansions occur as spellings. That screen lowercases and pools long and ordinary s. It cannot verify the expansions. I chose two examples after examining the matches. [Counts](forms.tsv) and the two concordances retain the original fields, including the first book's [line split](F067.tsv#L6) missed by the screen. Slashes mark layout line breaks. F024 covers selected passages only. This study makes no new MS 408 assignments.
