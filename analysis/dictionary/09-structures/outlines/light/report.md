# Which opening is more likely to face an angle?

[Try six examples](../../index.html#angles) · [Browse all 537 openings](../../index.html#entry/outlines-light-facing/0) · [Rule fixed before locating](lock.md) · [Scoring](scoring.md) · [Votes](decisions.csv) · [Results](performance.csv) · [Map comparison](map.csv)

**If there is one angle to place in two gaps on the same row, prefer the one after a falling loop to the one after a rising return.** The angle is a low triangular or pointed head on a long descent. Here “after” means immediately to the right in the photograph. The preference is useful only when the choice is constrained. Guessing an angle after every fall would give 161 false alarms.

## A row you can check

Open [f79v](144.png), scan 144, x879–2600 y345–726. The [full image and locator’s notes](d.md) show how the first two rows begin farther right beside the drawing. In the third physical row, follow five consecutive openings.

| Opening | Facing shapes |
|---|---|
| [1412–1444](../../index.html#light/311) | A loop falls on the left. On the right a pointed head drops and links across to a small oval before a tall pair. |
| [1620–1653](../../index.html#light/312) | Slants end in a rising curve. A high curl over a small bend, a round and a crossing come next. |
| [1796–1829](../../index.html#light/313) | A fall followed by an angle, small round and another high pair. This opening and the preceding one are both 33 px wide. |
| [2054–2079](../../index.html#light/314) | The loop falls. One right reader saw an angle, the other abstained. The diagonal from above crowds the next mark. |
| [2260–2288](../../index.html#light/315) | The loop falls again. A small round and tall strokes follow without a clear angular descent. |

The row below includes two neighbouring pairs of very similar starts. A low bar or the number of open bends between the high pair and the stack can differ. The guides in this region include two [independent openings](../../index.html#light/321) inside G5.6. Compare [the next one](../../index.html#light/322) just to its right.

## All four exceptions with a rising return

* [f15v, scan 30](30.png), x510–1920 y669–1069. Following the low slants near y854, a return faces a triangle at [x1247](../../index.html#light/3). The triangle links to a round before tall strokes. This row has no agreed falling alternative. [Layout and original](a.md).
* [f105r, scan 187](187.png), x160–2350 y772–1180. In row 7 a rising curve at [x1491](../../index.html#light/437) faces the pointed start, while a falling loop at [x542](../../index.html#light/431) faces a different descending outline. Row 8 has two similar curled tops, a short break, low turns and a rising curl just before the angle at [x909](../../index.html#light/443). On the same row the falls at [x690](../../index.html#light/441) and [x1270](../../index.html#light/445) have different continuations. [Layout and original](e.md).
* [f114v, scan 202](202.png), x380–2310 y239–623. Row 4 has an opening at [x979–1000](../../index.html#light/504) **inside** [G6.3](../../index.html#map/202/G6.3). A low arch, slant and upturn precede a descending angle linked to a round and tall pair. A further upturn leads instead to a round and another pair. A comparison requiring a map edge would lose the exception. [Layout and original](f.md).

## What the comparison can distinguish

Six locators worked directly from the TIFFs in twelve earlier development scans. See also [35v and 48r](b.md) and [76v and 78v](c.md). The first eight openings of at least 16 original pixels at low body height in physical rows 3–8 gave 537 sites. No transcription, prior box or earlier judgment was supplied. Two other readers saw only [left sides](read-left.md), two only [right sides](read-right.md), in independently shuffled orders. Each crop includes six pixels into the marked opening. The red tick gives the level to inspect. Overhangs may still enter. Neighbouring crops can include some of the same ink. Pages are known, the observations new.

* Both sides were clear and agreed at 467 sites. Seventy lacked a joint decision. Of the 467, 142 showed another left shape. The primary comparison uses the remaining **325**. An angle faced **74 of 235** falling loops and **4 of 90** rising returns. Among other resolved endings it faced 9 of 142.
* Among rows with both primary shapes, pair each fall with each rise. The 265 [comparisons](pairs.csv) include **80 wins, 4 losses and 181 ties**. With half for a tie, choosing the fall scored 170.5, reversing it 94.5, always tying 132.5, choosing the wider opening 111 and choosing the earlier opening 130.5. The 51 participating rows split 31 favourable, 1 adverse and 19 tied. The other 21 rows did not offer both sides of this comparison. With all other clear endings as alternatives, the comparison gave 174 wins, 22 losses and 419 ties.
* The readings can be paired four ways. Without requiring agreement the corresponding primary wins and losses are 95/6, 99/6, 82/4 and 86/4. [Left 1](left1.txt) · [Left 2](left2.txt) · [Right 1](right1.txt) · [Right 2](right2.txt).
* **One gap at a time**, guessing angle for fall and otherwise no angle gave only 160 of 325, against 247 always no and 78 always yes. Having two places for one known angle is a much easier question. In particular these results supply no warrant for inserting an angle in an arbitrary hole.
* Many comparisons share sites. As a follow-up, pair by closest gap width on the row, breaking ties by proximity then position and never reusing an opening. [Those 78 comparisons](nearest.csv) gave 18 wins, 2 losses and 58 ties. The two losses were on f105r. This is a robustness check on the same readings. Neither count measures independent leaves.

| Passage type | Fall then angle | Rise then angle | Paired wins / losses / ties |
|---|---:|---:|---:|
| Plants | 7/47 | 1/29 | 8 / 0 / 47 |
| Figures and vessels | 40/105 | 0/26 | 39 / 0 / 65 |
| Stars beside rows | 27/83 | 3/35 | 33 / 4 / 69 |

The plant rows offer few discriminating cases. The concentration in the figure passages matters. A recurrent shape, the space required by a descending stroke and the way a person recognizes a gap are all possible explanations. No reading direction, word division, grammatical function or name follows.

## What to change on the map

The manual opening is another inspection view. Measuring the low band alone can cut a continuous upper stroke. [The comparison](link.py) takes boxes that cover the marked y with centres within 32 px. It requires a corresponding edge within 12 px and at least five pixels of body on that side. A spanning box extends at least five pixels beyond both sides. Exposure warnings are excluded.

There are 348 openings near both edges, 121 inside one box and 67 with only one matching edge. The one [miss at x1789–1833](../../index.html#light/515) lies visibly between [S4](../../index.html#map/202/S4) and [S5](../../index.html#map/202/S5). Their edges extend 18 and 14 pixels into that measured interval. The viewer includes this manual correction separately from the geometric classification. It preserves the previous wide boxes for the high and falling strokes. A [fine link questioned by the locator](../../index.html#light/1) on f15v shows why I would not split all 121 automatically.
