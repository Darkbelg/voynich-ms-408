# Which writing comes closest?

23 December 2026 · [Prior audit](../README.md#is-the-writing-exceptionally-predictable) · [Plan](plan.md) · [Rankings](nearest.tsv) · [All eight medical and herbal texts](period.tsv) · [Register](../../../HYPOTHESES.md#ranked-assumptions)

**There is no established closest language.** For a medieval medical comparison I would start with Konrad von Megenberg’s *Buch der Natur*. It is the nearest of a small, uneven set, and still differs on a feature that matters for reading repeated groups. For handwriting I would use Michael of Rhodes as a comparison for individual strokes. Neither comparison supplies a word.

## What changes on the same ink

The [earlier audit](../audit.json#L97) reproduced Casey Handmer’s result for an edited transcription. It checked just one measure for the visual book. I recomputed all fourteen with the [visual book](../../parallel/index.html), using the 1,447 full comparison texts from the same release. The table keeps recorded variants. Smaller distances mean greater resemblance on the selected measurements.

| 34,863 positions each | First | Second | Texts whose own nearest neighbour is closer | Konrad’s rank |
|---|---|---|---:|---:|
| Published Zandbergen–Landini processing | Bangwinji 6.569 | Bu 6.604 | 1,443 | 176 |
| First window, G13 kept whole | Bu 5.628 | Bangwinji 5.700 | 1,441 | 165 |
| Same window, G13 expanded | Bu 6.172 | Bangwinji 6.315 | 1,442 | 188 |
| Last window, G13 kept whole | Bangwinji 5.657 | Bu 5.674 | 1,441 | 155 |
| Same window, G13 expanded | Bu 6.228 | Bangwinji 6.289 | 1,443 | 180 |

The [last two comparisons](nearest.tsv#L8) change only whether a low arch, its free slants and the return count as a unit or as components. Keeping G13 whole still distinguishes slant counts. Bu came first in seven of the eight book comparisons including pooled variants. Both leading texts are modern Bible translations. There are 973 Bible texts in this pool. A common winner on overlapping samples can still be a very distant one. Neither candidate has supplied a grammatical reading.

## Historical and medical comparisons

In an additional breakdown **after** scoring, I took the nearest of the 113 texts marked historical. A Vedic Sanskrit linguistic dataset came first in all eight long book comparisons, ranking 12th–48th overall. The Middle Low German *Reynke de Vos* led in the earlier transcription and in the six shorter book blocks under both treatments. The [historical leaders](historical.tsv) differ with the sample size and content. These comparisons use each source’s recorded text representation. They cannot establish that the original scripts look alike.

In Handmer’s period selection **only eight** medical or herbal sources qualified for full comparison. Neither astrological sample qualified. This group includes two German and two Irish texts, one each in Middle Armenian, Old Anatolian Turkish, Old Swedish and Middle Welsh, and no Latin or Italian example. [Konrad in the source list](../originals/repo/reports/langbank/manifest_extra_c1400.jsonl#L74) leads these eight in all eight long book comparisons and 11 of the 12 shorter ones. His overall places of **155 to 224** in the long comparisons give the scale of that result. The sample uses the beginning of the normalised edition, distinct from the [plant chapters used in the article test](../../cicada3301-kig/README.md#would-these-readings-locate-german-noun-phrases).

For example, the [first window](features.tsv#L4) gives **348 consecutive identical pairs** among 34,862 transitions against **62** in [Konrad’s published data](../originals/repo/reports/langbank/features.jsonl#L3220). These counts use consecutive retained positions. Of the 348, [321 pairs](repeats.tsv) are directly adjacent within an original segment in the book, including 135 with a clear indexed gap. See the [earlier source record for f21v](../../cicada3301-kig/sources.tsv). At [f21v, row 4](../../cicada3301-kig/passages.md#f21v), inks 42004014–017, x1671–2032 y785–841, two similar groups recur with clear space between them. The [Yale image](https://collections.library.yale.edu/download/tiff/1006115) ([local](../../../images/042_21v_1006115.tif)) gives us a practical challenge for any reading. It should explain the repetition and predict what follows elsewhere. Repetition could arise from the way groups are divided or spelled. No particular noun or article follows from the count.

## What the handwriting comparisons found

The [earlier comparison](../../route-hands/routes/report.md#L7) singled out narrow high loops above low writing. Compare [Yale f103r](https://collections.library.yale.edu/download/tiff/1006254) ([local detail](../../route-hands/routes/derived/u-context.png), x1061–1100 around y2145) with [Michael of Rhodes 92b](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/images/092b_o.jpg) ([local detail](../../route-hands/routes/derived/m-context.png), x364–375 around y85–104). The two separate feet and right loop in MS 408 have no clear counterpart there. The [new readers](../../route-hands/routes/closest.csv) split between Michael and Riva on f103r. Both judged every overall comparison weak.

[Painter and Bowern, §§3–4](https://ceur-ws.org/Vol-3313/paper11.pdf#page=7) ([local](../../training-prior-art/voynich/originals/painter-bowern-2022.pdf#page=7)) put selected Latin-like signs nearest Beneventan minuscule by shape and Uncial overall, mainly through shared scarcity of serifs and joins. The distinctive tall forms were outside that comparison. These studies measured different properties and neither identifies the language.

## How to check

Run `python3 -B analysis/handmer/nearest/compare.py` from the repository root with Node available. [Source ledger](sources.tsv) · [Script](compare.py) · [Feature values](features.tsv). The optional `--write` replaces only derived tables. The [archived release](../originals/voynich-attempts.tar.gz) matches the [published snapshot](https://github.com/CHandmer/voynich-attempts/tree/a58357f16f42ac365651359c89eae992ffb601df). I restored all 1,722 files against the [previous ledger](../sources.tsv). The [notebook correction](https://github.com/CHandmer/voynich-attempts/blob/a58357f16f42ac365651359c89eae992ffb601df/NOTES.md#L18073-L18080) ([offline](../originals/repo/NOTES.md#L18073)) explains the length limits. I used the published features. The [release](../originals/repo/README.md#L7) omits the underlying comparison texts. I did not independently verify their tokenisation.

Use [the existing check](../book.py) of the book’s inventory, including aliases, split parts, held readings and positions outside the page. Select complete comparable runs and keep the indexed gaps. Use the book’s order for the two long windows. Each overlaps the other by 32,468 of 34,863 runs, including material outside ordinary lines. For the shorter test, take consecutive blocks of 5,000 complete runs on ordinary lines in reading order. Leave the last 3,429 aside. Unlike Handmer’s short tier, the controls here are the first 5,000 words of the **same 1,447 texts**. This changes their scales and the competitors. The aggregate order can cross excluded readings, segments or pages.

The [14 measures](../audit.py#L43) include how often a neighbouring pair also occurs in reverse relative to shuffling, the vocabulary and its frequency distribution, immediate repetition, sign predictability, lengths and how many common forms have a neighbour one edit away. I used each column’s median absolute deviation multiplied by 1.4826 to scale Euclidean distance as in [the published method](../originals/repo/scripts/langbank/rank.py#L9). I checked both the original nearest result and the earlier book predictability values before scoring. A diagnostic grammatical choice correctly predicted on fresh leaves would carry more weight for a language than any of these rankings.
