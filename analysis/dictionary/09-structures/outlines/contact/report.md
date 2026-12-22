# When a proposed gap contains ink

[All 79 comparisons](../../index.html#entry/outlines-contact-contact/0) · [Reader decisions](decisions.csv) · [Selection rule](lock.md) · [Reader A](a.tsv) · [Reader B](b.tsv)

## Two breaks inside low links

Look across [f35r](69-2140.png), x320–1660 y2140–2610 ([local original](../../../../../images/069_35r_1006142.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006142)). Near y2381 a brown line joining the tops of two low bends crosses the edge of a green patch at [x503–516](../../index.html#entry/outlines-contact-contact/17). It does so again at [x831–841](../../index.html#entry/outlines-contact-contact/6), y2399. The original gaps cut away part of both links. Gold areas on [the map](../../index.html#map/69/G15.1) open wider selections with the original boxes and ticks marking their edges. Turn off Outline for the bare photograph. Keep both windows as alternative views. One continuous stroke is enough to reject an empty strip. Its presence does not tell us how many units to read.

At [x2280–2291 on f106v](../../index.html#entry/outlines-contact-contact/3) an oblique tail from one side reaches across the interval. At [the arc on scan 21](../../index.html#entry/outlines-contact-contact/77) the sweep is below the writing. Overhang, an adjacent line and a true link give different reasons for ink at the same x.

## The projecting arm

Inspect [the row on f105v](../../index.html#entry/outlines-contact-arm/11), x600–2190 near y1900. Read [A](arm-a.md) and [B](arm-b.md) separately, with the original TIFFs. The tall forms near x762, 846, 1078, 1236, 1397 and 2087 have a short right side that turns back and crosses the long upright. The tips of four projections stand free. At x1182 y1876 the arm reaches beyond an oval to meet a rising curve. At [x1354 y1895](../../index.html#entry/outlines-contact-arm/6) the narrow pale line leaves contact unresolved. The [pair at x1643](../../index.html#entry/outlines-contact-arm/7) has two full shafts, with similar upper loops to x2087 but no such projection. An angular drop and linked round sit to the left of both pairs.

The tip and the bar near the foot vary separately. Compare the [f105v upper passage](188-1080.png), [lower passage](188-1630.png) and [f77r](139-1160.png).

| Arm tip | Bar crossing the long shaft below | No low crossing |
|---|---|---|
| Touching | [105v x1331](../../index.html#entry/outlines-contact-arm/2) | [105v x1236](../../index.html#entry/outlines-contact-arm/0) |
| Free | [77r x890](../../index.html#entry/outlines-contact-arm/1) | [105v x1078](../../index.html#entry/outlines-contact-arm/3) |

All four combinations are visible. This does not establish statistical independence. A lower bar can also cross [two full shafts](../../index.html#entry/outlines-contact-arm/9). The most useful prediction turned out to involve the shortened shaft itself. See [the concealed comparison](../return/report.md).

## How often did the search find a real crossing?

[The path search](../cross.py) scored 11,983 eligible intervals on inspected guides in the development material. It compares grey values with a local blur, following paths across a 47-pixel strip that move up or down by at most one pixel per column. It ranks the strongest path by its weakest point. The cutoff and boundary check were chosen after seeing leading candidates and black padding. Two fresh readers received [shuffled crops](panels.py) from the originals and [one question](read.md).

| Selection | Same-row stroke | Clear break | Other crossing | Undecided |
|---|---:|---:|---:|---:|
| All scores at least 10 | 20 | 11 | 2 | 3 |
| Random lower scores apart from leads | 1 | 32 | 2 | 1 |
| First readers’ leads | 2 | 0 | 0 | 5 |

A trace from elsewhere counts against the prediction. This gives 20 of 33 versus 1 of 35 on decisions. Six high scores lay near the edges of the guide images, five clear breaks and one unresolved. Away from those edges the first result is 20 of 28. Both genuine f35r links were missed by this threshold. Four of the seven visual leads were outside its eligible set. These are selected examples and checks, with no estimate of all missed links.
