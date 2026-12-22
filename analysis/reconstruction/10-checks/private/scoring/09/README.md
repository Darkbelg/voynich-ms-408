# Independent shape score · role 09 · 17 December 2026

Both predictions meet the registered descriptive rule on the principal count. **Both reverse when all eligible unclear observations count against them.** Neither direction is robust to that treatment of uncertainty. These checks use the same material and measure different features of the selected shapes. They cannot establish sign boundaries or the predictive value of a wedge over a rim alone.

|Prediction and treatment|Positive leaves|Negative|Zero|Decision|
|---|---:|---:|---:|---|
|Right rim alone over left alone, primary|9|0|5|Support|
|R, adverse|5|6|3|Contradict|
|Two uprights beyond a right rim over alternatives, primary|8|1|5|Support|
|T, adverse|5|7|2|Contradict|

[Decisions](results/decisions.csv) · [R leaf totals](results/R-leaves.csv) · [T leaf totals](results/T-leaves.csv) · [Scoring code](score.py)

## Scope and checks

I checked the provided SHA-256 of [votes.sha256](../shape/votes.sha256), `3046052784d5623403e264ce3b99f51fb5e14cd2576b3414cfb357789aa267e6`, then checked each entry of that manifest and [rims.sha256](../shape/rims.sha256) in the shape directory. [Verification log](verify.log) and [run log](score.log) record success. No scoring failure. The [six table checksums](results/inputs.sha256) use paths from 10-checks. The [earlier eligibility record](eligibility.md) documents the rule release. No other scoring output or image was consulted.

I used the [locked rule](../../../../07-combinations/predictions.md), [application notes](../scoring-notes.md), [first](../judge-first.md) and [second](../judge-second.md) instructions. The scorer was prepared before receipt of votes. A synthetic fixture exercised grouping, excluded links and decision logic. With the sealed inputs, `python3 -B score.py` from this directory writes into a new results directory and refuses to replace an existing one. The scorer checks the split hash, both scans of each group in order, sheet counts, ID sequences, coordinate containment, complete selector and judge rosters, vote codes, reasons and link targets. This checks recorded votes. It does not repeat the visual judgements or authenticate source pixels. The [scan register](../shape/scans.csv) supplies the original TIFF paths, Yale links, crops and checksums for all 28 scans.

## Entries and exclusions

The [audit](results/audit.csv) retains all 1,481 nominations, original coordinates, selector decisions and reasons, judge eligibility and both side calls, tails, landmarks, links and upright calls, including conflicts. The selector rejected 1,109. Context eligibility on the other 372 was as follows.

|Selector|Eligible|Excluded|Unclear|
|---|---:|---:|---:|
|Yes|87|144|11|
|Doubtful|18|96|16|

A resolved referral takes the context decision. For R, uncertain eligibility or either uncertain side yields unclear. T requires a clear right rim, excluding 12 of the 132 R candidates. Left uncertainty alone has no effect on T. Among the 120 T candidates the judge recorded 63 yes, 30 no and 27 unclear. Unresolved eligibility takes precedence over a definite upright call.

|Contrast|Before grouping|After grouping|
|---|---|---|
|R|70 right only, 0 left only, 15 both, 3 neither, 44 unclear|68 right only, 0 left only, 15 both, 3 neither, 45 unclear|
|T|57 successes, 23 failures, 40 unclear|56 successes, 22 failures, 41 unclear|

## Dependencies

[Directed links](results/links.csv) preserve all 41 references including excluded endpoints. Six R pairs have at least one context exclusion, including one pair with both excluded. Twenty-five T pairs each have one context exclusion. Exclusions supply no competing observations and do not enter a union. I used the judge's [rim](../shape/judge/notes.md) and [upright](../shape/judge/upright-notes.md) links separately. The second ledger covers shared rims and disputed upright contacts and omits contacts confined to a left body or approach. I grouped active endpoints transitively, kept the earliest ID and marked an entire group unclear for doubtful dependence, an unclear reading or conflicting outcomes. Broad context overlap has no effect.

Both [differences](results/differences.csv) between the ledgers on common endpoints occur on [105r locally](../../../../../../images/187_105r_1006258.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006258)). The following references are to the judge's calls in the audit, with original pixel anchors.

- [R units](results/R-units.csv) merge 25-085 (1554, 940) and 25-100 (1575, 1017). The two right-only calls have an uncertain relation. They contribute one unclear R observation. See audit lines 1147 and 1162.
- [T units](results/T-units.csv) merge 25-076 (1351, 884) and 25-088 (1281, 947). These disagree and the judge flags a possible shared contact at the descending shaft. They contribute one unclear T observation. See audit lines 1138 and 1150.

For each claim and leaf I summed positive and negative outcomes as +1 and −1, with ties and unclear cases zero, then repeated with each eligible unclear observation at −1. A strict majority among at least four nonzero leaves determines each decision separately. A zero total can include no eligible observations. The adverse count is a sensitivity check, not a finding that doubtful marks were negative. The role separation does not make these model judgements independent human readings.
