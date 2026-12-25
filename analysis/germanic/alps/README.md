# From the Alps to Prague

23 December 2026 · [Plan](plan.md) · [Wider comparison](../README.md) · [All scores](comparison.tsv) · [Decision history](../../../HYPOTHESES.md#decision-history)

**I would test Central Bavarian German first in this area, alongside Bohemian–Moravian German.** This is a choice of historical comparisons. We have no verified German sentence in MS 408. The user set a search region. The [Prague ownership history](../../session-review/book-and-place.md#L47) leaves the writing place open.

## What the ranking can see

I overstated the conclusion when I said we had “narrowed the historical search considerably.” The ranking selects comparisons within the region we chose. It gives no independent location and no visual correspondence between scripts.

The [calculation](../rank.py#L54) gives each distinct unit a numerical label in order of first appearance within each text. A sign's identity within its own text matters. Its outline and resemblance to a sign in another text never enter the distance. As a check I replaced all 51 distinct units in the first 5,000 scored words of [F021](ref/data/ref_F021_diplomatic.txt#L1) with integers in reverse sorted order. All fourteen measures were identical and agreed with the [saved values](metrics.tsv). This checks the calculation only.

For comparison by eye see [Yale f103r](https://collections.library.yale.edu/download/tiff/1006254) ([local detail](../../route-hands/routes/derived/u-context.png), ink 183036025 at x1286–1327 y2122–2169). Two shafts reach the writing line separately, with a high link and a right loop. In [Michael of Rhodes 92b](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/images/092b_o.jpg) ([local detail](../../route-hands/routes/derived/m-context.png), x364–375 y85–104), the high arch has a different lower structure. The [earlier handwriting study](../../route-hands/routes/report.md#look-at-the-feet-of-the-tall-loops) found partial parallels, with no close match across passages. Michael belongs to that separate comparison. We have no visual ranking of the 23 regional texts.

## A local archer and a question in two languages

Compare [MS 408 f73v](https://collections.library.yale.edu/download/tiff/1006207) ([local detail](../../provenance/details/archer.png), x1230–2060 y1310–2100) with [Heidelberg Cpg 291 f16v](https://digi.ub.uni-heidelberg.de/diglitData/image/cpg291/4/016v.jpg) ([local](medicine/originals/cpg291-16v.jpg), x250–1180 y135–665). The Voynich figure carries a lowered crossbow. The Bavarian archer kneels and aims under a crescent. The [catalogue](https://kdih.badw.de/datenbank/handschrift/87/1/1) ([offline](medicine/originals/kdih.html)) describes Bavarian writing and a calendar pointing to Passau or Freising, after 1477 and before 1496. That late witness cannot date the model for MS 408. The [Swabian relative](../zodiac/README.md) belongs to the same textual tradition.

The Bavarian book uses Latin *Sagittarius* and a German heading together. Its [f8v](https://digi.ub.uni-heidelberg.de/diglitData/image/cpg291/4/008v.jpg) ([offline](medicine/originals/cpg291-8v.jpg)) asks in German which sign the Moon is in. [Křišťan of Prachatice, Prague lectures of 1407, canon 40](https://filosofia.flu.cas.cz/upload/__ebook/ebook-119.pdf#page=257) ([offline p. 256](medicine/originals/prachaticz.pdf#page=257)) asks the same in Latin. The [two methods](medicine/README.md) differ. Age in days and position in degrees can even be two stages of the same calculation. The [Old Czech herbal](books/README.md) has Latin plant names with vernacular explanations. These books support testing mixed terminology. They cannot assign a language to the Voynich labels, main text or manuscript as a whole.

## What came closest

The [regional table](comparison.tsv) marks the subset with `scope=core`. I used one main version per work. There are 18 regional [German witnesses](ref/README.md), 5 [Old Czech medical texts](books/README.md), the [Prague Bible](czech/README.md) and 2 [Latin texts](latin/README.md) associated with Prague or Vienna. Two short German witnesses and one short Czech text contribute only to the position and repetition checks. The remaining 23 comprise 14 Bavarian, 2 Bohemian–Moravian German, 5 Old Czech and 2 Latin samples. These are comparison texts for regional writing. Only some carry a secure writing place. Charles IV’s autobiography and neighbouring German varieties are separate controls.

I averaged the fourteen-measure distance across [six disjoint 5,000-group samples](../../handmer/nearest/features.tsv) of ordinary lines, always against the first 5,000 words per historical text. Smaller is closer. The two columns change how one arch with slants and a return is counted in MS 408. They reuse the same passages.

| Selected main versions | G13 whole | Expanded |
|---|---:|---:|
| [Heinrich der Teichner, poems, F021](ref/data/ref_F021_diplomatic.txt#L1), Central Bavarian | 7.07 | 7.65 |
| [Klosterneuburg Märterbuch, F024](ref/data/ref_F024_diplomatic.txt#L1), Central Bavarian | 7.24 | 7.87 |
| [Mining law, F332](ref/data/ref_F332_diplomatic.txt#L14), Bohemian–Moravian German | 7.38 | 7.90 |
| [Buch der Natur, F001](../ref/data/ref_F001_diplomatic.txt#L2), Central Bavarian | 8.37 | 8.92 |
| [Urine and pulse, KNM IV H 28](books/data/LekMuz_O_moci.txt#L1), closest Old Czech | 9.06 | 9.55 |
| [Piccolomini, Vienna dateline](latin/data/latpiccolomini.txt#L1), closest local Latin | 9.49 | 10.27 |
| [Vodňany herbal](books/data/LekVodn.txt#L2), Old Czech | 10.12 | 10.69 |

The [ReF header for F021](ref/witnesses.tsv#L7) says *mittelbairisch*. The manuscript is Vienna ÖNB Cod. 2901, approximately 1360s–1370s. The writing place field is empty. The assignment describes its written dialect, which also occurs in the Austrian area. When I restrict the German candidates to [explicit localities](ref/regions.tsv) F025, Munich, edges out F022, Vienna, 7.94 to 7.98, with the original divisions. This is too little to choose a city.

**Checks on the lead.** F021 leads each of the six samples in both columns with one primary version per work. The [follow-up](robust.tsv) also puts it first on mean distance using historical final windows, expansion of German abbreviations together with ReF spelling simplification, and then removing combining marks and mapping long s to s in all comparison texts. Final windows overlap opening windows in texts under 10,000 words. These are checks on sensitivity. They provide no independent new manuscript evidence. If every possible Voynich gap is joined, the first and last 5,000 both favour Piccolomini, with poorer distances. With frequency and order measures alone, F024 leads for historical openings and the Old Czech book on women and children leads for endings.

**How much does first place tell us?** Each of the 23 known texts has another regional text at distance 3.99 or less. Even F021's closest of the six windows is 6.66 away. [Leaving each known work out](other.tsv) returns the same comparison category in 16 of 23 cases. Both Bohemian–Moravian German works instead select Bavarian. Neither Latin text selects Latin. In the [larger set](comparison.tsv), Middle Low German and Middle Dutch examples both beat F021 on the primary whole-G13 average. The German sources share transcription conventions, the two 1444 Czech pieces share a codex, and the two Latin samples are a sermon and a novella. The Czech medical texts are edited, and we lack a matched local Latin medical sample for the statistics. This method cannot separate place, genre, language and editorial practice reliably.

## A direct test of the proposed German

I repeated the [earlier four-word comparison](../../cicada3301-kig/README.md#would-these-readings-locate-german-noun-phrases) using the actual regional samples. Its prediction is more useful than resemblance. If the four forms regularly read *dem, den, der, die*, their immediate neighbours ought to resemble those seen in the regional German spellings.

- [All 18 regional German samples](articles.tsv), diplomatic divisions, contain 2,718 literal instances of *dem* in 279,517 words. **None has adjacent *dem dem***, including across ten-word divisions and allowing *deme* for either word. ReF's expanded versions have 3,125 instances of *dem* and still no such pair. The [earlier MS 408 counts](../../cicada3301-kig/contacts.tsv#L6) require 16 within indexed segments or 13 with trial divisions, including the [f21v comparison](../../cicada3301-kig/passages.md#f21v).
- Any two of the four words touch 134 times in ten-word blocks against 763.82 expected if each block kept its contents in random order. In the earlier Voynich segments it is 74 against 86.93. Repeated words and unusual word order in verse are included. The [five most common preceding words](predecessors.tsv), learnt separately in each text on alternating 200-word stretches and scored on the others, cover 1,209 of 2,447 eligible *dem* occurrences. Even F021 has 65 of 174. Compare [56 of 362 on the early Voynich plant pages](../../cicada3301-kig/neighbours.tsv), using alternating leaves. Segment sizes and training samples differ. The exact spelling test misses other contractions and pronoun forms.
- **Counterexample.** [F332 lines 1087–88](ref/data/ref_F332_diplomatic.txt#L1087) really does contain *uon dem den der uorleyher*. Roughly, “from the person whom the grantor …”. A demonstrative, a relative pronoun and an article can touch in real regional prose. That permits individual strings and does little to explain repeated identical pairs across the manuscript.

The fixed four readings still fail. A different German reading would have to predict what comes before the form, how the following noun varies and where identical copies are licensed on unexamined leaves. The [position and repetition results](../README.md#what-a-spelling-has-to-explain) make this a test of the unit being read as well as of the language.

[Regional calculation](../regional.py) · [Spelling checks](../robust.py) · [Article checks](../articles.py) · [Sources and offline rebuild](../README.md#reproduction)
