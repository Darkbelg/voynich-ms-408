# Can the next opening tell us which ending belongs before it?

**Use the pairing to look up parallels. Leave the sentence open.** After fixing the scan and the adjacent signs, some openings still favour an entry. Their association with a particular ending is too weak to justify an internal stop.

## A tempting case on f113v

At [row 36](../../../../../analysis/reading-book/index.html#200/200036021/0), the boxes for ink 200036019–024 span x1167–1394 y2243–2367 with 30 px after 200036021. The same three locations’ worth of forms on each side occur at **four proposed entry breaks, zero ordinary wraps and three internal gaps**. This example was selected after scoring. [Local image](../../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271) · [Locations and alternatives](../../../../../analysis/reading-book/evidence/cupend/ends/example.tsv#L12-L20)

Compare [f107v rows 10–11](../../../../../analysis/reading-book/index.html#192/192010031/0), ink 192010029–031 at x1750–1833 y678–730 and 192011001–003 at x547–670 y720–775. This is the only proposed break there with the two edge signs. On three of the four scans showing the pair at an entry, exchanging openings among such breaks cannot change this match. The opening alone occurs at 9/67 breaks versus 2/88 wraps with those edges. With scan, edges and layout class fixed, random exchanges predict 3.50 full matches at breaks, 1.17 at wraps and 1.80 at internal gaps. An opening convention remains sufficient. [Counts](../../../../../analysis/reading-book/evidence/cupend/ends/example-summary.tsv) · [Local image](../../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) · [Image records](../../../../../index.csv)

## Which transition ends the entry?

Compare one proposed end and one wrap with the same scan, last and first locations. Rank each from frequencies learned elsewhere, counting ties as half and weighting scans equally. A length of two includes one extra location on each side.

| Split | Length | Closing alone | Opening alone | Sum | Exact pair |
|---|---:|---:|---:|---:|---:|
| Development, 150 comparisons on 37 scans | 2 | 51.1% | 59.9% | 57.6% | 55.9% |
| Reserve, 26 on 8 | 2 | 72.7% | 62.9% | 80.0% | 63.2% |
| Development | 3 | 45.5% | 49.9% | 52.8% | 54.3% |
| Reserve | 3 | 80.1% | 62.9% | 82.5% | 65.7% |

The high reserve sum comes from few scans and shared rows. The exact pair does worse than the sum on reserve. [Results](../../../../../analysis/reading-book/evidence/cupend/ends/rank.tsv) · [Matched sites](../../../../../analysis/reading-book/evidence/cupend/ends/matches-cases.tsv)

Next exchange openings between two proposed ends within the same constraints. Exclude identical halves. At length three, training frequencies favour the true assignment over the exchange **23 to 10** on development with 58 ties and **9 to 7** on reserve with 15 ties. At ordinary wraps the comparison reverses from 201 to 243 to 59 to 26. [Swap results](../../../../../analysis/reading-book/evidence/cupend/ends/swaps.tsv)

## Does the pairing recur inside lines?

Require the exact pair across proposed ends on at least two training scans at more than twice its rate at wraps. Exchange openings within scan and both edges among internal gaps of 20–150 px. The expected count sums each closing’s fraction of matching openings including its own.

| Eligible gaps | Two per side, observed / expected | Three per side, observed / expected |
|---|---:|---:|
| Development, 14,932 | 373 / 371.91 | 502 / 506.26 |
| Reserve, 2,883 | 51 / 50.58 | 38 / 34.65 |

One pattern accounts for [34 of those 38](../../../../../analysis/reading-book/evidence/cupend/ends/patterns.tsv). It already occurs across three training wraps. Only 43 of 2,883 reserve gaps can change status by exchange at length three. [Internal totals](../../../../../analysis/reading-book/evidence/cupend/ends/inside.tsv) · [Hits](../../../../../analysis/reading-book/evidence/cupend/ends/gaps-cases.tsv)

## Reproduction

From `analysis/reading-book` run `python3 -B -m evidence.cupend.ends.test`, then `python3 -B -m evidence.cupend.ends.example`. [Plan](../../../../../analysis/reading-book/evidence/cupend/ends/plan.md) · [Test](../../../../../analysis/reading-book/evidence/cupend/ends/test.py) · [Follow-up](../../../../../analysis/reading-book/evidence/cupend/ends/example.py)

Use the [reading book](../../../../../analysis/reading-book/readings.js), [earlier layout outcomes and six bands](../../../../../analysis/reading-book/evidence/model.py), excluding parts and 129–130. Reserve was used in earlier studies. Require three firm sites per side in their respective fragments. Count joined locations once, expand G13 within its site and pool variants. No visual review here. The [earlier star comparison](../../../../../analysis/reading-book/evidence/restarts/README.md) tested whole groups. The [earlier closing test](../../../../../analysis/reading-book/evidence/preclose/README.md) hid the final location. Here only fixed windows enter the scores, with no trial marks. The [prior review](../../../../../analysis/reading-book/evidence/prior.md) covers Bouchard’s related shuffles of transcribed groups.
