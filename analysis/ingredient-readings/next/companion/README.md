# Can two known ingredients identify a third?

25 December 2026 · [Rules fixed before scoring](protocol.md) · [Selection](selection.tsv) · [All pairs](cases.tsv) · [Counts](summary.tsv)

**Only two of 52 unique answers were right. Both were honey.** Simply guessing the most frequent ingredient in the remaining lists got both of those right and three more on the same 52 pairs. Both successes reused the same list of rue leaves and honey.

The [F019 comparison](../../../rescan/distinct/names/passages/README.md) puts a possible shared expression near F101 on f106r row 28 and F058 on f107r row 11. Even under [P7](../../../../HYPOTHESES.md#what-to-hold-fixed-when-a-test-calls-for-it) the exact substances and the role of F019 remain open. Here I granted **both exact substances and the fact of a single shared ingredient** in a readable historical table. The [earlier control](../../../rescan/distinct/retry/prior-work/plan/control/README.md) tried to recover the next entry after two consecutive materials. Here the shared item can occur anywhere in each list.

## What the two clues bought

Of the earlier 367 lists, 191 also have [complete provisional glosses](../../../recipe-parallels/english/correspondence.tsv). Among 17,903 pairs under different headings, 2,263 shared exactly one normalized ingredient. In 2,058 of these, each list had a botanical entry absent from the other with no question mark in its gloss. I used the first such entry in each list. I removed both headings in full and looked up everything listed with each clue, excluding both clues. I guessed only when the two sets had exactly one entry in common.

| Count | All pairs | First eligible pair per pair of headings |
|---|---:|---:|
| Eligible | 2,058 | 1,229 |
| Each clue has candidates elsewhere | 1,717 | 1,008 |
| Multiple common candidates | 1,637 | 962 |
| Exactly one common candidate | 52 | 29 |
| Of these, each clue alone gave several possibilities | 52 | 29 |
| Correct unique predictions | 2 | 0 |
| Correct by frequency on those same unique cases | 5 | 1 |

In the full comparison **1,000** intersections contained the answer, including **998** where alternatives remained. Another 369 pairs had no common candidate. The rule therefore abstained on 2,006 pairs. Honey was the most prevalent remaining ingredient every time, correct on 177 of all 2,058 pairs and 100 of the 1,229 first pairs. [Full breakdown](summary.tsv) includes coverage and abstentions.

## Where honey helps and where it misleads

Examples chosen after scoring. Page and row refer to [Connelly, del Genio and Harrison, Data Set S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf) ([offline](../../../recipe-parallels/english/originals/ingredients.pdf)). Rows exclude headings.

* **Right twice.** Birthwort root on [p. 9, rows 13 and 22](../../../recipe-parallels/english/originals/ingredients.pdf#page=9) and rue leaves on [p. 103, rows 21 and 25](../../../recipe-parallels/english/originals/ingredients.pdf#page=103) have [46 and eight candidates](cases.tsv#L292) elsewhere. Only *hony* occurs with both. [Ginger on p. 11, rows 23 and 27](../../../recipe-parallels/english/originals/ingredients.pdf#page=11) gives the [second success](cases.tsv#L366) against the same p. 103 list, number 367.
* **Wrong with the same clue.** For [rue leaves on p. 11, row 33 and p. 12, row 1](../../../recipe-parallels/english/entries.tsv#L363) and [fennel water on p. 113, rows 19–20](../../../recipe-parallels/english/entries.tsv#L3459), the [nine and eighteen candidates](cases.tsv#L380) again overlap only at honey. Honey really does accompany rue leaves on [p. 113, rows 25–28](../../../recipe-parallels/english/originals/ingredients.pdf#page=113) and fennel water on [p. 26, rows 21–22](../../../recipe-parallels/english/originals/ingredients.pdf#page=26). But the two withheld lists share *celidonie*, celandine.

**Consequence for S12.** I would leave F019 unnamed. A single surviving candidate can reflect what the other headings happened to preserve. A repeat with a separately identified material in a different preparation could distinguish a plant reference from ordinary recurring wording. This exercise cannot decide S12, P7 or the [L15 question about roles](../README.md). It adds no MS 408 reading.

## Scope and reproduction

One edited witness supplies all lists. Headings, ingredients and preparations recur, even in the second selection. The [audit](../../../recipe-parallels/english/README.md#what-was-counted) explains why fully glossed lists favour shorter, familiar examples. The [published methods, p. 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/PMC7018648.1.pdf#page=10) ([offline](../../../recipe-parallels/english/originals/connelly-pmc.pdf#page=10)) describe normalization. I kept the existing extraction, including its whitespace normalization, with no further merging of parts, products or spellings. See the [source ledger and checksums](../../../rescan/distinct/retry/prior-work/sources.tsv#L12) and [original extraction register](../../../recipe-parallels/english/sources.tsv). No new sources or manuscript observations entered the calculation.

Run `python3 -B analysis/ingredient-readings/next/companion/check.py --check` from the repository root. Omit `--check` to rebuild. The [script](check.py) checks the frozen protocol and input hashes. In [cases.tsv](cases.tsv) IDs follow the [audit](../../../recipe-parallels/english/audit.tsv). Line numbers refer to [entries.tsv](../../../recipe-parallels/english/entries.tsv), counting its header as line 1. Each other clue line identifies a training list by its printed ID. Page and row are separated by a period. A blank prediction means abstention.
