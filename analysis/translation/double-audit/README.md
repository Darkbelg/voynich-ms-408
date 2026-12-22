# Does the four-group parallel single out poppy?

**I would keep the f44v and f101r parallel as a candidate for shared wording. I would leave the name and any particular formula untranslated.** Two other herbal pages reproduce the same doubled opening and the same two positions of difference. They show how readily the *pattern* could recur with different subjects. They leave the particular third group on f44v open.

This is an inventory audit. I saw the discovery, [plan](../crowns/double-plan.md), [code](../crowns/double.py) and [results](../crowns/comparison.tsv) before setting the [broader control](plan.md). I previously inspected different lines on scan 178. I made no new visual judgments here.

## The closest challenge

| Passage and ordinary photograph | Scan and ink | Original box, pixels |
|---|---|---|
| [f44v](../../../images/088_44v_1006161.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006161) | 88 · 88012005–017 | 1073 1173 1718 1272 |
| [f101r](../../../images/178_100v_and_101r_1006249.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006249) | 178 · 178017032–043 | 4681 2354 5262 2456 |
| [f17v](../../../images/034_17v_1006107.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006107) | 34 · 34013006–018 | 1018 1567 1724 1683 |
| [f47r](../../../images/093_47r_1006166.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006166) | 93 · 93007012–023 | 984 1292 1641 1384 |
| [f27r](../../../images/053_27r_1006126.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006126) | 53 · 53012003–019 | 648 2659 1544 2793 |
| [f101r](../../../images/178_100v_and_101r_1006249.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006249) | 178 · 178011004–020 | 3307 1846 3999 1971 |

The first two pairs each preserve eleven positions with G13 whole. On both, group three changes its initial and group four lacks its second mark on the right, a G3 form on the left. The first pair changes G2 to G1. The second changes G4 to G2, making a **third** copy of the preceding group on f47r. The third group has three marks there, four in the proposed poppy pair. Relaxing just that minimum from four to three gives these two pairs in [all eight readings](sensitivity.tsv). I reproduced the six comparison flags for every recorded pair in each reading. All six windows above have the same [divisions](focus.tsv) under both groupings. The book records possible spaces after the f17v and earlier f101r windows.

[H031 and H094](../drawings.tsv) have different proposed identifications, black bryony and houseleek, both moderate. They might mention the same ingredient in prose. This example weakens an inference from shared structure to the pictured subject. Its differing third-group body also limits its force against a specific reading of the f44v body.

## What the search can select

- Among [649 comparisons](repeats.tsv) with the same repeated opening, 628 compare ordinary lines. The 45 herbal–pharmaceutical comparisons involve 36 page/panel pairs and five pharmaceutical panels. f101r supplies 22 comparisons, 17 after this opening, representing 13 herbal contexts. Just four of 45 satisfy the original follower length requirements, three on f101r. Only the focal pair shares an assigned plant.
- Six of 2,193 possible [context pairs](../contexts.tsv) share an assigned plant. This uniform rate and the observed one in 45 describe different populations. Neither is the probability of a translation. The original scan-based continuation check permits starts lacking two preceding groups and draws from f100v as well as f101r. Keeping each four-group window on its own panel yields [one match in 53 × 167](layout.tsv) at the focal pair. Matching interior placement gives one in 31 × 150. Holding both follower lengths as well leaves just 2 × 7 choices, with one and six alternatives respectively. The observed pair itself supplies the only hit. These choices overlap.
- Allowing one substitution and one omission anywhere in **different** groups, or fewer edits, keeping eleven marks and two unchanged groups of at least three, gives [87 cross-scan parallels](hits.tsv) on ordinary lines. Only the focal pair survives among 5,111,730 herbal–pharmaceutical window pairs. It survives strict variants too. The disputed ending at 178017034 is G54 in the book. With G63 the double disappears. Allowing the resulting two substitutions and one omission in three separate groups, retaining ten marks and one intact group of at least three, gives [three herbal–pharmaceutical parallels](totals.tsv), including this pair.
- The [secondary search](supplement.md) allows **any two edits** within groups and keeps at least eleven marks. It finds [two of 5,235,025 herbal–pharmaceutical pairs](two-counts.tsv), both on f101r. The other, f27r against the earlier f101r row, preserves **sixteen** marks. The first group has an extra G296 on f27r, the second an extra G3 on f101r. The last two agree exactly. The proposed asarabacca on shared f27r has a counterpart on adjoining f100v, outside the f101r panel. Treating the whole scan as one subject would create another apparent plant link.

A stronger test would predict the third-group body beside a separately identified poppy in a short inscription, away from the doubled opening. Comparable recurrence after the double with unrelated ingredients would favour repeated wording. Neither outcome has been established here.

## Reproduction

Run from the repository root in order.

```sh
python3 -B analysis/translation/double-audit/audit.py
python3 -B analysis/translation/double-audit/sensitivity.py
python3 -B analysis/translation/double-audit/check.py
```

[Audit](audit.py), [sensitivity](sensitivity.py) and [verification](check.py) use the [book export](../../reading-book/readings.js) via [corpus.py](../corpus.py). See [input hashes](inputs.tsv) and [Yale sources with paths, retrieval dates and hashes](sources.tsv). All six focal windows were checked against current locations, words, key and open readings. No book changes.

The [evidence](evidence.tsv) and [additional windows](extra-evidence.tsv) are keyed by first ink. Detail preserves ink, part, box, aliases and G13 components. [Two-edit alignments](two-edits.tsv) use minimum edit distance summed within corresponding groups. Both broad searches require four consecutive groups of at least two marks on one ordinary line, no held or tentative marks, different scans and indexed boundaries. H and F denote herbal and pharmaceutical contexts. X covers remaining material. The main search pools G3 tips only. The strict check preserves all variants. Only the expanded replication splits G13. Counts are window pairs, including overlaps. The different versions reuse the same material.
