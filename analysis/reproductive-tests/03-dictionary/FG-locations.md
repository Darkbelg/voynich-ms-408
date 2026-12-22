# F and G locations

Use the original Yale TIFF coordinates. Boxes give `(x0,y0,x1,y1)`, measured from top left in pixels, right and bottom exclusive. The context and masked picture use the same 1:1 rectangle. Each card is also 1:1. The CSVs give all source boxes and aliases. The sheet origin of each card is `(30 + 465 × (i mod 3), 20 + 265 × floor(i/3))` where i is the card number minus one. The corner masks and picture masks are in [prepFG.py](prepFG.py). Rebuild here with `python3 -B prepFG.py`.

| Packet | Source | Context and picture box | Card addresses |
| --- | --- | --- | --- |
| F | [139, f77r](../../../images/139_77r_1006212.tif) | (150,185,2450,900) | [F-key.csv](F-key.csv) |
| G | [151, f83r](../../../images/151_83r_1006224.tif) | (60,1780,1580,2530) | [G-key.csv](G-key.csv) |

Project upward from each anchor. Choose the closest upper location intersecting that vertical. In its absence, use the nearest short location on the upper interior of the arch. The alternative uses the first upper interior location from each end, without vertical projection.

| Side | Approximate anchor | Projection with fallback | Arch only |
| --- | --- | --- | --- |
| F left | (350,370) | F4 left-above | F2 left-arch |
| F right | (2315,525) | F1 right-above | F3 right-arch |
| G left | (265,2015) | G1 left-arch | G1 left-arch |
| G right | (1255,2180) | G2 right-above | G3 right-arch |

G left has no separate upper projection within the register. G1 is shared between trials. A projection-only rule leaves that side unpaired. For G right, G2 takes the nearest projected portion of the adjacent line. A rule excluding that line gives G3 instead. Inspect the unmasked contexts to check all provisional bounds.
