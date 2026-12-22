# Six Occitan water remedies in Wellcome MS.418

**The entry on lines 9–14 probably refers to missed periods.** The same entry also mentions a spleen, a liver and a fever. A rule that assigned the whole entry or page to reproductive medicine from one expression would be misleading here. The page also gives a way to test whether a small drawing occupies the position of a word.

Read the [page at full size](originals/28v.jpg), [overview](derived/28v-000.jpg) or [Wellcome image](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0060.JP2/full/full/0/default.jpg). The [line record](lines.tsv) keeps the marks and proposed expansions separate. The [six passage records](passages.tsv) give the English sense of the historical claims, grammar and coordinates. None of these remedies is medical advice.

## Witness and selection

Wellcome dates this paper copy to the middle of the fifteenth century in France. Its description distinguishes two cursive hands, one through f. 25v and the other on ff. 26r–31v, including both Occitan and Latin. Catalogue item 6 is an anonymous sequence of 29 medicinal waters on ff. 28r–30v. The attribution to Roger Vachon concerns the preceding work on lemon balm. Neither a composition date nor an author for these six entries follows from the date or hand of the copy. See the [catalogue](https://wellcomecollection.org/works/nfn83dce), [local record](originals/alt.html) under Contents 5–7 and Physical description, and [manifest](originals/manifest.json) under metadata and items 59–62. They share catalogue data.

I read the catalogue incipit on 28r and explicit on 30v, then selected the first interior page of item 6, f. 28v, before reading its text. I kept all 30 lines, including a crease, stains and unresolved forms. This page is PDF p. 61, IIIF canvas 60. All rectangles below are left, top, right, bottom in the full 4296 × 5463 scans. The overview is the JPEG embedded in the PDF, extracted by pdfimages. The outer edge at about x 820 interrupts shorter annotations, so their lost beginnings cannot be checked.

| Main lines | Entry and surviving left edge | Larger view |
|---|---|---|
| 1–5 | Fennel, faint …nolh · | [1](derived/block1.png) |
| 6–8 | Eyebright, …rasia and angled mark | [2](derived/block2.png) |
| 9–14 | Two plant names, …afuelh and angled mark | [3](derived/block3.png) |
| 15–19 | Sage, …ia and angled mark | [4](derived/block4.png) |
| 20–25 | Scabious, …osa · | [5](derived/block5.png) |
| 26–30 | Probably fumitory, …t̃re and angled mark | [6](derived/block6.png) |

These remnants probably index ingredients. The third seems to use the second name. Its spelling may differ by one f. The six spaces between text and left edge, the small size of these notes and the marks beside four of them distinguish them from the single column. No particular annotator is assumed.

## What the recurring forms mean in context

Five entries begin with *Ayga*, the last with an apparent *Aiga*. A plant name follows. Each has *es bona* with feminine agreement. The complement can name a recipient, an affliction or a purpose. The writing can then return to a third-person verb after *Et* without restating the subject. These entries mostly list claimed uses. A repeated plant heading alone would tell us little about the internal syntax.

In 9, *autramēt* separates *mayre silua* and *Cabraffuelh*, likely two names for honeysuckle. In 10, *la mayre* is what the women have obstructed. Their inability to have *lurs flo²s* follows. Reading this as literal flowers or the name of the herb a second time fits poorly with the change to a plural human subject and the possessive. For a test within this hand, [f. 29v](originals/0062.jpg) 1080,3840,3700,4190 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0062.JP2/full/full/0/default.jpg)) has *la mayre corrompuda de las donas* in the nettle entry. The final dose on 28v follows *quartana* most closely. Its scope is uncertain.

A separate lexical comparison after the first reading supports “periods”. In the RIALTO edition of [Las vertutz de las herbas](https://www.rialto.unina.it/testi_pratici/las-vertutz-de-las-herbas/) ([local](originals/rialto.html)), Princeton Garrett 80, f. 15v, col. a, beginning at row 15, the opening remedy links failure to have one's *tems* to regaining *sas flors* (HTML lines 85–87). Chantilly, Musée Condé 330, prose text on f. 53v, brings *sa flor* and *la mayre* together (1890–93). These are edited redactions of another herbal with a common source, as the edition notes at 2184–90. They supply vocabulary, with no independent verification of the letters on 28v.

By contrast a passage explicitly about conception occurs in the preceding work, [27r](originals/0057.jpg) 510,2520,3510,3230 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0057.JP2/full/full/0/default.jpg)). It mentions women who desire children and claims the water *fa con / cebre*. This comparison was selected afterwards. Neither entry on its own tells us about lunar timing or the purpose of the whole collection.

## Two readers and difficult signs

I saved [my first pass](first.md) before comparing the [independent reading and its crops](../../readers/oc.md). We agreed on the six divisions, the two names in 9, the likely sense of 10–11 and the placement of both heart outlines. The line record adopts the second reader's Unicode convention with changes from checking both readings against the scan. The [record script](derived/record.py) makes these choices explicit.

- The tall q with an arch in 10 can give *que*. In 1 the mark is more angular, and *qui* is plausible. The last entry on [28r](originals/0059.jpg) 715,3550,3435,4460 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0059.JP2/full/full/0/default.jpg)) repeats the clause about washing the eyes. I revised *lana* to *laua*. There *cōtra la laganha* also supports expanding the bent, descending ꝯ̃ before *laganha* in 7 as *contra*. Compare the shorter curl followed by *tra* in 18.
- My first *fremp* in 4 was wrong. The distinctively tall initial of *romp* recurs with *la peyra* in [26v](originals/0056.jpg) 1100,2000,2200,2400 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0056.JP2/full/full/0/default.jpg)) and *rompre* in [29r](originals/0061.jpg) 715,1220,3495,1832 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0061.JP2/full/full/0/default.jpg)). I also accept the second reader’s *corrūpudas* in 5 and 30 because a second small stroke intervenes after the round r, as well as *prusiment* in 6 from the high tick, and *culher* in 14 because h has a trailing descender as in *miech*.
- The short hook before *fortar* in 15 and *forta* in 17 supports my tentative *(con)*, especially beside *conforta* in 2 and *con / forta* in 7–8. The second reader's *a* is a real alternative because the hook is shorter than in 7. Both give a strengthening sense. In 19 the two guesses *palatiquamēt* and *palatiquimēt* are insecure. The Latin sage paragraph on [3r](originals/0009.jpg) 603,2096,3203,2796 ([online](https://iiif.wellcomecollection.org/image/b19295121_ms_418_0009.JP2/full/full/0/default.jpg)) includes *contra paralisim*, but the indications diverge. One cannot fill the Occitan line from the Latin.
- A divider is unlikely in *lo · ♡ · et lo fege* (17) and *de ♡* (21). Deleting the outline would strand an article or preposition. Compare *lo · ♡ · et las venas* on 27r (560,1140,3470,1610), 28r (720,1950,3420,2300), and 29v (1020,2300,3910,2980). On 26v (1020,3240,3935,3688) the hand writes *al cor*. This supports “heart” without settling which spelling to supply.
- In 18 and 30 a rounded stroke favours *poyriment*, but *peyriment* remains possible. In 22 two labels for sufferers remain unclear. Theriac alone cannot decide between fainting and poisoning. In 24 the tiny letter after s may be e or i. In 26 the raised 9 suggests *fum(us)*, stronger than my initial guess. In 27 the other reader saw *mezinas*. The shape like 2 is also used for r in *garda* in 29. I lean towards *merenas*, given *morenas* beside *melsa* and *quartana* in the second entry on 29r. The vowel and meaning remain unresolved.

In the line record, · and / record stops and steep strokes. ⸗ represents one rising line-end stroke. The high dot beside d is shown as ˙ where conspicuous, with a possible e in brackets. Macron and tilde approximate arch and bent mark, ² and ⁹ raised signs, ꝑ a crossed p and ꝯ a descending curl. Parentheses supply letters. Square brackets flag uncertainty, including [ ] for a doubtful space. Tall and round s, forms of r, the compact Et and ticks over i are normalized. Spaces are estimates. Marginal annotations are kept outside the 30-line count.

## Offline evidence and limits

The [complete facsimile](originals/MS418.pdf) ([Wellcome PDF](https://iiif.wellcomecollection.org/pdf/b19295121)) contains all 74 views after a cover sheet. [IIIF metadata](https://iiif.wellcomecollection.org/presentation/b19295121) is [saved locally](originals/manifest.json). Seven additional full-resolution JPEGs cover all folios discussed here. [Sources](sources.tsv) includes dates, SHA-256 digests and the [catalogue thumbnail](originals/thumb.jpg). The original HTML pages require a connection for site styling and navigation. Their text and the catalogue image are available locally.

I found no existing copy by work ID, digital identifier or RIALTO address in the project or archive index. I could read [the manifest-linked record](https://wellcomecollection.org/works/f6nzyzh4) through web search. Direct retrieval returned 404, as did the catalogue API requests for f6nzyzh4 with items and identifiers, with or without production, languages and notes. The [viewer](https://wellcomecollection.org/works/f6nzyzh4/items?shouldScrollToCanvas=true) returned an empty body. The alternative catalogue page and original manifest preserve the description. I found no edition of this specific folio to check the readings against.

This case supplies a control for asking whether a repeated form occupies the same grammatical position across entries, and whether a presumed separator can be omitted without disrupting the syntax. It supplies no reading of MS 408, and gives no reason by itself to choose Occitan for that manuscript.
