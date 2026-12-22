# Has anyone tested whether the short strokes count?

22 December 2026 · [Claims N1–N5](../../../HYPOTHESES.md#ranked-assumptions) · [Archived discussion and checksums](sources.tsv) · [Who tried to start with a single reading?](people.md)

The idea has a close precedent in 2002. A much earlier discussion distinguished repeated strokes from their possible numerical use. I found no independent reading of an amount attached to the particular opening in N1. This is a review of earlier tests. It adds no new visual readings.

## What other researchers proposed and measured

* **1967.** John H. Tiltman described two kinds of ending in which a sign could repeat up to three times. He suspected the repetition mattered. In the next paragraph he reported Peter Long's Roman numeral interpretation. Tiltman found combinations that worked and many that did not. He supplied no full list of failures. His sign divisions cannot establish that these are the exact strokes counted here. [Printed p. 8, paragraphs (l) and (m)](https://www.mgh-bibliothek.de/dokumente/b/b043214.pdf#page=9) · [offline](../../decipherment-review/01-attempts/early/tiltman.pdf#page=9) · [source record](../../decipherment-review/01-attempts/sources.csv#L3)
* **6 January 2002.** Nick Pelling argued that a pharmacological text would need quantities. He suggested that three transcribed endings with zero, one and two extra repeats stood for one, two and three. He initially assigned five to a preceding sign. He corrected his arithmetic the same day. He did not assign “take” to that sign or verify four. [Proposal](https://voynich.net/Arch/2002/01/msg00018.html) · [offline lines 49–78](originals/pelling-20020106.html#L49) · [correction](https://voynich.net/Arch/2002/01/msg00019.html) · [offline lines 45–55](originals/reply-00019.html#L45)
* **7–8 January 2002.** Bruce Grant suggested checking the permitted order and repetitions of Roman numerals. Pelling considered ten for the preceding sign instead. He reported **26, 160 and 1,412** matches for three forms in a text search that included parts of words. Those counts cannot be combined with the whole groups in our visual book. This exchange shows how readily the proposed value could change while the reported frequencies stayed the same. [Grant](https://voynich.net/Arch/2002/01/msg00022.html) · [offline lines 43–55](originals/reply-00022.html#L43) · [Pelling](https://voynich.net/Arch/2002/01/msg00023.html) · [offline lines 56–65, 92–119](originals/reply-00023.html#L56)
* **5 December 2026.** Casey Handmer and contributors tested 6,596 transcribed words containing one run of a particular character. In 3,440 comparisons within lines the next length increased by one in **18.3%** of cases, against **21.3%** after shuffling within pages. This weighs against a tendency to count upwards through the text. Independent doses could come in any order. The test excluded zero-length runs and used a transcription. [Notebook](https://github.com/CHandmer/voynich-attempts/blob/a58357f16f42ac365651359c89eae992ffb601df/NOTES.md#L13286-L13312) · [offline](../../handmer/originals/repo/NOTES.md#L13286) · [source record](../../handmer/sources.tsv#L574)

## What the project actually tested

**Same opening.** On [f47r](../../../images/093_47r_1006166.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006166)), compare 93003014–018 and 93004016–020 at x1082–1426 y812–964. The [photograph and earlier readers](../reask/README.md#look-at-the-middle) support one free slant and then two. Across the four occurrences on this leaf the index gives two, one, two, two in page order. In a broader comparison of one versus two after the lobes with at least one shared neighbour, [16 of 41 pairs changed](../tally/test.tsv#L25) against 15.8 expected after shuffling. There is real variation. The test found no unusual tendency to change counts next to repeated wording.

In the [whole-G13 comparison](../slant-count/README.md#the-same-opening-with-zero-through-three) the same opening precedes [39 cases under either division](../slant-count/counts.tsv). If zero extra strokes means one and each stroke adds one, the predicted distribution is as follows.

| Free slants | Proposed value | Occurrences |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 2 | 4 |
| 2 | 3 | 31 |
| 3 | 4 | 2 |

This would make three the overwhelmingly common amount in that particular expression. These are occurrences from different places, with no independently known dose among them. One very common word ending could give the same result.

**Earlier recipe test.** The [prediction](../doses/predictions.md#L13) and [code](../doses/test.py#L138) counted the right bowl as one and added the free slants in each eligible G13. The code used its expanded parts to calculate one value per whole group. It allowed any preceding sign. The comparison required a particular historical recipe to be present in roughly the predicted order.

| Page | Order sought | Outcome |
|---|---|---|
| [f3r](../../../images/007_3r_1006080.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006080) | 3 then 4 | [No 4](../doses/counts.tsv#L29) |
| [f22r](../../../images/043_22r_1006116.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006116) | 3 then 4 | [One in each direction](../doses/counts.tsv#L258) |
| [f25v](../../../images/050_25v_1006123.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006123) | 3, 3 then 4 | [No 4](../doses/counts.tsv#L302) |

The apparent four on f22r is [43011021 at x1265–1372 y1668–1710](../doses/events.tsv#L202). The [saved analysis](../doses/positions.tsv#L760) and [current inventory](../../dictionary/10-review/visual/symbols/current/locations.tsv#L12737) put G3 immediately before it, where the proposed expression needs the lobes of G64. [43011019 remains open](../../dictionary/10-review/visual/symbols/current/held.tsv#L497). This candidate supplies no example of that narrower expression meaning four. The [photograph records](../venus/photos.tsv) and [f47r record](../slant-count/photos.tsv) give source details.

## What if they wrote the words out?

The two conventions can coexist. Monica Green's edition of the *Trotula* gives the weight of **one** denarius or **two** denarii with the first amount written as a word and the second as a Roman numeral. Elsewhere both numbers are words in a choice of one or two eggs. This comparison concerns the edited text. It cannot determine the practice of the MS 408 writer. [Paragraph 10](https://ndl.ethernet.edu.et/server/api/core/bitstreams/b73a9967-44d7-4f68-9290-173bd2c90cd4/content#page=93) · [offline p. 74](../../figures/fertility/comparison/originals/green.pdf#page=93) · [paragraph 285](https://ndl.ethernet.edu.et/server/api/core/bitstreams/b73a9967-44d7-4f68-9290-173bd2c90cd4/content#page=199) · [offline p. 180](../../figures/fertility/comparison/originals/green.pdf#page=199) · [source record](../../reproductive-tests/05-recipes/sources.csv#L377)

* The [project search for two different expressions](../doses/README.md#L21) allowed unrelated spellings for three and twice two. The selected pair also worked on 18 other plant scans. The expected reversal of plant parts failed to carry over. Even a match could have represented the fevers rather than the quantities.
* Handmer's two attempts to identify whole number words by their neighbours picked up conjunctions and prepositions in readable recipes. Neither method qualified for a Voynich test. [Notebook](https://github.com/CHandmer/voynich-attempts/blob/a58357f16f42ac365651359c89eae992ffb601df/NOTES.md#L13141-L13157) · [offline](../../handmer/originals/repo/NOTES.md#L13141)
* Bouchard's study 142 looked for eight mentions of a fixed unit with three amounts distributed five, two and one times in any order. No strict match appeared in 261 starred entries in either transcription. This is a narrow negative result for that particular recipe pattern. [Report](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-poudres-et-mesures/RAPPORT.md#L1-L30) · [offline](../../bouchard-overlap/originals/research/2026-12-15-poudres-et-mesures/RAPPORT.md#L1) · [source record](../../bouchard-overlap/sources.csv#L7746)

**What would settle it?** Find quantities fixed independently of the writing, such as a labelled series with a known unit and an unambiguous link to what is being counted. Use two values to fix the counting rule and predict a third on another leaf. Repeatedly getting the same ending for different known amounts with that unit would favour a word ending. Independent spellings that track those amounts across different units would favour number words. A correct number would still leave the action “take” to be demonstrated separately.
