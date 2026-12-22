# When ■ and △ occupy the same position

**Yes, the pair recurs.** In [development.tsv](../data/development.tsv), f113r rows 4 and 16 have ◇▲■◆●★✚ and ◇▲△◆●★✚ (lines 19870 and 20001). On f105v consecutive rows 8 and 9 have ▲△◆●★✚ and ▲■◆●★✚ (17364 and 17375). Even within f113r row 8, ◇▲■◆✚ and ◇▲△◆✚ both occur (19917 and 19922). All six runs have clear gaps on both sides.

Following the [guide](../data/guide.md), I omitted runs containing ? and masked one ■ or △ at a time, keeping the complete prefix and suffix. A run with two target signs contributes two distinct positions. Of 2,347 distinct contexts, 245 admit both forms, including 90 where each recurs in at least two blocks. In 141 a pair shares both recorded gap types. Restricting to clear gaps on both sides still gives 48 paired contexts, 20 with both forms on the same scan.

## The next signs help narrow the choice

Each cell gives **■ / △** counts. X stands for one of these two forms. The second count column adds ◆ immediately after X.

| Whole run | Without ◆ | With ◆ |
|---|---:|---:|
| X●✚ | 20 / 2 | 21 / 8 |
| X●★✚ | 33 / 0 | 28 / 25 |
| ▲X●✚ | 62 / 0 | 39 / 20 |
| ▲X●★✚ | 121 / 1 | 25 / 25 |
| ◇▲X●✚ | 52 / 0 | 24 / 7 |
| ◇▲X●★✚ | 166 / 0 | 21 / 16 |

Removing the motivating last row, △ occurs **85/222 with ◆ versus 3/291 without**. With only clear gaps or segment edges the figures are 23/56 versus 1/71, with clear gaps alone 18/44 versus 0/52. Comparing within the same block and table row wherever both columns occur, the △ share is higher with ◆ in 36 comparisons, tied in 14 and lower in 2. These comparisons can share blocks.

The foldout f85v and 86r has ▲△●★✚ (run 15807401, start to clear), an exception even after dropping possible gaps. Conversely, ▲X◆●★✚ splits exactly evenly. The distribution helps predict when ■ is overwhelmingly likely. It cannot reliably choose between the two forms in the motivating pair. A recurring drawing or indexing distinction conditioned by adjacent marks could give the same result. This comparison alone establishes neither separate characters nor a reading.

## Prediction fixed before inspecting other leaves

On reserved blocks, pool the **first five rows** above, counting complete runs once, all gap types. Predict **at least 20% △ with ◆ and at most 5% △ without ◆**. Both thresholds must hold. An empty column leaves the test unresolved. Check direction separately with only start or clear before and clear or end after. The contexts and thresholds were chosen using development data.

Reproduce with `python3 analysis/sign-families/variants/variants.py` from the project root. [Code](variants.py) reads only the development table.
