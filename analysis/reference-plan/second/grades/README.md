# Does one short expression mean “dry in the second degree”?

24 December 2026 · [Question H2](../../../section-questions/plants.md#what-should-the-reader-recognise-or-use) · [Plan](plan.md) · [Predictions](predictions.tsv) · [Reproduce](check.py)

**Neither of two candidates passed.** The strongest counterexample is the second candidate at [f2v, 6006004–005](../../../parallel/index.html#6/0/6006004), x2267–2417 y863–916. The book puts it after a different run and marks the intervening gap clear. This was the page on which the phrase should be absent.

## Why these four pages?

The project’s [historical extracts](../../../translation/history.tsv) record these grades in Paul Dorveaux’s 1913 edition of *Le livre des simples médecines*, Sainte-Geneviève MS 3113. They provide a reason to compare the second quality while changing the first. These are historical accounts of qualities. No French language assumption is needed.

| Proposed identification | Recorded grades | Prediction for the first three physical rows |
|---|---|---|
| f37v · [henbane, §543](../../../translation/history.tsv#L29) | Cold third, dry second | Share a complete run after different predecessors |
| f47r · [houseleek, §§1057–1058](../../../translation/history.tsv#L186) | Cold fourth, dry second | Share that second run |
| f93v · [peony, §§874–878](../../../translation/history.tsv#L258) | Hot and dry second | Same second run after a new predecessor |
| f2v · [water lily, §806](../../../translation/history.tsv#L57) | Cold and moist second | No such second run |

The [source record](../../../claim-review/sources/SOURCES-a-02.tsv#L2) gives the checksums, retrieval date and [edition](https://archive.org/download/BIUSante_pharma_032591/BIUSante_pharma_032591.pdf). The first check used the archived extracts and glosses. On 24 December I restored the [edition](../../../claim-review/sources/names-a02/BIUSante_pharma_032591.pdf) and [OCR](https://archive.org/download/BIUSante_pharma_032591/BIUSante_pharma_032591_djvu.txt) from the Internet Archive and verified both checksums. The [local OCR at §543](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L5803), [§806](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L7944), [§874](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L8522) and [§1057](../../../claim-review/sources/names-a02/BIUSante_pharma_032591_djvu.txt#L9964) confirms the four grades. It says nothing about the identity of the plants in MS 408.

The [identification review](../../../claim-review/results/working-names.md#L13) treated the large henbane drawing as plausible and the water lily as supported. It weakened [houseleek](../../../claim-review/results/working-names.md#L40) and [peony](../../../claim-review/results/working-names.md#L60). Alternatives include [lady’s mantle](../../../claim-review/register/claims.tsv#L51) and [aconite](../../../claim-review/register/claims.tsv#L64). The French henbane entry excludes the black kind for treatment. The test only borrows a generic heading, without importing P4 from its separate context. [Two Irish accounts](../../../translation/history.tsv#L187) also disagree on houseleek’s first grade. If its coldness were third rather than fourth, a different first group would no longer be predicted.

## Selection and failure

I used the [book inventory](../../../parallel/inventory.cjs) and checked it against the current positions and runs. The same row and working segment had to contain two adjacent comparable runs. Tentative or unresolved runs block pairs. I kept existing divisions including uncertain spaces, counted joined locations once, left G13 whole and pooled variants for the first comparison. [Location metadata](details.tsv) retains variants, slants, parts, aliases and coordinates. There was no fresh reading of the photographs.

There were [12 eligible adjacent pairs on f37v and 16 on f47r](availability.tsv). The [two shared candidates](selection.tsv) each had four location combinations. None had all boundaries firm on both pages. The script writes the selection before loading the two comparison scans. It checked the same rule against 14 eligible pairs on f93v and 15 on f2v.

* **Candidate 1** begins at [74002004](windows.tsv#L8) and [93001012](windows.tsv#L21). It is absent from the comparable opening runs on f93v. On f2v [6005011](windows.tsv#L85) has an unresolved predecessor and cannot count as a qualifying pair.
* **Candidate 2** begins at [74002017](windows.tsv#L11) and [93001015](windows.tsv#L22). Its three matches on f93v start segments at [168008001](windows.tsv#L57), [168011001 and 168121001](windows.tsv#L61). None has an eligible predecessor. The f2v matches [6004004](windows.tsv#L81) and [6006004](windows.tsv#L89) both have one. The gap before 6004004 is uncertain. The gap before 6006004 is clear in the book, and that example alone contradicts the prediction.

**A tempting coincidence.** The book records the two-slant G13 form of candidate 2 on [f37v](details.tsv#L43), [f47r](details.tsv#L74), [f93v](details.tsv#L221) and [f2v](details.tsv#L331). Even preserving this detail cannot distinguish the predicted dry and moist examples. All four historical descriptions contain a second degree somewhere. This sample therefore has no negative control for the degree alone. [The earlier slant study](../../../translation/slant-count/README.md#the-same-opening-with-zero-through-three) also found variation around this pattern. There is no basis here for assigning a number.

This check changes the prediction from the earlier [topic screen](../../../translation/README.md#L229) by fixing order and position. [All four panels](../../../translation/strata.tsv) had already appeared in that study. The [session audit](../../../session-audit/tests.md#L46) warns that several prior property readings failed to transfer. Keep H2 open. A different segmentation across a drawing might change the apparent predecessors. A more secure plant identification and a contrast between plants dry in different degrees would be needed to separate dryness from grade.

Reproduce from the project root with `python3 -B analysis/reference-plan/second/grades/check.py`. [Full first-three-row windows](windows.tsv) · [Shared locations](shared.tsv) · [Yale image records, dates and checksums](../../../dictionary/10-review/corpus/sources.csv). Only project records were used. The four index entries are [f37v](../../../dictionary/10-review/corpus/sources.csv#L75), [f47r](../../../dictionary/10-review/corpus/sources.csv#L94), [f93v](../../../dictionary/10-review/corpus/sources.csv#L169) and [f2v](../../../dictionary/10-review/corpus/sources.csv#L7).
