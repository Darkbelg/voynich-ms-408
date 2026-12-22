# Independent vote scoring · role 10 · 17 December 2026

The [vote manifest](../shape/votes.sha256) matched SHA-256 `3046052784d5623403e264ce3b99f51fb5e14cd2576b3414cfb357789aa267e6`. The top-level and [rim](../shape/rims.sha256) entries and both scorer manifests passed. The [run log](released-run.txt) records the first execution of [version 2](independent_score_v2.py) in released mode. The [reference log](released-references.txt) records the additional nested text-file hashes and judge address check. No errors or warnings occurred. Neither images nor another scorer were inspected during this stage.

The [nomination register](../shape/nominations.csv) maps IDs to original Yale coordinates. The [scan register](../shape/scans.csv) pairs source URLs with local files, crop limits and checksums. The [independent check](shape-method.md) covered the two indexed faces of each of 14 groups. Only nominations from the fixed strip between y = 100 and 1100, inset 200 pixels horizontally and subject to the 60-pixel detector margin, were tested. Unnominated ink, rejected candidates and omitted areas do not establish absence. This verifies the arithmetic and record linkage. It cannot certify the visual calls or blinding.

The [selector ledger](../shape/selector/calls.csv) contains {'N': 1109, 'U': 130, 'Y': 242} by call. The [first judge ledger](../shape/judge/rims.tsv) contains {'N': 240, 'Y': 105, 'U': 27} by eligibility. The [second ledger](../shape/judge/uprights.tsv) contains 120 calls restricted to non-excluded cases with a clear right rim. All addresses match the original positions.

The [full result](independent-score.json) preserves links and groups, with R in left–right order and T coded Y/N/U. See [link treatment](shape-v2.md). Each contrast shares source ink with the other, so results remain separate. The adverse calculation assigns −1 to every unclear eligible observation.

## R

131 scored unions. 12 directed links involving excluded endpoints retained outside the comparison graph.

|Leaf|Counts|Primary|Adverse|
|---|---|---:|---:|
|G007|{}|0|0|
|G021|{'YY': 2, 'NY': 5, 'U': 2}|5|3|
|G033|{'U': 2}|0|-2|
|G059|{'U': 2, 'NY': 1}|1|-1|
|G069|{'U': 1}|0|-1|
|G079|{'U': 2}|0|-2|
|G087|{'YY': 1, 'NY': 1, 'U': 1}|1|0|
|G109|{'NY': 1, 'U': 3}|1|-2|
|G111|{}|0|0|
|G139|{'NY': 21, 'U': 7, 'YY': 4, 'NN': 1}|21|14|
|G147|{'NY': 6, 'U': 4}|6|2|
|G173|{'NY': 1, 'U': 2}|1|-1|
|G187|{'NY': 12, 'U': 8, 'NN': 1, 'YY': 6}|12|4|
|G189|{'NY': 20, 'U': 11, 'YY': 2, 'NN': 1}|20|9|

Primary gave 9 positive, 0 negative and 5 zero leaves. Decision **supports**.

Adverse gave 5 positive, 6 negative and 3 zero leaves. Decision **contradicts**.

Reversal flagged as fragile.

## T

119 scored unions. 25 directed links involving excluded endpoints retained outside the comparison graph.

|Leaf|Counts|Primary|Adverse|
|---|---|---:|---:|
|G007|{}|0|0|
|G021|{'Y': 6, 'N': 1, 'U': 1}|5|4|
|G033|{'N': 1}|-1|-1|
|G059|{'U': 1, 'Y': 2}|2|1|
|G069|{'U': 1}|0|-1|
|G079|{'U': 2}|0|-2|
|G087|{'Y': 2, 'U': 1}|2|1|
|G109|{'Y': 1, 'U': 2}|1|-1|
|G111|{}|0|0|
|G139|{'Y': 13, 'N': 7, 'U': 12}|6|-6|
|G147|{'Y': 5, 'U': 3, 'N': 1}|4|1|
|G173|{'U': 3}|0|-3|
|G187|{'N': 7, 'Y': 13, 'U': 5}|6|1|
|G189|{'Y': 14, 'U': 10, 'N': 5}|9|-1|

Primary gave 8 positive, 1 negative and 5 zero leaves. Decision **supports**.

Adverse gave 5 positive, 7 negative and 2 zero leaves. Decision **contradicts**.

Reversal flagged as fragile.
