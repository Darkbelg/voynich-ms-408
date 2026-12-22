# Does the middle group mean “one more”?

[Compare the lines](../venus/index.html#between) · [Look up the middle and its alternatives](../index.html#reading/between) · [Test the three ingredients](../venus/index.html#powder) · [Compare the two sides of f107](../venus/index.html#twins)

**One prediction worked.** Outside f111v there is another line with the same middle group between two otherwise similar groups, the second with one extra cup. On the first page the count goes from three to four. On the second it goes from two to three. **I would not translate the middle as “one more”.** Only one of 140 eligible occurrences outside the first page works, and there is a possible decrease on f111v itself. The evidence supports comparing the structure of the lines.

## Count the low cups

![Three cups on the left and four on the right, with a raised hook over each bar](../venus/plates/196017006.png)

**[f111v](../../../images/196_111v_1006267.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006267)), 196017006–015, x829–1269 y1056–1158.** Follow the middle row. Each raised hook and bar owns its first two cups. Before the hanging pocket I count one further cup on the left, then two on the right, the last very small. There are roughly 45 pixels before the central oval. The two high shafts have a free left point and a right eye. The low arch has its own leg, two further slants and a bowl coming back to an open tip. About 22 pixels separate it from the next marked bar. See [reader I](../powder-i/README.md) and [reader J](../powder-j/README.md).

![Two cups on the left and three on the right, with bare bars](../venus/plates/199009021.png)

**[f113r](../../../images/199_113r_1006270.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006270)), 199009021–028, x847–1228 y644–702.** Here the two ends are plain bars and rings. Two cups under the first bar, then two under the other bar and a separate third. The apparent rise at the right of that bar belongs with the triangle above at 199008027. A tail from 199008026 meets the high right edge of the returning bowl. Both [reader K](../powder-k/README.md) and [reader L](../powder-l/README.md) saw the two extra slants in the middle after the arch leg. The gaps are about 24 and 40 pixels. Both also questioned the preceding hook at 199009020, outside the comparison.

This line was found by a [prediction recorded after seeing f111v](between.md). The search excluded the whole of scan 196. Other studies had used the manuscript, so this is a new prediction of a relationship on an already studied collection. I checked the new line in the ordinary photograph after the search.

### Two objections from the same page

![The additional cup is on the left on row 42](../venus/plates/196042021.png)
![The following three-cup group appears twice](../venus/plates/196042029.png)

On **f111v row 42**, 196042021–032, x1463–1944 y2540–2623, the count goes down from four to three. Another three follows immediately at 196042033–036, x1965–2109 y2556–2617. The lower lobe at 031 is dark and hard to separate from a descending stroke. The book gives the same middle as on row 17. But in the [detail at 196042028](../powder-b/1670-close.png) I see just two slants **in total** after the low curve. Both [reader A](../powder-a/README.md) and [reader B](../powder-b/README.md) question the join to the first. Either it is the arch leg, leaving one free, or there is a separate open cup and two free slants. I cannot justify the leg plus two more seen on row 17. This weakens both the proposed decreasing example and the ingredient match below. I cannot discard it solely because it reverses the count.

![The adjacent line has no oval before the tall pair](../venus/plates/196018018.png)

On **row 18**, 196018018–027, x1326–1719 y1139–1223, the marked groups seem to reverse the order of row 17. One bridge and the last of the extra cups are less distinct. My [initial description](between.md) called the middle shorter. **That was imprecise.** Both middles have three positions in the book. This one lacks the initial oval. At 196018023–024 a single low cup precedes three slants, with a faint trace to the first. Expanding the current assignment would imply a second low pocket that I cannot see. A joined leg would leave two free slants. The middle may be related, but I would keep it separate.

On [f103r](../../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254)), [183010023–033](../venus/plates/183010023.png), x1258–1688 y677–767, both sides have three cups, then two lobes and a pocket. The left tip in the middle **loops**. A small break in the arch leaves three free slants after a cup possible. This is the best competing example if the high tips are treated alike. One case cannot make the loop mean equality.

### How often should the prediction work by chance?

For each middle with clean complete neighbours on one row, hold the neighbours in place. A success requires identical surrounding forms apart from an internal run of extra cups at the same place, with a difference of exactly one. Zero extra cups on one side is allowed. The test allows either direction. The [calculation](between.py) reassigns the middle groups within each scan without replacement and combines the resulting hypergeometric distributions. Overlapping triples share material. This is a comparison with shuffled positions, with no assumption that a real language would follow that distribution.

| Indexed groups | Eligible | Differ by one cup | Expected | Chance of at least as many under reassignment |
|---|---:|---:|---:|---:|
| f111v, where we found the pattern | 7 | 2 | 0.075 | 0.0019 |
| Every other scan | 140 | 1 | 0.500 | 0.397 |
| Scans 183–205 except f111v | 62 | 1 | 0.262 | 0.233 |
| Every other scan, pooling tall tips | 265 | 1 | 0.923 | 0.607 |

The first result is especially susceptible to choosing a striking example. Even the simple correction in [the full comparison](operators.tsv), for 22 candidate middles and twelve settings on the discovery scan, gives 0.505. Under trial divisions the independent count is still one in 140. [All qualifying comparisons](middle.tsv) include only one doubled following group. [The direct pairs](no-middle.tsv) can occur without a middle on other lines. A connector such as “and” also lacks a convincing excess over other middles. A count of *cups* is observable. A number of doses, days or units of weight needs separate evidence. I would reopen this if an identifiable unit or an independent list of quantities predicted the direction and the correct ending before inspecting the passage.

## How a proposed childbirth powder led to the count

The [historical forecast](../powder-source/README.md) comes from the German Salernitan book, Breslau Rhedigeranus 291, 54a, section 10,2 in [Leidig, printed p. 97, PDF 98](../../recipe-parallels/german/originals/LeidigFrauenheilkunde.pdf#page=98) ([Würzburg](https://opus.bibliothek.uni-wuerzburg.de/files/1310/LeidigFrauenheilkunde.pdf#page=98)), [lines 4222–4245](../../recipe-parallels/german/auxiliary/study.txt#L4222). In the context of difficult delivery, the author directs the reader to give the woman oxizacram and a powder from maidenhair, from mint and from wormwood, then to give her the powder with wine. The three ingredients have the same introduction. The syrup is separate in the wording. The text gives no dose here. This is a translation of the historical instruction alone.

The related Latin [*Trotula* §91, printed p. 100, PDF 119](../../figures/fertility/comparison/originals/green.pdf#page=119) ([original](https://ndl.ethernet.edu.et/server/api/core/bitstreams/b73a9967-44d7-4f68-9290-173bd2c90cd4/content#page=119)) and [Wulff, Irish III §19 p. 38](../../recipe-parallels/targeted/originals/G600011.html#p38) ([CELT](https://celt.ucc.ie/published/G600011.html#p38)) keep mint then wormwood with the syrup. Both omit maidenhair and wine here. The Irish gives a scruple of each. The same bath, oil, sneezing and walking sequence points to shared transmission. The PDF locator above corrects the [earlier forecast](pair.md). [Other historical comparisons](../powder-alternate/README.md) give water mint and wormwood in a list of styptics, or separate fen mint from wormwood by several ingredients. Even a secure pair would have difficulty identifying the preparation.

### Three proposed terms in the right order

![The three groups in the middle row on f111v](../venus/plates/196042016.png)

I used the [277 intervals by marginal stars](../../sentences/intervals.tsv) under the excess rule. Each of three successive groups had to have at least three positions, occur in its assigned plant passage and be absent from the other two. **Exclusivity here concerns only the three passages.** It does not imply the words were rare elsewhere. The [plan](powder.md) allowed checks for a common beginning, ending or separate preceding term, and a joining word before the last item.

No repeated introduction survives. In fact no comparison list produced the three separate introductory terms either. Without that constraint one line fits, 196042016–028, x1290–1791 y2529–2618. Of 900 other triples with similar passage lengths, 279 achieve at least one such same-row match, 289 with trial divisions. Allow any break inside the same star interval and the indexed result is 303 of 900. With a joining word three indexed rows fit, on scans 183, 191 and 196, using different groups. Forty of 900 controls do as well. This was one among many orders, divisions and variants. [Sizes](powder-lengths.tsv) show that the six nearest comparison passages for the first plant are all shorter. See [all orders](powder.tsv) and [individual hits](powder-sites.tsv).

| Proposed plant | Ink check |
|---|---|
| [Maidenhair F165](../index.html#drawing/F165) | The first indexed group matches [f101r](../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)), 178012005–009, x3441–3593 y1926–2013. But after the small cup at 196042018 there is **another open cup** at x1368–1389 y2557–2581 inside the box for 019, before a separate ring. The first comparison has only one cup. The revised six occur one row lower at 178013051–056, x5358–5508 y1999–2066, with a weak second cup and interference from above near the hook. Neither lies immediately over F165 at x6042–6557. The writing is shared by 29 drawings. |
| [Mint F196](../index.html#drawing/F196) | The second appears at [f101v](../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), 180006032–036, x1900–2075 y2748–2823. Two cups under a plain bar, two extra, a double lobe and a pocket. F196 lies at x495–1135 and shares the writing with 14 others. |
| [Wormwood H132](../index.html#drawing/H132) | The third appears on [f95v1](../../../images/172_95v_1006243.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006243)), 172013009–011, x1043–1227 y1236–1302. Here I see an arch leg **plus two**. Neither alternative for 196042028 preserves this match. The indexed form appears in 33 large plant contexts. |

[Reader C](../powder-c/README.md) and [reader D](../powder-d/README.md) checked the original three passages. [Reader G](../powder-g/README.md) and [reader H](../powder-h/README.md) checked the second line on f101r and two comparisons elsewhere. The [alternative readings](new-reading.tsv) and [locations](new-sites.tsv) leave the book intact. Specifying a free point at three inspected places and leaving other unspecified tips unclassified can make the new first term look unique. The base sequence occurs much more widely.

### Can mint and wormwood survive on their own?

The [pair counts](dose-counts.tsv) and [full lines](doses.tsv) give no second adjacent complete pair in that direction with two extra cups, a free tip and the same ending. The occurrence on f111v is the discovery itself.

* On [f79r](../../../images/143_79r_1006216.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006216)), 143032004–018 x595–1153 y2232–2307, one group intervenes. It begins with a triangle, ring and tall shafts and repeats the two extra cups, lobes and descent. It supplies no independent powder or amount.
* On [f85r1](../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006228)), 155014026–034 x1340–1703 y1332–1411, the tall tip loops. The alias 027 goes with 026 and counts once. The bridge across its first two cups is uncertain. On [f106r](../../../images/189_106r_1006260.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006260)), 189046031–042 x1821–2186 y3152–3255, a possible reversal has an additional initial triangle and the loose cup with two slants as a competing reading. See the [photographs together](../powder-g/comparison.png).
* Pooling tall tips removes the distinction between the last term and a group on the first ingredient panel at 178016016. [Compare the pairs on f107](../venus/index.html#twins). On [f107r](../../../images/191_107r_1006262.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006262)), 191034031–036, x1577–1940 y2150–2228, and [f107v](../../../images/192_107v_1006263.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006263)), 192032016–021 x1158–1511 y2060–2136, a free left point precedes a loop. [Readers E](../powder-e/README.md) [and F](../powder-f/README.md) independently saw that change and two free slants in all four endings. The oval at 191034034 has small breaks. Among [indexed doubles](same-tips.tsv) there are six free then loop, six free then free, three loop then loop and a [reversal](twins.tsv) on [f50v](../../../images/100_50v_1006173.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006173)), 100010001–006 x2228–2653 y908–969. The order cannot by itself specify two different herbs.

Another test used the *Lylye* [p. 83 rows 15–17 and 27–31](../../recipe-parallels/english/originals/ingredients.pdf#page=83) ([original](https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf#page=83)). Two preparations end with plantain juice, wormwood juice, milk and mint juice, wormwood juice, milk respectively. In the second, cypress nuts and leaves precede the juices. [No repeated cypress term](dose-words.tsv) from F143 survives the comparison. The [predicted juice pairs](new-milk.tsv) occur only on this same leaf under strict divisions. **The following groups differ.** Each instead repeats the group before the proposed wormwood with one cup changed. That failure prompted the test on f113r above.

## Could the apparent first ingredient mean a fern or a lunar date?

The [earlier study of the polypody label](../parts/README.md) found the same six base positions beside other pictures. On [f102v2](../../../images/181_102v_part_1006252.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006252)), 181119001–007 x1500–1759 y2103–2179, the six are followed by one G13 with two additional slants. That gives seven whole positions or ten expanded. The six alone stand by the proposed hart's tongue on [f100r](../../../images/177_100r_1006248.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006248)), 177115001–006 x655–820 y2017–2108. The attribution is uncertain. They also appear beside a head at a pool on [f82r](../../../images/149_82r_1006222.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006222)), 149113001–006 x1655–1777 y3328–3411. The [other passages](fern.tsv) and [neighbours](fern-next.tsv) do not predict the other two putative ingredients together.

The [independent historical comparison](../fern-source/README.md) found a more specific alternative. Venice, Marciana Lat. VI, 59, [299v, left y112–505 and right y145–457](../../north-italy/herbals/originals/marciana/0650.jpg) ([original](https://www.internetculturale.it/jmms/cacheman/normal/marciana/Biblioteca_nazionale_Marciana_-_Venezia/oai.193.206.197.121.18.VE0049.CSTOR.244.12001/650.jpg)) gives hart's tongue leaves in June, roots in October, both on a waxing Moon. The leaves keep a year and the roots two. Polypody shares the second instruction and maidenhair refers back to the first in another entry. In the same work [peony, 164v right y230–551](../../north-italy/herbals/originals/marciana/0374.jpg) ([original](https://www.internetculturale.it/jmms/cacheman/normal/marciana/Biblioteca_nazionale_Marciana_-_Venezia/oai.193.206.197.121.18.VE0049.CSTOR.244.12001/374.jpg)) explicitly contrasts waxing and waning.

I [tested the six and both ends of lengths three to five](moon.md). The earlier search had already exposed the absence of the full peony group. The new questions concerned the parts and their distribution. The test compares the unspecified book tip first, then pools tips. Neither rule changes the following results.

| Place | Result in ordinary text, keeping the small captions separate |
|---|---|
| Hart's tongue and polypody panels | Zero and four complete units respectively, against two and one predicted. The first six do start the longer polypody caption. The proposed oak caption 181107001–003 has two unresolved positions and shares this panel. |
| Peony H126 and wormwood H132 | Neither has the six, even inside a longer group. Neither has a separately divided beginning or ending of three to five. The mint panel likewise lacks the complete six. |
| Two proposed Moon labels, inner line and adjacent paragraph | No tested beginning or ending even inside a longer group. The corresponding positions for the Sun are also empty. |
| Zodiac rings | A whole unit in Cancer and Libra, two in Taurus and one in Pisces. None in Gemini or Scorpio. It fails to distinguish June from October. |
| Other proposed companions | The six in [plantain](../../../images/050_25v_1006123.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006123)), 50006002–007 x853–1054 y740–811, lie inside a longer group. The last five alone in [liquorice](../../../images/165_90r_1006236.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006236)), 165005011–015 x1062–1219 y2460–2528, are a weak partial match. The bindweed caption on f100r, 177102001–007, contains neither. |

[Counts](moon.tsv) · [Every matching location and box](moon-sites.tsv) · [Historical pages, originals and hashes](../fern-source/sources.tsv). The [subsequent photographic review of all five zodiac sites](ring-report.md) found a different tip on one bull. Ten large herbal passages have the six somewhere within the line, 93 have the first three and 77 the last three under the strict book comparison. A date or generic plant part would have to explain why exactly these pictures and lines receive the expression. No specific word has passed that test.

## Record of the tests

[Three ingredients](powder.md) · [Two ingredients](pair.md) · [Review of the extra cup](powder-ink.md) · [One cup more or less](between.md) · [Lunar alternative](moon.md) · [Photographs, URLs, coordinates and checksums](../venus/photos.tsv) · [Rebuild](../README.md#reproduction)

These are successive checks with earlier discoveries disclosed in the notes. The [same inventory rules](README.md#reproduce-the-comparison) apply. The change to 196042019 is a local alternative for testing. The open readings of 196042028 and 196018023–024 remain visible alongside the book. Original groups, variant records, aliases and prior conclusions are preserved.
