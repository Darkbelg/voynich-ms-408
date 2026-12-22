# Independent check of the star positions

The top of the first mark is a poor general target for placing a star. On the four reserve scans it finds only 17 of 52 turns after short rows. The low body finds 47. This test gives no reason to move sentence boundaries or to assign a meaning to the following signs.

I calculated the positions from [edition 20](../../../../analysis/reading-book/readings.js) and only the scan, order and centre coordinates in the [star record](../../../../analysis/blocks/tests/stars.tsv). I used the [plan](../../../../analysis/reading-book/evidence/turn21/plan.md) and the existing rules for doubtful rows. I combined the boxes of all parts with one ink number, counting G13 as one physical site. Joined locations count once. This checks the calculation using the same measurements. I made no new visual readings.

## What changed when the target moved

At 15% blank, 224 of 935 eligible turns follow short rows. The table counts distinct predicted rows that coincide with those turns. No rule assigned two stars to a single row. The three previously studied scans are 183, 187 and 188. The four reserve scans are 191, 192, 199 and 200.

| Target | Previously studied / 33 | Other / 139 | Reserve / 52 | All / 224 | Extra on full rows | Missed |
|---|---:|---:|---:|---:|---:|---:|
| Low body | 18 | 98 | 47 | 163 | 101 | 61 |
| First centre | 19 | 103 | 46 | 168 | 102 | 56 |
| First top | 24 | 79 | 17 | 120 | 162 | 104 |
| Midpoint of first top and body | 24 | 106 | 38 | 168 | 106 | 56 |
| Body raised half a row | 24 | 98 | 34 | 156 | 119 | 68 |
| Previous row’s height | 22 | 78 | 20 | 120 | 159 | 104 |
| Next row’s height | 22 | 83 | 31 | 150 | 124 | 74 |
| Half the previous row’s height | 20 | 101 | 39 | 160 | 116 | 64 |
| Half the next row’s height | 24 | 105 | 48 | 177 | 89 | 47 |

The strongest control raises each body by half the next row’s height above its own body. Compared with matching the body alone, this moved 57 stars one row later. It gained 23 matches after short rows and lost nine. Eight losses landed after full rows and one on an excluded turn. The control still uses the height of the candidate initial. Between two eligible rows with ordered targets, the dividing point lies halfway between their targets. For the ordinary midpoint rule the heights entering that division come from the two rows. For the next-row control they come from the lower row and the row after it. Both rules can favour a tall lower initial. The comparison weakens the case for aiming specifically at the first top. It leaves the role of initial height open.

[Scan 187, first star](../../../../analysis/blocks/tests/stars.tsv#L61) at (365, 282) shows the risk of always taking the nearest eligible row. The lower bound on the first x is 315. [Rows 1–7 start at 287–312](../../../../analysis/reading-book/evidence/turn21/lines.tsv#L191), so all rules choose row 8, [696–737 px away](../../../../analysis/reading-book/evidence/audit21/matches.tsv#L61). Row 7 leaves only 3.35% blank. This contributes one extra to every rule at all three thresholds. The main totals include it.

## Reproduction

Run `python3 -B -m evidence.audit21.audit` from `./analysis/reading-book`. The [script](../../../../analysis/reading-book/evidence/audit21/audit.py) computes the [row predictions](../../../../analysis/reading-book/evidence/audit21/matches.tsv) and [totals at 10%, 15% and 20%](../../../../analysis/reading-book/evidence/audit21/summary.tsv) before checking the main implementation. The distance columns give absolute vertical distance in pixels and the margin is the increase for the second choice. Zero margin means a tie, resolved toward the earlier row. First rows and excluded turns have their own counts.

All 2,691 predicted row numbers, distances and margins matched the [main assignments](../../../../analysis/reading-book/evidence/turn21/stars.tsv). All 935 eligible turns and their blank fractions matched the [line register](../../../../analysis/reading-book/evidence/turn21/lines.tsv). Counts agreed in all 675 rows of the [main scores](../../../../analysis/reading-book/evidence/turn21/scores.tsv).
