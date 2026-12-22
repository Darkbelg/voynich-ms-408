# What jumped out from the symbols

**Try masking the middle shape in the opening of 108.004** in [reader.txt](reader.txt). It reads `★✦◈·◆▲◈`. The two sides of the dot end alike, but the left neighbour of each middle shape is a strong clue to which one will appear. You can use this in a passage you haven't seen before. My second finding is that the same immediate neighbours can favour different shapes according to where the passage sits.

I read the [numbered passages and recorded my impressions](first-look.md) before counting. I explored 003–094, then wrote down forecasts before testing 095–204. I left out 205 because I'd glanced at its end. These groups may share editorial and other conventions. All evidence below is from the supplied shape labels. I haven't inspected the ink, inferred sign boundaries or recovered any meaning.

## 1. A practical guess for a masked shape

When the right neighbour is □ or ◈, try ▲ after ◆ and ✦ after ★. When the right neighbour is ▼, try ✦ after either. Here are correct guesses out of **all** recorded middles in these uninterrupted triples. Even a third shape counts against the guess. The underscore is a single known label hidden for testing.

| Neighbours | Guess | 003–094 | 095–204 |
|---|---|---:|---:|
| ◆_□ | ▲ | 260/277 | 222/278 |
| ★_□ | ✦ | 80/124 | 390/518 |
| ◆_◈ | ▲ | 203/265 | 148/228 |
| ★_◈ | ✦ | 108/143 | 388/446 |
| ◆_▼ | ✦ | 69/82 | 15/25 |
| ★_▼ | ✦ | 457/491 | 908/984 |

In the first four cases the guess gets **1,148/1,470 (78%)** in the test group. Even choosing the best answer for each right neighbour after looking at the test results gives only 874/1,470 (59%). The left neighbour carries most of the useful information. Including ▼, the rule gets 2,071/2,479, only 14 more than guessing by the left neighbour alone.

Could different documents just favour different shapes? Compare ◆ and ★ in the **same row**, restricting the middle to ▲ or ✦ for this comparison. With □ fixed on the right, the fraction of ▲ is higher after ◆ in 18 test rows, tied in 12, lower in none. With ◈ fixed it is higher in 20, tied in 12 and lower in one. See also 164.014 `★✦□ ◆▲□`. The exception to treating these as fixed combinations is particularly clear in 047.009 `★▲□·★✦□` and 180.022, which has both `★✦◈` and `★▲◈`.

**Limit and prediction.** Repeated larger forms or systematic assignments of shape labels could account for this. A dot or gap is never needed inside the test triple. Mask intact samples in another independently recorded document set. I expect at least 70% correct across the four □/◈ cases together and a higher fraction of ▲ after ◆ than after ★ for each right neighbour. Do not repair question marks on this evidence. We don't know how many shapes are missing there, and difficult cases may differ systematically.

## 2. A change inside the first indexed segment

Compare 016.001 `◇▲△◆✚` with 016.005 `◇▲■◆✚`, then 125.001 `▲△✦▼▼▷` with 125.002 and 125.004 `▲■✦▼▼▷`. The changed shape is inside a longer sequence and well away from the segment's opening symbol. I tested only documents with an indexed .001 and at least one later segment. I don't know what physical units these addresses correspond to.

Among △ and ■ with a directly adjacent known shape on both sides, the share of △ was as follows.

| Documents | .001 | Later |
|---|---:|---:|
| 003–094, 59 documents | 51/116 | 51/1,249 |
| 095–204, 70 documents | 81/232 | 396/6,745 |
| Test group, rows beginning with ■ only | 27/71 | 94/675 |

For each document I paired occurrences on .001 with later ones having both neighbours identical. In 34 test documents more such pairs went from △ to ■ than the reverse. In 13 more went from ■ to △, 12 tied and 11 had no match. Pair counts reuse observations, so the document comparison matters. In `▲_◆` specifically, even allowing **any** known middle, △ leads 20 to 9 over ■ in 30 occurrences on .001 in the test group. Later, ■ leads 356 to 153 in 645 occurrences.

There is no general licence to merge △ and ■. See the reversal in 183.001 `◇▲■●●●✚` and 183.052 `◇▲△●●●✚`. That later row itself begins with △. Among later test rows starting with △ or ■, `▲_◆` actually gives 95 △ and 99 ■, close to a tie. Other later rows give 58 △ and 257 ■. This last split was exploratory. The distribution could reflect how rows are selected, the kinds of passages that open a section, or how the shapes were made or indexed.

**Prediction.** On fresh documents with the same indexing, compare later rows only. I expect at least twice the fraction of △ in `▲_◆` on rows starting with △ or ■ as on the rest. Independently mark where a new passage begins from the layout before seeing the labels. If that distinction explains the split better than the index, try looking for matched passages across these positions while retaining the two forms separately.

## One impression that didn't hold

I would not use the immediate prior ending to fill a gap. For runs of at least three labels with different first shapes, the last two matched in 1,631/10,066 adjacent pairs (16.2%) and 1,396/8,332 pairs with one intervening run (16.8%) in test rows. That comparison leaves little of the impression from 066.025. It does not settle exact repetitions.

[Reproduce the counts](reader_analysis.py) with `python3 analysis/symbol-patterns/reader_analysis.py`. The script removes ^ only, treats either gap as interrupting a triple, skips triples containing ? and keeps indexed segments separate. Only the echo check splits rows into runs at both gap types and discards whole uncertain runs.
