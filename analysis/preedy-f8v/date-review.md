# Independent check of the f8v dates

The five workbooks credited to Christine Blackburn give at least one eligible start at **0°–40° in each of 19 selected Julian years**. The narrower claim depends on how one reads the endpoints. This checks the published numbers only. The files give no result for the intervening years and do not establish that the manuscript encodes a start date.

I read the XML directly with Python's standard library. In [1402–1405](originals/run-1402-1405.xlsx), [1416–1418](originals/run-1416-1418.xlsx), [1441–1444](originals/run-1441-1444.xlsx), [1455–1457](originals/run-1455-1457.xlsx) and [1483–1487](originals/run-1483-1487.xlsx), expanding `Window Report` B7:C through each sheet's last row inclusively gives 660, 677, 875, 412 and 703 dates respectively. All 55 lengths in D agree. E reports zero unresolved starts throughout. These 3,327 distinct dates match `Window Dates` A in order and each row agrees with the same date in `Eph`.

| Solar longitude in `Window Dates` F | Dates | Years | Missing years |
|---|---:|---:|---|
| 0° through 40° | 538 | 19 | None |
| 19° through 38° | 273 | 18 | 1416 |
| 19° up to but excluding 39° | 288 | 19 | None |
| 270° through 310° | 352 | 14 | 1456, 1457, 1484, 1486, 1487 |

In 1416, rows 89–91 jump from 11.02° on 23 March to **38.29°** on 20 April and 39.26° on 21 April. In 1444, rows 773–774 jump from **19.07°** on 31 March to 44.30° on 26 April. The shortest closed arc touching all 19 years is 19.07°–38.29°, a width of 19.22°. I worked in hundredths of a degree. For each possible lower endpoint around the circle I took the next eligible longitude in each year, wrapping at 360°, then the largest of the 19 distances. Minimizing that distance gives the shortest arc.

Of 360 whole-degree starting points, 29 pass at width 40°, from 355° through 0° to 23°. These overlapping intervals pick out the same season. At width 20° only 19° passes. No individual sign in G covers every year. Aries misses 1405, whose first spring date is 16 April at 34.10° (row 499). Taurus misses 1417, whose spring run ends at 23.50° on 5 April (row 284).

I also checked the fills in `Results` against `xl/styles.xml`. For each of 6,940 candidate dates on row *r*, I inspected the 47 named planet columns in row 8 at row *r* + the day in row 4 − 1. Absence of red (`E06666`) exactly reproduces the yellow dates and the reported starts. Of those starts, 2,336 include orange and all have grey in T (Venus). Only S, AC, AR, BJ, BX, CF, CH and CI ever show red under this test. The heading BE3 ends at day 54 and BK3 begins at 56, yet BJ4 and BJ8 include day 55, Jupiter Horizon, which can show red. The last red test is on day 77, the last named planet on day 80 and the last day label is 86. Each file supplies 86 extra dates after its final year. The fill check cannot establish which astronomical rules produced the colours.
