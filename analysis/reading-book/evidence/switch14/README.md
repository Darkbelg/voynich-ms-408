# Which copy takes the second cup?

**Try the copy with more nearby cups on its left.** This helps rank two otherwise similar passages. It cannot supply a missing reading on its own. The choice at the beginning remains open.

On [f77r rows 43 and 44](../../../../analysis/reading-book/evidence/switch14/cases.tsv#L85-L87), ink 139045028–033 and 139046021–026 occupy the last third of their lines. They have the same three sites immediately before and the same two immediately after. The fourth site back is a cup on row 43 and a tall form on row 44. Only row 43 takes a second cup at site five. These are edition 13 assignments without a new photograph reading. [Local](../../../../images/139_77r_1006212.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006212)

Compare different rows of one scan with the rest of the form fixed. Count cups minus double loops at the second, third and fourth sites to the left of the whole span. Give the second cup to the higher count. A tie gives no answer. We chose this rule after exploring the four forms. The transfer test keeps the rule unchanged on other forms and other scans.

| Test | Correct | Wrong | Tied | Scans ahead / behind |
|---|---:|---:|---:|---:|
| Four forms | 63 | 22 | 63 | 15 / 4 |
| Same line third and both outside sites | 6 | 0 | 2 | 4 / 0 |
| Other forms on other scans | 51 | 9 | 34 | 9 / 1 |
| Other forms with both controls | 3 | 1 | 0 | 3 / 1 |

The 148 original pairs share examples on 23 scans. Half credit for ties gives 63.9%. Counting cups alone gives 71 right and 28 wrong, counting loops alone 38 and 35. Lowering the gap threshold to 15 px gives 122 right, 46 wrong and 101 ties for the difference. This reuses cases.

The transfer test compares two spans with the same preceding material inside the span and the same last three sites except the penultimate choice. The 94 pairs on 12 scans include reverse faces of leaves already used. Removing related leaves leaves 5 right, 1 wrong and 8 ties on three scans. Using positions five to seven to the left instead gives 27 right and 27 wrong across all 12 scans. Requiring all four left sites assigned and excluding either candidate three-site ending immediately before the span still gives 25 right, 4 wrong and 23 ties. Local repetition could explain this without grammar.

The rule fails on [f104v row 12](../../../../analysis/reading-book/evidence/switch14/transfer.tsv#L59) and [row 44](../../../../analysis/reading-book/evidence/switch14/transfer.tsv#L72). Ink 186012027–032 has three cups in the counting window and takes the loop. Ink 186044011–016 has one and takes the cup. Both spans occupy the middle third with matching immediate neighbours. [Local](../../../../images/186_104v_1006257.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006257)

## Beginning

On [f78v rows 10 and 14](../../../../analysis/reading-book/evidence/switch14/cases.tsv#L107-L109), four preceding sites and the next site match despite different starts. [Local](../../../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215)

Giving the ring and descending loop to the middle third wins 21 comparisons, loses one and ties 15. One scan contributes 11 wins. On [f79r rows 4 and 38](../../../../analysis/reading-book/evidence/switch14/cases.tsv#L114-L115) it loses. [Local](../../../../images/143_79r_1006216.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006216). Holding other suffixes fixed on different scans reverses the result with 12 right, 23 wrong and 21 ties. I would test the ending against visually checked unrelated passages before using it to suggest a restoration. Neither result identifies a word boundary or meaning.

## Reproduce

Run python3 -B on [predict.py](../../../../analysis/reading-book/evidence/switch14/predict.py). It reads [edition 13](../../../../analysis/reading-book/readings.js), keeps tagged assigned sites with G13 expanded inside one location, and follows the [earlier straight-line and spacing test](../../../../analysis/reading-book/evidence/hidden/sixaudit/README.md). Exclude all scans with the original doubles plus 147, 154 and 162. Exterior box gaps must be 20–150 px and interiors below 20 in one segment. Trial cuts are ignored. The family was selected in the earlier full census. No untouched sample is claimed.

[Pairs](../../../../analysis/reading-book/evidence/switch14/pairs.tsv) use 1 for correct, −1 for wrong, 0 for ties. Cut 0 denotes transfer at 20 px excluding every scan contributing a four-form pair at either threshold. Contexts run nearest first. Alternative begins with the ring or ends with the loop before the pocket. [Scores](../../../../analysis/reading-book/evidence/switch14/scores.tsv) include fitted controls. For each sign at each offset, or line third by midpoint in sites, average the alternative minus original occurrence difference over pairs within each training scan. Sum across scans excluding the test leaf, then prefer the higher score. Adjacent uses one site each side, far uses two through four, all adds both and position. Immediate neighbours alone score 54.1% for beginnings and 45.6% for endings. Unassigned and missing sites contribute zero. [Source register](../../../../analysis/dictionary/10-review/corpus/sources.csv) and case tables give provenance and original rectangles.
