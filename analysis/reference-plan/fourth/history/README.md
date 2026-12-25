# Would two identical neighbours recover a known abbreviation?

24 December 2026 · [Earlier 125 comparisons](../../second/README.md#the-test-that-changed-my-recommendation) · [D33, D42, D55 and D65](../../../../HYPOTHESES.md#ranked-assumptions)

**A repeated formula can recover an ending even when the words beside it are abbreviated. Most instances of the same word escape that test.** These are ReF transcriptions. I have not checked the historical ink. Nothing here identifies a Voynich sign or language, establishes a phrase-length omission or changes the earlier order test.

## One formula, two names

Munich Cgm 38, Konrad von Megenberg, *Buch der Natur*, c. 1350–75, ReF F001. Compare [f105vb line 18](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2193) *ſam yſidorꝰ ſpricht* and [f107vb line 23](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2518) *ſam yſidorus ſpricht*, “as Isidore says.” Both fit a line. Another [full example](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2411) breaks before the verb. Put back the same *us* in [*ſam Auguſtínꝰ / ſpricht*](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2893) and there is [*ſam / Auguſtínus ſpricht*](../../../germanic/ref/data/ref_F001_diplomatic.txt#L2840). [XML codes and locations](examples.tsv#L2) give %9, the same editorial expansions and consistent lemmas for each name. Both names were found in one search. Neither is a held-out prediction.

Contrast Basel Cod. B VIII 27, *Naturlehre Mainau*, late fourteenth century, [f294va lines 18, 23 and 27](../../../germanic/ref/data/ref_F088_diplomatic.txt#L186). [Saturnꝰ, Saturnus, Saturnꝰ](examples.tsv#L8) name the same planet within ten lines. Neither neighbouring word repeats across the change. The short form comes first here.

In the ten handwritten witnesses' [diplomatic exports](../../../germanic/ref/README.md#reproduction), replacing only final ꝰ with literal *us*, preserving every other character and requiring two adjacent words on each occasion, gives [32 occurrence pairs](nine.tsv) from 13 short locations. Lines may wrap, blank rows break adjacency. All three double matches come from the two citations above. The export can join line fragments and removes some punctuation and tagged text. This separate, overlapping search allows accents and long s. It observes spellings without assigning all the names the same referent.

## Abbreviated neighbours and a false match

* Philadelphia LJS 463, 1443, F116. [f28r line 33](../../../germanic/ref/data/ref_F116_diplomatic.txt#L609) *Septemptˢo odˢ Nordˢs* and [f22v line 1](../../../germanic/ref/data/ref_F116_diplomatic.txt#L225) *Septemptˢo oder Nordˢs* repeat the wording for north. [Both neighbours](examples.tsv#L11) retain marks. The middle supplies *-er*.
* Schaffhausen Cod. Gen. 26, *Ulmer Wundarznei*, last quarter of the fifteenth century, F120. [f87v lines 2–3](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1151) *bulueˢ machen / Das trücknet* and [f88r lines 5–6](../../../germanic/ref/data/ref_F120_diplomatic.txt#L1172) *bulueˢ mach̄ / Das trücknet* both describe making a powder that dries. The recipes differ. The second *machen* loses *-en*. [ReF gives that expansion](matches.tsv#L33) but labels the short verb *mögen*, which fits poorly after *wilt Du*. Requiring lemma agreement or a single line would lose this example.
* [F120 f123r line 1](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2268) *es düˢ wírt* and [f139r line 13](../../../germanic/ref/data/ref_F120_diplomatic.txt#L2987) *es dünn wírt* share *dü* and both neighbours. Rewetting the cloth points to “becomes dry.” The contrast with thick blood points to “becomes thin.” The [lemma tags](matches.tsv#L29) are unreliable here too. The instructions distinguish the meanings.

## How often both neighbours match

[Cross-page totals](summary.tsv#L22) compare different page sides within each witness. Counts reuse locations. Each site counts once if any partner matches.

| Candidate pair | Both neighbours | Short sites with a match |
|---|---:|---:|
| Exact editorial expansion | 25 / 5,497 | 19 / 389 |
| Also same recorded lemma | 10 / 4,762 | 9 / 334 |
| Other spelling and different recorded lemma | 1 / 605 | 1 / 153 |
| Each trio on one physical line, exact expansion | 15 / 2,381 | 13 / 248 |
| Same line condition, also same lemma | 7 / 2,047 | 6 / 213 |
| Same line condition, other spelling and different lemma | 1 / 206 | 1 / 82 |

[All pairs](pairs.tsv) · [All double matches](matches.tsv) · [Line restriction](summary.tsv#L38). With at least four retained letters, 5/488 expansion pairs match both neighbours. Nine manuscripts contribute expansion pairs. Of 5,645 such pairs counting same-page examples too, 5,569 supply *-er*, 48 *-ur*, 22 *-en* and six *-us*. All replace exactly two letters. The counts mostly measure the *-er* convention and give no calibration for longer omissions. These are exploratory checks of editorial agreement. The alternative set includes tagging errors and differs in word frequency. Neither rate estimates the odds in MS 408. The [earlier zero](../../second/context/README.md) reused 22 split sites and concerned loss of an interior curl. It leaves occasional abbreviation open. A stronger lead would predict one fixed replacement across different openings in an independently recognisable formula. Matching neighbours alone can join unrelated readings.

Run `python3 analysis/reference-plan/fourth/history/compare.py` from the root. [Code](compare.py) takes the [ten handwritten selections](../../../germanic/ref/witnesses.tsv) directly from XML, omitting Latin and title tags and requiring three consecutive tokens each with one matching diplomatic and annotation word on the same page side. Retain at least two alphabetic characters and replace one final ˢ, ꝰ, macron or U+1DD1 by at least two letters from the ASCII field, requiring unchanged stem and exact unmarked full spelling. This deliberately loses many names above. In the summary, “rival” further restricts different-lemma comparisons to short sites with an expansion partner, “restricted” selects F116 and F120. The separate ꝰ search uses the existing exports.

Klaus-Peter Wegera, Hans-Joachim Solms, Ulrike Demske and Stefanie Dipper, ReF v1.0.2 (2021), [Zenodo](https://zenodo.org/records/5793616) ([offline record](../../../germanic/ref/originals/record.html)), [XML archive](https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz) ([offline archive](../../../germanic/ref/originals/ReF-v1.0.2.tar.gz)), [retrieval dates and SHA-256](../../../germanic/ref/sources.tsv), [CC BY-SA 4.0 for derived tables](../../../germanic/ref/LICENSE). Main examples are members `./ReF-v1.0.2/ref-mlu/F001.xml`, F116.xml and F120.xml in the same folder and `./ReF-v1.0.2/ref-rub/F088.xml`.
