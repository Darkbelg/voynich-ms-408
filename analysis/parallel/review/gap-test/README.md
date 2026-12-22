# Can repeats help us read a gap?

[Compare the ink and signs](index.html) · [112 patterns](patterns.tsv) · [Locations on other leaves](parallels.tsv) · [Run the check](test_repeats.py)

Use the matches to choose photographs for comparison. An apparently unanimous match gave the wrong book label about once in four on a test of already classified locations. The test did not change any label, grouping or reading in the book.

## The 112 locations

Take every [first-pass case](../progress.md#single-gaps-worth-revisiting), keep its full indexed sequence and hide the open location. Look for an identical beginning and ending elsewhere. Compare two assumptions about how much fits between them. The program does not look at the proposed groups. The original selection already favours cases where the readers agree.

| Allowed length of the gap | One distinct completion | Several | No match |
| --- | ---: | ---: | ---: |
| One displayed sign | 13 | 71 | 28 |
| One through four displayed signs | 6 | 80 | 26 |

Eight of the 13 single-sign results gained competitors when longer groups were allowed. Five retained the same single answer. Only [f6v, ink 14023003](../index.html#14023003) and [f79r, ink 143026002](../index.html#143026002) had more than one example of that answer. Three of the five agree with the readers, including both of those. The sixth longer-search result, [f18v, ink 131813](../index.html#131813), only has a two-sign match. Four is a sensitivity check motivated by the widest proposal in the list. This does not test zero signs, longer gaps or a change to the ends of the run.

- On [f6v](../../index.html#14/0/14023003) the candidate lies at x687–711 y2068–2090. Compare the cup after the low pair with [f11v](../../index.html#24/0/24011003), x936–967 y2446–2477, and [scan 180](../../index.html#180/0/180025003), x5608–5628 y1030–1064. The readers were tentative. The faint upper edge leaves a slant possible.
- At [174001025](../../index.html#174/0/174001025), x1580–1718 y317–423, both readers chose G7 △. All seven single-sign matches have G3 ■. The box spans 138 pixels against 39–98 for the seven comparison boxes. Scale, orientation and box choice affect width. Check whether a second shaft reaches body height and whether a crossbar joins the two low cups. The [group definitions](../late-guide/definitions.tsv) distinguish these features. Five longer matches offer further alternatives. The photographs on the sheet show the first two single-sign matches on scans 185 and 188, with different G3 heads.

## How often does the lone answer work?

From the [original visual register](../../../dictionary/10-review/visual/symbols/words.tsv), take comparable runs without features, spans or possible gaps on either side. Require unchanged ink IDs and order, no locally replaced, tentative, set-aside or unresolved marks, and at least two displayed signs. This gives 10,327 reference runs. Repeat occurrences count separately. For every comparison exclude all folio numbers in the target photograph, including the other side and overlapping panels. The search uses the [visual book](../../index.html) groups. It pools suffix variants such as G9a and G9b, and displays G13 as arch, individually recorded slants and return. The underlying records remain intact. Runs are provisional units, and a match can be due to a common ending or the grouping rules.

Hide one ordinary indexed position at a time in the reference set. Never hide a mechanically expanded part of G13 in the control. For 44,558 tests, there were 10,130 with no match, 7,996 with one distinct answer and 26,432 with several answers. Among those with several, 1,833 tied for most frequent. The lone answer reproduced the hidden label in 6,087 of 7,996 cases (76.1%). The test measures agreement with an existing edition. Harder, unresolved ink need not reach this rate. Overlapping tests share evidence.

For comparison, use the most frequent group elsewhere at the same position in runs of the same length and the same ink-box width band (0–19 pixels, 20–39 and so on). This rule abstained 18 times among the 7,996. On the common 7,978 cases the sequence rule recovered 6,084 labels (76.3%) and the width and position rule recovered 4,788 (60.0%). Excluding target runs containing expanded G13 gives 5,741 against 4,481 out of 7,471. Neither rule sees the original strokes.

## A separate test for meaning

The [upper label](../../index.html#176/0/176001002) and [passage by the hole](../../index.html#176/0/176012025) on f99v come from [earlier work on illustration labels](../../../dictionary/09-structures/anchors/report.md). They illustrate a further question, outside the 112 gaps. The [original record](../../../dictionary/10-review/visual/readings/176.txt#L43) explicitly links the second to the first. The G3 category admits distinct heads. The two examples cannot count as independent confirmation. The red taper and the vessel compete as possible referents.

Use f99v to develop a test. Keep labels and surrounding paragraphs from other leaves separate while readers record the heads. Compare how often the full sequence finds its own panel against shuffled panels of similar text length, both pooling the head variants and separating them. Count ties and missed predictions. An [earlier test with other editions](../../../decipherment-review/local.md#L28) outside f99 identified one correct panel and seven wrong ones, with 92 abstentions. A better result might locate references. It would still leave the name and language unknown.

## Reproduction

Run `python3 test_repeats.py` from this directory. The two derived tables list counts and exact indexed locations. The comparisons use only the local book, its [ink data](../../data/), [G13 boxes](../../parts.js), [review records](../candidates.js) and the visual register. The sheet uses the existing ordinary-colour [plates](../../plates/). Every ink link opens the original position. Each TIFF link opens the relevant local Yale scan. The [source inventory](../../../../index.csv) identifies the originals. No external sources were added.
