# Which signs resemble MS 408, and why is the other writing denser?

[Open the illustrated comparison](index.html) · [Test design](plan.md) · [Crop coordinates](excerpts.tsv) · [Yale photographs and Saxl catalogue](sources.tsv) · 23 December 2026

**The closest combination I found is in a Vienna calendar. The most intriguing single comparison for the tall pair is on a Prague zodiac wheel.** Ordinary cursive gives a good parallel for a descending abbreviation and a useful rival for the tall pair. No specimen in this search supplies a whole script or a reliable word. The unusually open writing survives matching the samples by the size of their small forms.

## What makes the writing look dense?

![MS 408 and the Prague letter at the same approximate scale of small forms](details/spacing-panel.png)

The five rows on [f37v](../../images/074_37v_1006147.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006147)) spread over about 1.7 times as much height relative to the small forms as five in the [1437 letter issued at Prague](https://www.digitale-sammlungen.de/de/view/bsb00009144?page=317) ([facsimile](imperial/originals/bsb00009144_00317.jpg)). Tails in the letter reach into the writing below. On f37v one particularly long descent above the second repeated slant group does the same. Most of the surrounding low curves are well apart. A monochrome reproduction can exaggerate darkness.

![MS 408 and a contemporary recipe at closer line spacing](details/second-panel.png)

**Line spacing explains only part of it.** Compare [f103r](../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254)) with [Buchau f72r](medical/originals/ljs463-view147.jpg) ([Penn LJS 463, p. 147](https://ia601800.us.archive.org/22/items/ljs463/ljs463.pdf#page=147)). The small bodies of the recipe hand run into one another in close succession. In MS 408 there is more horizontal room, including around low open curves. Both panels already exclude the pictures and margins. Neither the plants nor the different page sizes can account for that contrast.

| Five rows per window | Distance between rows in small body heights | Width in broad gaps | Dark area |
|---|---:|---:|---:|
| [MS 408 f37v](details/space0.png) | 3.92 | 17% | 13% |
| [MS 408 f103r](details/space1.png) | 3.36 | 23% | 16% |
| [Prague 1437](details/space2.png), German letter | 2.33 | 1% | 28% |
| [Graz 1441](details/space3.png), Latin letter | 2.98 | 2% | 22% |
| [Buchau 1443](details/space4.png), recipes | 3.22 | 7% | 19% |
| [Mk 102 of 1419](details/space5.png), Latin cursive and glosses | 2.12 | 12% | 26% |

I picked continuous strips around the comparisons, five rows and 24 estimated short body heights wide. One body means a low loop or short letter excluding tall stems and descending tails. I estimated the body heights by eye at 21, 15, 20, 21, 11 and 10 pixels respectively. The centres of rows one and five give four intervals at the middle of the strip. Small differences such as 3.36 against 3.22 are within the uncertainty of that choice. This adapts the [earlier scale comparison](../route-hands/routes/freeze.md) to a question about layout.

For the other two columns I take the local first and 80th brightness percentiles as dark and light references. Count as dark everything below the midpoint. For gaps, sample a band one body high following the slope of each row. Count columns with no dark pixels in that band, in uninterrupted stretches at least half a body wide. Gaps can fall inside a sign or between groups. Their combined width is **not** a count of word spaces. The area column uses the complete rectangle. [Measurements at three thresholds](spacing.tsv) and [code](spacing.py) give all coordinates. Changing the cutoff from 40% to 60% of the contrast span preserves the direction of both differences at like settings. Pen width, ink colour, reproduction, slope and the small sample all matter. I would compare more hands and pages before generalising. The [imperial editions](imperial/README.md), [book with Czech glosses](prague/README.md) and [recipe archive](medical/README.md) give the sources.

A connected hand, thick strokes and short intervals can put more visible ink into the same space. The writer's motivation is open. An abbreviation can actually put **more language into fewer strokes**. We cannot infer the amount of language, speed of writing, cost pressure or an intention to leave space for additions. For reading, compare possible divisions within each hand at its own scale.

## The unusual comparison

![Prague wheel against the tall pair on f37v](details/prague-panel.png)

[Prague, Clm 826 f1v](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00095113_00006/full/full/0/default.jpg) ([offline](characters/originals/clm826/00006.jpg)) has a blue mark at x4070–4770 y1530–2160 between the scorpion and archer. The [Saxl Project, pp. 1 and 6](https://www.thesaxlproject.com/assets/Uploads/MSS-descriptions-Sufi-latinus-Munich-826-6-Jan-2025.pdf?download=1#page=6) ([offline](originals/saxl-826.pdf#page=6)) dates the book about 1400–1419 and distinguishes the outer astrological signs from the devices above and below the wheel. The [library and other marks](characters/README.md) support a comparison of form. I would leave the individual device unnamed.

The loops in [f37v, row 18](details/pairline.png), ink 74018003 x834–899 y1914–1990, meet their shafts directly. The Prague example adds two short extensions and a bent side branch with a third ring. Compare the next row at 74019008 and the unlooped left tops at 183004008 and 013 on [f103r row 4](details/four.png). The wheel supplies one figure selected from many, while the written form varies and recurs within ordinary groups. The likeness is partial. A second unusual form in a corresponding sequence would matter much more.

## What looks closest in running writing?

1. **G75 and a Latin abbreviation.** In [Mk 102 f51r, line 8](prague/details/plate-11.png) ([edition and transcription](https://digilib.phil.muni.cz/sites/default/files/pdf/131269.pdf#page=22), [offline](prague/originals/plates.pdf#page=22)), the descending pocket after the tall letters of abbreviated *nullus* has a parallel in *sexus*. The same line has *nullus* written out with a double-lobed final s. Here the two letters of the ending replace the short sign. On f103r, 183004015–16, the lobes and the descending pocket stand **together**. G64 immediately precedes G75 6,102 times within comparable horizontal runs, versus 107 in reverse. This fails the simple substitution of the two endings in that Latin example. The comparison also agrees with the [earlier Cappelli check](../cappelli/README.md#judgment) on the outline. Its broader historical dictionary did not establish the region. The 1419 book has Czech glosses and an uncertain copying place.
2. **Linked letters.** The 1419 [full spelling](details/long.png) has two tall l strokes and a small upper return. In [Vienna in 1435](charter/README.md) and [Innsbruck in 1443](imperial/README.md) a double f has a shared bar. Compare [three pairs](details/fff.png) with the [crossed G4](details/cross.png), 74001008 x1187–1269 y546–619. On G4 a cup stands on either side at the low bar. The double f descends below the bodies. A single high eye can also belong to a third letter, as in the Graz *efflagitata*. These are reasons to keep more than one division open.
3. **Other possibilities for G64.** The German [looped d in a recipe](medical/README.md), the Latin final s and the numeral 8 all have two lobes. Compare the nearly vertical 74018009 with the offset lobes at 183004015. A single silhouette cannot pick a letter.

## The calendar test

![Viennese 48 and 9 beside the end of a Voynich run](details/number-panel.png)

[ÖNB Cod. 2440, f2v](https://api.onb.ac.at/iiif/image/v3/131D8789/uk4nGb4kQndmPCFB/full/max/0/default.jpg) ([offline](numbers/originals/c013.jpg)) shows **48** beside 16 at x892–1009 y1509–1628. The [February new moon row](numbers/derived/day-six.png) gives 16 hours and 48 minutes, identified by [the labels below](numbers/README.md#what-the-48-measures). Two rows above is 58. The separate [9 in January on f2r](https://api.onb.ac.at/iiif/image/v3/131D8789/uk4nGb4kQnXDrN6u/full/max/0/default.jpg) ([offline](numbers/originals/c012.jpg)) is at x365–446 y1926–2031. [Vienna after 1440](numbers/README.md) dates the copy less tightly than the 1439 date of composition. The manuscript may extend past the requested window.

Look at [f37v, row 1](details/row1.png), 74001014–16 x1425–1554 y607–684. The first diagonal is faint. The earlier more vertical mark, G1, links to a separate ring. The calendar 4 resembles G54 more closely. The calendar neither prints the three consecutive digits together here nor explains the rest of the run.

* Of 204 overlapping windows containing one each of G54, G64 and G75 in any order inside a run, **188** have that order across 93 scans. Of those, 165 close a longer run, 21 stand alone, one opens a longer run and one lies inside. The other five orders together occur 16 times. [Counts](orders.tsv) · [all locations](triples.tsv).
* Away from f37v and f103r and requiring clear gaps or line limits on both sides, 52 of 58 windows still have that order. Of those 52, 49 close longer runs. On [f43r](../../images/085_43r_1006158.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006158)), 85002034–36 x1406–1512 y484–566, the downward diagonal nearly meets the row beneath.
* The best counterexample is [f18v](../../images/036_18v_1006109.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006109)), 132021–23 x2362–2458 y716–788. [The reverse order stands alone](details/reversed.png) with roughly 30 and 28 pixels to the neighbours by the indexed boxes. This rules out an absolute order. It does not show a quantity.
* These are counts of the working divisions. The tendency could follow from G75 alone preferring the end. I favour treating the cluster as a candidate ending to compare across longer groups. A recurring date, fixed quantity or unit could give numbers a strong order bias too. I would require a prediction of independent values on fresh examples before reading any digits.

## More unusual candidates

| Source and offline notes | Strongest visual result |
|---|---|
| [Regensburg, 1442/43–1458](astral/README.md) | [Leo](details/leo.png) has two lobes and a tail from the waist. The Voynich tail has its own pocket. A longer sequence containing both groups occurs by Leo, Cancer and Pisces. Gemini joins the feet. Jupiter has an open top. |
| [Tironian shorthand and crossed et](shorthand/README.md) | An open cap and short foot differ from G1. The Salzburg shorthand example is centuries early. Prague note-taking alone tells us no forms. |
| [Glagolitic, Prague, 1416](other/README.md) | The waist between angular compartments resembles the upright G64. The capped pair lacks the right eye of G3. |
| [Jistebnice hymn book, about 1430](music/README.md) | A staff line supplies the apparent link between neighbouring flagged notes. |
| [Notarial devices, 1417 and 1420](signa/README.md) | A pointed projection belongs to the ornate subscription initial, beside the signet. |
| [Cistercian numbers](monastic/README.md) | No secure regional witness found. In a later Norman table it is the ordinary Arabic 40 below its monastic counterpart that resembles G1 and G87. In the book 5,054 of 5,182 G1 positions are followed by G87 within a run. Repeated shape gives no reason for so many forties. |
| [Medical quantities](medical/README.md) | In the western comparison from Buchau, red points flank counts ending with a long drop before *lot*. On f37v 74018008 and 010, two free slants intervene before a bowl curving back up. |

## Audit and reproduction

[D17–D23 and Z8 in the register](../../HYPOTHESES.md#ranked-assumptions) separate shape, order, a reading and page density. D5 concerns a particular Romance system and N2 and N5 concern different marks. No language or origin follows. The useful next test for an abbreviation is a short and full spelling after the same distinctive beginning, where the proposed replacement predicts which strokes disappear and the same alternation recurs on another page.

The two original passages came from the [regional project](../germanic/README.md#what-a-spelling-has-to-explain). The [earlier numeral objection](../cappelli/review/refute-opus-xhigh.md#L70) specifically made the numeral comparisons tentative. [Prior work on f99v](../grounding/design/rules.md#L10) already used the three-form ending inside a longer lead. I claim no discovery of the shapes. The [session audit](../session-audit/README.md), [Bouchard review](../bouchard-overlap/README.md) and [earlier controls](../route-hands/routes/report.md) supply context. This search is exploratory. The independent notes linked above came from separate model readers using the same [definitions](../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../dictionary/10-review/visual/reader-guide/key.png) and [variants](../dictionary/10-review/visual/reader-guide/variants.png). Their choices are neither expert votes nor an exhaustive survey. For example, the [conjunction reader](shorthand/README.md) and [number-system reader](monastic/README.md) differ about the paler of the two G1 heads. No conclusion turns on that difference.

[order.py](order.py) uses the [shared book inventory](../parallel/inventory.cjs) via [collect](../handmer/book.py) with the current locations, runs, keys, held readings and outside list. The 33,429 complete comparable horizontal runs exclude unresolved locations. A joined mark counts once. G13 stays whole for counting. Variants remain in the sources and the order test pools them by group. The two f37v returns were inspected in parts. Exact coordinates use the upper left of each linked image. Source notes separate dates of copying, composition, issue and later ownership. The requested area is a search boundary.

Run python3 with [spacing.py](spacing.py), [order.py](order.py), [plates.py](plates.py) and [verify.py](verify.py) in this directory. The plates use rectangular libvips excerpts. The labelled previews are details of the page rendered locally at 980 pixels wide. All measurements use unscaled sources. Each linked study has a sources.tsv with URLs, versions, credits, dates and SHA-256. Open the archived pictures and documents directly as saved catalogue shells may use remote navigation. Missing alternatives include the Edinburgh image service, parts of the Penn catalogue and the full Konstanz sequence. See the [Prague](prague/sources.tsv), [medical](medical/README.md) and [notarial](signa/README.md) access notes. The complete comparison plates used here are available offline.
