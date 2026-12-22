# C and D locations

All boxes are `(x0,y0,x1,y1)` in the original Yale TIFF, from the top left, right and bottom exclusive. All crops are 1:1. Rebuild here with `python3 -B prepCD.py`. Keep this address key apart from the two sets of blinded views.

## C · [153, f84r](../../../images/153_84r_1006226.tif)

| File | Source box |
| --- | --- |
| C-context.png | (45,120,2470,1100) |
| C-picture.png | (45,120,2470,1100) |
| C-lines.png | (230,790,2350,1030) |
| C-ink.png | Individual source boxes and shuffled IDs in [C-key.csv](C-key.csv) |

C-lines includes the edges of the adjacent material where the rows overlap vertically. The two target rows start near (270,875) and (260,930). In the card sheet, card number minus one gives index i. Its top left is at (30 + 465 × (i mod 3), 20 + 265 × floor(i/3)). The corners of place 4 are masked in the sheet. All masks are specified in [prepCD.py](prepCD.py).

Number positions from left to right. The primary one-to-one trial pairs by order within the same horizontal interval, preferring the upper row. Use place numbers in the CSV, independently of shuffled card numbers.

| Original x interval | Position numbers | Approximate position x | Primary places, in order |
| --- | --- | --- | --- |
| 45–399 | 1 | 320 | 1 |
| 400–669 | 2, 3 | 480, 585 | 2, 3 |
| 670–959 | 4, 5 | 760, 870 | 5, 6 |
| 960–1249 | 6, 7 | 1050, 1150 | 7, 8 |
| 1250–1579 | 8, 9 | 1400, 1510 | 9, 10 |
| 1580–1839 | 10 | 1720 | 11 |
| 1840–2139 | 11 | 2020 | 12 |
| 2140–2469 | 12 | 2290 | 13 |

The outer pairings 1 and 12 depend on interval membership alone. Leave either unmatched under a stricter vertical alignment rule. Place 4 is outside the upper row. An alternative for positions 2 and 3 uses places 2+3 together, then 4. A second leaves 4 with neither position or considers it alongside position 4 at the next interval. For each of the four adjacent pairs of upper places (2+3, 5+6, 7+8, 9+10), also allow a single shared cluster, or exchange the assignments within the pair. Card boundaries are provisional.

## D · [142, f78v](../../../images/142_78v_1006215.tif)

| File | Source box |
| --- | --- |
| D-context.png | (940,1170,2710,2410) |
| D-picture.png | (940,1488,2710,2085) |
| D-ink.png | (1010,1350,2590,1511) with a 30 px header |

D-ink masks (1240,1488,1550,1511). D-picture masks the rest of that overlapping band. In D-ink, source x = output x + 1010 and source y = output y + 1320 below the header. The upper and lower rows start near (1040,1385) and (1040,1450). The top edge includes partial material from the preceding row.

Use approximate x anchors 1150, 1290, 1490, 1750, 1900, 2050, 2185, 2370, 2510. For a one-to-one trial take the closest independently located midpoint in the lower row within each anchor's interval, with cuts halfway between adjacent anchors. Leave empty intervals unmatched and preserve ties. The lower row ends around x 2300, before the final anchor. No unique full pairing follows from the layout. Alternatives use the upper row separately, compare left-to-right rank where counts permit, or allow both lines to continue independently of the positions.
