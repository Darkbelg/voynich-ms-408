# Do detached labels explain the apparent restarts?

**The wide-gap comparisons on ordinary rows survive the exclusions. Evidence for a distinctive ending remains weak.** Two G7 sites on reserved scans generate all five comparisons. The following context favours G7 in all five, the preceding context in three. With the preceding group held fixed, both sides favour G7 once in three pairs. No ordinary row has a qualifying wide pair on the same line. These counts give no general rule for placing an internal stop.

## Which rows changed

[Reader one](../../../../../analysis/reading-book/evidence/pivot/units1.tsv) and [reader two](../../../../../analysis/reading-book/evidence/pivot/units2.tsv) identified labels among rows indexed as straight writing. I used the supplied row lists for a numerical sensitivity check. I made no additional visual judgments. The [photograph register](../../../../../analysis/reading-book/evidence/pivot/sources.tsv) links the local files and Yale originals.

* **Detached** removes scan 139 rows 1–8, 25 and 45, scan 145 rows 1–10 and scan 158 rows 55–56. This removes four eligible transitions and seven internal sites in development, two eligible transitions and six internal sites on reserve.
* **Ambiguous** removes scan 82 row 1 and scan 136 row 36. Only scan 82 contributes eligible observations, all seven internal to row 2. They include [82002020](../../../../../analysis/reading-book/index.html#82/82002020/0), which lacked a same-scan G3 control at a wide gap. The eligible development count of ordinary wide G7 falls from five to four. The matched count stays at three. The two five-site rows 36 and 37 on scan 136 each fall short of the six required sites on the right.
* **Both** applies both exclusions. The script also reruns the original comparison. The [excluded sites by row](../../../../../analysis/reading-book/evidence/pivot/recount/excluded.tsv) can overlap when both endpoints are excluded. [Eligible counts](../../../../../analysis/reading-book/evidence/pivot/recount/eligible.tsv) count each site once.

I excluded each transition touching a listed row before fitting or scoring, including internal sites on the receiving row whose status came from that transition. I left the rows in place and never joined their neighbours. The model was refitted for each band and the reserve, using the original masking, eligibility and scoring rules. A G13 expansion counts as one tuple per physical site. This is a follow-up check prompted by the photographs. It uses the same reserve as the original test.

## What survives

These results hold under all four selections for the unpooled scores. The left side uses the five sites before the target, the right side the five after it. Both requires two strict wins in the same pair. Joint compares sums.

| Ordinary row, gap 20–150 px | G7 sites paired | Pairs | Left wins | Right wins | Both | Joint wins |
|---|---:|---:|---:|---:|---:|---:|
| Development, same scan | 3 | 10 | 3 | 6 | 3 | 5 |
| Development, same scan and preceding group | 3 | 4 | 0 | 2 | 0 | 1 |
| Reserve, same scan | 2 | 5 | 3 | 5 | 3 | 5 |
| Reserve, same scan and preceding group | 2 | 3 | 1 | 3 | 1 | 3 |

At [f66r row 16](../../../../../analysis/reading-book/index.html#119/119016033/0), both preceding-context losses persist against [row 25](../../../../../analysis/reading-book/index.html#119/119025023/0) and [row 30](../../../../../analysis/reading-book/index.html#119/119030026/0). The sole reserve win on both sides with the preceding group fixed is [f80r row 23](../../../../../analysis/reading-book/index.html#145/145013022/0) against [row 38](../../../../../analysis/reading-book/index.html#145/145028022/0).

On opening rows both sides win 4/9 development and 7/14 reserve wide pairs. Of all the wide pairs only one changes rank under any score. Pooling related groups shifts the left difference at 187025033 versus 187015014 from −0.0096 to +0.0405 after dropping detached rows. [Pair differences](../../../../../analysis/reading-book/evidence/pivot/recount/wide.tsv) subtract the G3 score from the G7 score.

## Where the exclusions matter

Among reserve transitions matched on an initial G7, the joint ranking rises from 4/6 to 4/4. The two losses both involved [f80r row 11](../../../../../analysis/reading-book/index.html#145/145001001/0) as an ordinary control after a label. Only two scans remain. Development changes from 38/62 to 37/61. For all reserve transitions matched within 100 px of the right edge and five sites of row length, the preceding context still wins 36/64, or 55.6% with scans weighted equally.

At all gap widths together the exclusions reduce reserve ordinary pairs from 1,929 to 1,597. Left wins including half ties move from 48.03% to 48.78%, right wins from 84.78% to 82.81%. In development the pair count falls from 8,389 to 8,024, with left wins moving from 54.10% to 53.02% and right wins from 72.83% to 72.06%. Reuse of the same G7 sites makes the pairs dependent. The imbalance still favours looking for recurrent openings and leaves the preceding ending uncertain.

## Reproduce

Run `python3 -B ./analysis/reading-book/evidence/pivot/recount/sensitivity.py`. The [script](../../../../../analysis/reading-book/evidence/pivot/recount/sensitivity.py) uses the [independent recount](../../../../../analysis/reading-book/evidence/pivot/recount/check.py) from the [reading book](../../../../../analysis/reading-book/readings.js), checks the original outputs, then writes [all comparisons](../../../../../analysis/reading-book/evidence/pivot/recount/sensitivity.tsv) and the supporting tables. The original [recount results](../../../../../analysis/reading-book/evidence/pivot/recount/results.txt) include the largest reversals.
