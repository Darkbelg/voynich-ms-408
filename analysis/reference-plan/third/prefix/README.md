# Does an added opening pick out an ingredient caption?

24 December 2026 · [Question and alternatives](design.md) · [Current judgments L2, L9, S6 and S7](../../../../HYPOTHESES.md#ranked-assumptions)

**I would search both forms and leave G1 untranslated.** When two passages share six positions plus an initial triangle, a tempting reading is that the triangle brings a detached name into a sentence. The same change is common in other writing. It does not consistently single out caption matches.

## Test the lead against its own page

Under the [V44 comparison premise](../../../../HYPOTHESES.md#L232) the inscription at 182101001–006 names the vessel. F234 is a competing placement for that same inscription. Count the six positions only once. The [earlier study](../../../translation/grammar/README.md#what-failed-in-reserve) already found 78 bare and 45 prefixed runs, including the source among the bare ones. I reproduce those counts in [the location list](v44.tsv), first block. The disputed first ring could be a crossed loop. That change would remove the basis of the proposed transfer.

* [f102v1](../../../../images/182_102v_part_1006253.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006253)). In the [book index](v44.tsv#L97) 182010021–027 has the extra triangle after G54. The next two lines have the six positions alone at 182011012–017 and 182012031–036 even though both follow G75. All three have firm recorded edges. The exact matches do not establish that the passages refer to the same thing. They give a counterexample to **requiring** G1 for the indexed sequence to occur in prose.
* [f88v](../../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)) and [f113r](../../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)). The two target runs [162007034–040](v44.tsv#L73) and [199010007–013](v44.tsv#L117) both follow G75. On f88v the next line appears in the index to repeat the prefixed form twice around a bare form. [Reader C](../../../session-review/reader-c.md) and [reader D](../../../session-review/reader-d.md) both saw one fewer cup at 162008037–043 than the current book. Reader D also questioned the final descent at 162008007–013. I exclude both entire scans from the prose test. These are references to earlier observations. I made no new visual judgment.

## Comparable opportunities

The [101 complete captions with clear placements](../../../translation/labels/README.md#what-failed-and-what-remains) give [42 single-run captions](assignments.tsv) beginning with a ring and at least three positions, 40 distinct with variants pooled. For each distinct form that occurs bare in the target section, find other prose forms with the same length and first two positions, whose bare count there falls in the same interval (1, 2–3, 4–7, 8–15, doubling thereafter). Exclude all 40 caption types from the control set. For each body, divide occurrences with the extra triangle by occurrences with or without it. Average over control bodies within each match, then give each eligible caption type equal weight. Only other prose forms with the same two openings are compared. Controls may themselves name ingredients.

| Destination | Types observed with either opening | Types with a comparison | Mean with G1 | Mean for controls |
|---|---:|---:|---:|---:|
| Ingredient prose | 10 | 4 | 4.5% | 15.1% |
| Late starred writing | 21 | 15 | 27.3% | 24.7% |

[Counts](summary.tsv) · [Matched groups](matches.tsv) · [Run IDs](groups.tsv). V44 alone takes G1 in 10 of 23 late occurrences. The only control in the same frequency band takes it in 20 of 35. In ingredient prose V44 takes it in 10 of 18 and has no equally frequent control. The nearest evidence in favour comes from keeping recorded variants separate, when 5 ingredient caption types give 33.1% against 12.0%. The same comparison in starred writing gives 24.8% against 25.0%. Requiring firm edges with variants pooled reverses the direction in both sections compared with the table. The membership changes, so a change of direction need not mean any particular reading is mistaken. With so few independent forms I cannot establish preferential addition. Zero bare occurrences are excluded from the primary comparison since those would mechanically give 100% among observed types. Matching instead by totals including additions and dropping the frequency condition are also shown.

## The preceding ending

The [earlier restoration study](../../../reading-book/evidence/attach22/README.md) already used the left neighbour to predict an opening. [Other six-position forms](../../../translation/sorrel/README.md) already show this addition. Here I compared transfer from prose forms outside the caption set to those matching captions, after seeing the overall [ending counts](previous.tsv). Guess the triangle after G75 and its absence after any other known ending within a line. This is a retrospective check, with no untouched test set.

| Late starred matches | Correct guesses | Best constant guess |
|---|---:|---:|
| Bodies outside the caption set | 1,942/2,886 | 1,596/2,886 |
| Other caption bodies | 404/596 | 306/596 |
| V44 | 13/22 | 12/22 |

[Transfer](transfer.tsv) · [Within the same scan and body](paired_scans.tsv). In 41 of 60 eligible comparisons for other caption forms the triangle is more frequent after G75, in seven less frequent and in 12 tied. Only six distinct bodies contribute, and the pooled effect largely comes from three. V44 on [five scans](paired_scans.tsv#L49) gives one increase, one decrease and three ties. In ingredient prose the previous ending yields 8/16 for V44 against 9/16 always guessing the triangle. A local tendency can help find variant forms. A grammatical rule, conventional grouping and editorial spacing all remain possible. A claim about a specific substance would require a link to the same pictured material independent of the written resemblance.

## Reproduce

From the repository root run `python3 -B analysis/reference-plan/third/prefix/check.py`. The [script](check.py) uses the [shared book loader](../../../handmer/book.py) and [current inventory](../../../parallel/inventory.cjs). G13 stays whole with its slant count. Counts preserve joins once and omit held, tentative and other noncomparable runs. Pooling disregards assigned variants, return type and contact. The detail check retains them. The book’s single-run divisions include possible edges. Firm runs require clear edges or segment limits. The destination uses assigned physical rows in scans 183–205 and the [ingredient prose selection](../../../sign-analogues/products/evaluate.py#L21) with at least four runs in the segment. Both exclude caption runs and scans 162 and 199. The labels use the [query register](../../../translation/labels/queries.tsv) including source captions on scan 162. To recover ink, aliases and coordinates from a run ID see [current runs](../../../dictionary/10-review/visual/symbols/current/words.tsv), [locations](../../../dictionary/10-review/visual/symbols/current/locations.tsv) and the [Yale image records](../../../dictionary/10-review/corpus/sources.csv).
