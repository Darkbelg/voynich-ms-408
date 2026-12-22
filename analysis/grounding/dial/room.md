# More writing fits between heads set farther apart

**Space predicts much of the variation in caption length.** On f71v–72r the relationship is positive in all nine closed rings. It explains 46% of the variation within rings. When a caption is withheld, adding the angular gap to the ring average cuts squared prediction error by 43%. The typical error measured by root mean square falls from 2.24 to 1.69 indexed shapes.

This changes what we can use as evidence for a reading. The long inscription beside the crowned figure is weak evidence for a title by itself. A more useful test would be to look for a particular recurring form beside comparable figures, matching gaps for room on the same ring. The writer could have adjusted the writing to the space, or planned the spacing for a particular text. We cannot tell which came first. No shape has acquired a reading.

## Check the ink

All coordinates are original pixels from upper left. The examples below were chosen after scoring. Segment numbers and shape counts come from the [visual index](../zodiac130/runs.tsv). They leave character boundaries open.

* [Gemini, upper half](room-gemini.png). On the inner ring at left, segment 132 at (4721,1209)–(4842,1399) has seven indexed shapes in 57.63°. Its clockwise neighbour 133 at (4896,1065)–(4987,1134) has four in 31.79°. Both are single runs. **The middle ring gives the clearest exception.** At upper right, 98 at (5595,909)–(5676,988) has four shapes in 25.78°. At upper left, 109 at (4540,831)–(4703,982) has eight in 26.02°. Both open with a small oval and a tall looped form. At right the next figure reaches back towards the star above the short line. There is still bare parchment to the left of the writing when viewed head up. At left the longer line reaches almost to the next figure’s elbow. Different poses could affect the usable space, but there is no clear physical reason the short line had to be so short.
* [Cancer, inner ring](room-crab.png). The crowned head at (7445,1552) precedes the widest gap on its ring, 68.53°. Segment 220 contains nine indexed shapes where the model predicts 7.52. The flanking gaps 219 and 221 are almost equal at 51.98° and 50.39°, yet contain eight and three shapes. The short line at (6850,1789)–(6930,1867) sits tightly between the curving thread from the star and the next figure’s bent arm.
* [Dark bull, outer ring](room-bull.png). The gap from (3615,2135) to (2827,2124) spans 56.10°. Two short lines, 52 and 53, total eleven shapes. The next gap ends at (2456,1642) and spans only 43.20°. Segment 54 stretches across a pale crease and contains fourteen, over four more than predicted. The extra room in the first gap is visibly unfilled to the left of the writing.

## What was measured

The [plan](room-plan.md) preceded scoring. We used the [head positions](../zodiac130/figures-b.md), [gap assignments](../zodiac130/spaces.tsv) and [panel centres](../zodiac130/places.py). The five figures above Gemini have no closed ring. Of the 85 remaining gaps, one beside the Gemini fold has no indexed writing and was left unscored. For each of the 84 others, divide the clockwise angle between consecutive heads by the average angle of its ring. Count all indexed shapes in that gap, allowing one per question mark. Subtract the ring means of both variables and correlate the differences.

| Measurement | Gaps | Correlation within rings |
|---|---:|---:|
| Relative angle and indexed count | 84 | 0.676 |
| Direct pixel distance and indexed count | 84 | 0.691 |
| Count the unrecorded gap as empty | 85 | 0.685 |
| Only runs marked secure throughout the gap | 71 | 0.638 |
| Only one secure run in the entire gap | 48 | 0.631 |
| Relative angle and physical span of writing | 84 | 0.699 |

Physical span estimates the distance between the outside limits of the writing boxes along the mean head radius, including intervening gaps and some blank corners. All measurements use the same gap assignments. Assigning runs by their centres can itself collect more runs in wider spaces. The single-run check shows this does not explain the whole association. One ring contributes only one such gap and thus no variation in this check.

In 99,999 trials, independently rotating the length sequence around each ring, including the missing position, never matched the primary correlation (one-sided Monte Carlo estimate 0.00001). This checks alignment while preserving neighbouring lengths. Omitting any one panel gives correlations from 0.649 to 0.689. Withheld predictions refit a common slope and ring averages on the remaining gaps in the same spread. A new manuscript page would be a stronger test.

[Measurements, boxes and withheld predictions](room.tsv) · [Calculation](room.py) · [Ordinary Yale colour scan](../../../images/130_71v_and_72r_1006203.tif) · [Yale 1006203](https://collections.library.yale.edu/download/tiff/1006203) · [Index row 130](../../../index.csv#L131) · [Source record and checksum](../sources.tsv)

Run `python3 room.py` here to check the source checksum and reproduce the table. Add `--crops` with Pillow installed for the three unscaled details.
