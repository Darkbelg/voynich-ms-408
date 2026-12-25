# Can an overlap predict both missing ingredients?

25 December 2026 · [All 456 comparisons](cases.tsv) · [Counts](summary.tsv) · [Excluded lists](excluded.tsv) · [Reproduce the check](check.py)

**A single common answer can be wrong.** Other chapters suggest jujube after both fig then raisins and liquorice then raisins. In two consecutive preparations on [p. 68, rows 15–17 and 21–23](../../../../../../recipe-parallels/english/originals/ingredients.pdf#page=68) ([published table](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=68)), the first pair leads to fennel and the second to jujube. I checked the page against the [extracted rows](../../../../../../recipe-parallels/english/entries.tsv#L2155). The [comparison](cases.tsv#L286) lists each supporting occurrence by line number. I selected this example after inspecting the results.

## What happens to milk?

The [earlier comparison](../../continuations.tsv) included the two *De Lienteria* lists that prompted the question. **Remove that entire heading** from the evidence available for predicting the next entry. The [plantain and wormwood juices](../../../../../../recipe-parallels/english/entries.tsv#L2928) now lead only to *virge pastoris* juice. The [mint and wormwood juices](../../../../../../recipe-parallels/english/entries.tsv#L2271) lead only to egg yolk. There is no common answer. In the [two withheld lists](cases.tsv#L341), the actual answer is milk both times.

This is a failure of coverage. It does not contradict the two milk lists. It shows that the overlap depends on that chapter. The exact entry *mylke* is last in eight of its nine lists, including both examples on p. 83. See the [printed order](../../../../../../recipe-parallels/english/entries.tsv#L2467) and lines 2044, 2065, 2469, 2483, 2490, 3054, 3196, 3220 and 3357. A common closing ingredient may reflect its role or how instructions were reduced to lists. Position alone does not establish a binder.

## A check on readable lists

The [earlier audit](../../../../../../recipe-parallels/english/README.md#what-was-counted) identifies 421 printed list IDs in 3,548 records. These are editorial groups. We exclude 44 lettered subdivisions of uncertain status and both copies of each of five exactly duplicated ordered lists. This leaves 367 IDs. We retain unglossed names since only the printed order and literal equality are being tested. We use the [published normalization](../../../../../../recipe-parallels/english/originals/connelly-pmc.pdf#page=10) ([methods](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/PMC7018648.1.pdf#page=10)) and the existing extraction with whitespace normalized. No new equivalence of species, preparations, spellings or synonyms is imposed. English names above follow the [project glossary](../../../../../../recipe-parallels/english/glosses.tsv).

1. Group the lists by the text before the first underscore in the printed ID, trimming outside spaces. This gives 116 heading groups, a conservative way to keep related subdivisions together. These groups need not correspond exactly to disease names.
2. Within each heading, take two distinct lists containing consecutive triples **A B X** and **D B Y**, where A and D differ. Keep all eligible occurrences whatever X and Y turn out to be. A triple cannot cross a list boundary. The control includes any listed substances.
3. Withhold the entire heading. Collect the next entries for A B and for D B separately in the remaining headings. Both pairs must have at least one following entry. When exactly one entry is common to both sets, use it for **both** missing slots. Otherwise abstain.
4. Reveal X and Y. Record whether they actually agree and whether the proposed answer matches both.

| Main comparison | Occurrence pairs | Actual X and Y identical | Both predicted correctly |
|---|---:|---:|---:|
| All eligible | 456 | 60 | 2 |
| Both pairs have evidence elsewhere | 44 | 8 | 2 |
| Exactly one common next entry | 10 | 2 | 2 |
| Also require two or more alternatives for each pair separately | 3 | 0 | 0 |

The two successes, [*siseleos*](cases.tsv#L334) and [*sebesten*](cases.tsv#L387), each had only one possible next entry for one of the pairs before intersection. All three cases where both pairs had multiple choices involve raisins in the middle. They represent two headings. Requiring all triples to be list-final, in both the prediction and comparison material, leaves 14 cases with no coverage. [Sensitivity checks](summary.tsv) also omit *De Lienteria* completely and include all 421 IDs without exclusions.

**These counts describe feasibility.** They reuse overlapping triples and even whole lists. Withholding headings prevents using the target itself in its own forecast. It does not produce independent manuscripts, exclude all related formulas or make this a prospective experiment. The counts give no probability that milk is correct for another book. No MS 408 reading was tested. Before making a new forecast, require a reason independent of the historical overlap to think both slots have the same meaning. Evaluate equality and the identity of the missing ingredient separately, on held-out recipe families with companions known from another source. Compare against the more informative single pair and the most frequent ending in the same position. Record abstentions.

## Files

Run `python3 check.py --check` here to verify the outputs, or omit `--check` to rebuild. In [cases.tsv](cases.tsv), line numbers are one-based starting rows in [entries.tsv](../../../../../../recipe-parallels/english/entries.tsv), including the header. Each triple uses that row and the next two. Page and row are separated by a period. Printed rows exclude headers. Blank evidence means no eligible follow-up. The supplementary table is Connelly, del Genio and Harrison, Data Set S1, PMC7018648.1, [original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf) and [offline](../../../../../../recipe-parallels/english/originals/ingredients.pdf). [Source records and checksums](../../sources.tsv) include the publication and the supplement.
