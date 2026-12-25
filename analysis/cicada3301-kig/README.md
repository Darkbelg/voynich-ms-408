# Does the Voynich manuscript say *dem, den, der, die*?

23 December 2026 · [X thread](https://x.com/cicada3301_kig/status/2135696074019054065) · [Local copy and translations](thread.md) · [Photographs](passages.md) · [Independent readings](readers.md) · [Plan](plan.md) · [Claim register](../../HYPOTHESES.md#ranked-assumptions)

**I would keep the observation about the opening strokes and leave the German translations out of the dictionary.** I could reproduce the striking frequencies in the thread. When I held the four proposed readings fixed, the groups occurred together much more freely than their proposed equivalents in medieval German plant prose. The preceding stroke helps predict the shorter form. No passage acquires a reliable translation.

The [linked post](originals/fx.json) announces a possible lead. The author later [describes getting stuck](https://x.com/cicada3301_kig/status/2135718948037595404) ([local](originals/2135718948037595404.json)), [considers Swiss German](https://x.com/cicada3301_kig/status/2135720931154911694) ([local](originals/2135720931154911694.json)) and [questions whether Muse conveys the nuances](https://x.com/cicada3301_kig/status/2135733520500957564) ([local](originals/2135733520500957564.json)). I take this as a record of exploration. The 12:12 proposals come from a screenshot, and the author continues to question them. The 13:01 report of Gemini changing its mind adds no separate test.

## Can the counts be recovered?

Yes. The [12:12 card](https://x.com/cicada3301_kig/status/2135710213332410484) ([image](originals/2135710213332410484-1.jpg)) and the [later pair of images](thread.md#1255-utc) give an unusually good check. One treatment of [Zandbergen and Landini 3b](https://www.voynich.nu/data/ZL3b-n.txt) ([original file](../milezxbt/originals/data/ZL3b-n.txt)) reproduces **all 15 counts and the later 62**. The simpler counts I tried first, including [Takahashi 2a](https://www.voynich.nu/data/IT2a-n.txt) ([original file](../milezxbt/originals/data/IT2a-n.txt)), did not. The [edition table](editions.tsv) preserves the source keys and alternatives for audit.

| Proposed reading at one stage | Matched count | Currier A | Currier B | Other or unclassified |
|---|---:|---:|---:|---:|
| *dem* | 797 | 456 | 304 | 37 |
| *den* | 191 | 79 | 109 | 3 |
| *der* | 300 | 86 | 181 | 33 |
| *die* | 231 | 96 | 100 | 35 |
| *em* | 495 | 80 | 370 | 45 |
| Original *das* | 15 | 12 | 2 | 1 |

I reconstructed the procedure **after** seeing the numbers. Split at periods and uncertain commas. Remove editorial comments and brace delimiters, take the first alternative, preserve apostrophes and doubtful letters, and keep drawing interruptions inside a position using a nonletter marker. This gives 38,262 positions. Dropping the interruption markers entirely also fits the 16 counts. Splitting there instead raises 797 to 848. Compare [f38v.3 in the edition](../milezxbt/originals/data/ZL3b-n.txt#L1623) with [the stem in the photograph](passages.md#f38v). One can reconstruct a likely source without knowing the actual code. The frequencies do not tell us how a medieval reader pronounced anything.

The two later pooled totals of 931 and 618 and the split of 1 versus 490 also agree. With 37,189 positions composed wholly of lower-case letters, three reported percentages round as shown. For the two single-letter claims at the last retained position of each locus I get 20/62 and 46/307. The latter is 15% rounded, against 16% shown. I cannot reproduce the [later 579](originals/2135733520500957564-2.jpg) for the earlier 495 by the same rule. [Percentage calculations](percentages.tsv).

## Would these readings locate German noun phrases?

If they did, prepositions could help locate repeated nouns and case endings. For [D6](../../HYPOTHESES.md#ranked-assumptions) I took the most concrete proposal on the first table literally. These are my correspondences to the book’s inventory. They are hypotheses for this test alone.

| Proposed word | What to look for |
|---|---|
| *dem* | Stacked lobes G64, then G13 with a low arch, two additional slants and a return |
| *den* | Same, with one additional slant |
| *der* | G64 followed by the low arch G57 and high hook G63 |
| *die* | G64 and a descending pocket G75 |

I used the [visual book](../parallel/index.html) through its [current inventory](../dictionary/10-review/visual/symbols/current/locations.tsv) and [corpus reader](../translation/corpus.py). The sample includes all ordinary lines, with the early plant sequence f1v–57r analysed separately. Count joined locations once. Keep G13 whole with its slant count, pool tip variants, and require complete non-tentative matches. Unresolved runs occupy their positions and prevent matches across them. Run both the index and the reading book’s trial divisions. The editorial spellings selected the question. The book and the [ordinary photographs](passages.md) supply separate checks on the proposed shapes. These are different views of the same manuscript.

**What regularly comes before *dem*?** I took the five most frequent preceding words in odd chapters and counted their successes in even chapters, then reversed the test. I used odd and even leaves for MS 408. Only an immediately available, resolved neighbour in the same row counted. In the German text the choices included *in, an, von* and *mit* both times. The numbers below combine both directions. [Choices and individual results](neighbours.tsv).

| Source | Most frequent predecessor | Five predecessors | Five followers |
|---|---:|---:|---:|
| Medieval German plant chapters | 60/177 | **107/177 (60.5%)** | 68/193 |
| MS 408 plant pages, index | 26/362 | **56/362 (15.5%)** | 43/316 |
| Same pages, trial divisions | 26/352 | **50/352 (14.2%)** | 39/307 |

**How often do two proposed articles touch?** For comparison I used all 89 plant chapters in Konrad von Megenberg’s [*Buch der Natur*, book V](https://www.tha.de/~harsch/germanica/Chronologie/14Jh/KonradMegenberg/kon_0000.html) ([local index](../decipherment-review/04-historical/biling/original/germanica/Chronologie/14Jh/KonradMegenberg/kon_0000.html)), composed around 1348–50, in Pfeiffer’s 1861 edition. I counted all four exact spellings in every grammatical role. I excluded headings, lowercased alphabetic runs, kept accented letters distinct and allowed contact across punctuation. To approximate lines I divided each chapter into successive ten-word blocks, retaining the final remainder. With k candidates among n positions in a row, random order gives k(k−1)/n neighbouring pairs on average. Summing that value controls for the local abundance of the proposed words. It gives a reference point, not a significance test.

| Material | Positions | Adjacent pairs | Expected in random order |
|---|---:|---:|---:|
| Konrad V, ten-word blocks | 13,478 | 11 | 84.42 |
| Konrad V, whole chapters | 13,478 | 12 | 110.08 |
| Early plants, index | 9,881 | 48 | 51.99 |
| Early plants, trial | 9,653 | 42 | 48.21 |
| All ordinary lines, index | 34,874 | 79 | 91.41 |
| All ordinary lines, trial | 34,491 | 70 | 83.67 |
| Reconstructed edition, all loci | 38,262 | 57 | 72.09 |

Splitting the index at drawing interruptions leaves 44 against 47.83 on the plant pages. The comparison still differs sharply from Konrad. See [counts](contacts.tsv), [individual pairings](pair_matrix.tsv) and [locations](sequences.tsv).

At [f5v row 3](passages.md#f5v) and [f21v row 4](passages.md#f21v) two complete copies survive both divisions. The fixed reading requires *dem dem* twice here alone. I found 18 such pairs across indexed lines and none in Konrad. At [f81v](passages.md#f81v) and [f84v](passages.md#f84v) the same sequence would give *den die dem* twice, with less certain divisions. At [f89r2](passages.md#f89r2) the [independent readers](readers.md) leave a possible third copy open. Do not count it as three established words.

**The best objection** is visible in the very first [wormwood chapter](https://www.tha.de/~harsch/germanica/Chronologie/14Jh/KonradMegenberg/kon_5001.html) ([local, line 64](../decipherment-review/04-historical/biling/original/germanica/Chronologie/14Jh/KonradMegenberg/kon_5001.html#L64)). In *dem, der die sprâch verlorn hât*, “for the person who has lost the power of speech”, the first two are pronouns and only the third is an article. Trutmann §57 f14r even has *den, den du wilt* in [Leidig, p. 330](https://opus.bibliothek.uni-wuerzburg.de/files/1310/LeidigFrauenheilkunde.pdf#page=331) ([local PDF](../recipe-parallels/german/originals/LeidigFrauenheilkunde.pdf#page=331)). See also the [earlier study of doubles](../translation/double-history/README.md#L19). A triple alone proves little. The problem is the repeated weak avoidance and the lack of stable preceding words. One edited German herbal cannot represent all Germanic dialects or medieval spelling practices. Abbreviations, homographs, other grammatical roles and different word boundaries could change both comparisons.

## What predicts the short version?

For [D7 and D8](../../HYPOTHESES.md#ranked-assumptions), remove the stacked lobes and compare the remaining groups. Among early plants classified by the edition, the shorter version is more common on B pages for all three pairs. The short share rises from 31/399 to 43/105 for the proposed *dem/em*, from 3/80 to 6/14 for *den/en*, and from 16/76 to 52/89 for *der/er*. [Both sets of divisions](variants.tsv). A and B label page classes. The counts give neither a chronological change nor a direction of sound loss. The two versions of the first pair do share 35 following forms that occur at least twice with each across the book. None is independently identified as a governed noun. [Neighbour overlap](overlap.tsv).

The strongest clue to the two-slant choice is often immediately **before** it. Consider only occurrences of either length with a readable previous run in the same original segment. Predict the short version after a high hook G63 and the long one otherwise. The last column gives the number right by always choosing the commoner version in that section.

| Section | Short after hook | Short after other endings | Rule correct | Constant choice correct |
|---|---:|---:|---:|---:|
| A plants | 19/70 | 10/259 | 268/329 | 300/329 |
| B plants | 36/40 | 3/42 | 75/82 | 43/82 |
| Pools, scans 135–154 | 19/21 | 14/69 | 74/90 | 57/90 |
| Late stars, scans 183–205 | **100/101** | **57/129** | 172/230 | 157/230 |

Compare [f103v row 10](passages.md#f103v) with [f105v row 31](passages.md#f105v), the sole indexed exception after a hook in the starred sample. The lobes are visible in the exception. Restricting that section to gaps marked clear gives 36/37 versus 20/45. Trial divisions give 102/103 versus 56/127. All 49 indexed line starters there have the lobes. The rule improves on the constant choice on 13 starred scans, ties on two and does worse on eight. On A plants it loses overall. [All outcomes](hook.tsv) · [clear gaps](clear.tsv) · [locations](choices.tsv) · [other preceding endings](preceding.tsv) · [other pairs allowing segment crossings](conditional.tsv).

This is exploratory. The [prior edition analysis](../aiin/compare.py) had already found [related preceding endings](../aiin/context_counts.csv#L24). I saw pooled results before separating sections. [Pelling](https://ciphermysteries.com/2022/01/08/trying-to-ask-good-questions-about-currier-a-and-currier-b) ([local](originals/pelling.html#L171)) already discussed f21v and f103v. [Zandbergen](https://www.voynich.nu/extra/rz_lang.html) ([local](originals/rz_lang.html#L331)) describes how isolated endings help distinguish page classes. [Bouchard’s study 123](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-place-de-daiin/RAPPORT.md#L19-L39) ([local](../bouchard-overlap/originals/research/2026-12-15-place-de-daiin/RAPPORT.md#L19)) tested reinsertion into selected lines in two editions, excluding multiple instances and many edge cases. Shape and position alone competed well with models using the neighbouring words. None of these tests identifies a German dative.

## What can we read next?

I would use the hook to decide where to inspect a faint opening first. I would keep both versions distinct. A spacing habit, attachment to a previous group, and grammatical contraction could all produce this association. A useful next test would fix an independently recognisable preposition and a recurring noun, then predict the choice on an unseen passage **with the preceding ending held constant**. Correct case changes across several different nouns would make the German proposal much stronger.

[D9 and D10](../../HYPOTHESES.md#ranked-assumptions) remain separate. The [crossbowman and battlements](../provenance/README.md#L24) can travel across language boundaries. The [last exchange](thread.md#1426-utc) does not isolate a missing vowel in a prefix. It supplies no evidence for the earlier D3 claim about stems. The length distinction in N1 still leaves readings as endings or quantities open. No word, number or language can be added to the dictionary from this investigation.

## Reproduction

Run `python3 -B analysis/cicada3301-kig/check.py` from the repository root. It checks the [source ledger](sources.tsv) and recalculates the tables against the current local book. The optional `--write` replaces the derived tables. [Code](check.py) · [timing of the choices](plan.md) · [capture limits](thread.md#scope-of-the-capture). The original files and photographic details are local research assets. The repository’s text-only checkout omits them.
