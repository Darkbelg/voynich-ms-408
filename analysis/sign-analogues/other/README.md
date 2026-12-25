# Does the Glagolitic hand at Emmaus offer a model for the repeated signs?

**Prague, 1416.** The most suggestive overlap in this sample is a small figure with a narrow waist between two compartments. Both hands repeat it. The Prague version has angular corners and usually shares level edges with its neighbours. Nothing here determines what the Voynich form means.

The Czech Academy of Sciences’ Institute of Slavonic Studies identifies the National Library of the Czech Republic’s XVII A 1 as an Old Czech translation written in Glagolitic at the Emmaus monastery in Prague in 1416. See the [publisher’s entry](https://www.slu.cas.cz/cs/publikace/ceska-bible-hlaholska) for Ludmila Pacnerová’s 2000 edition, [offline](originals/edition.html), first two sentences under the ISBN. This attribution concerns the writing of the manuscript. The image repository also carries a conflicting language tag. I follow the edition’s publisher on language. The script alone would not settle it.

![Prague f253r and the two Yale passages compared at different scales](plate.png)

## What to compare

I looked for a shared construction that could help a reader tell where one sign ends. The same arrangement of loops, bars, upright strokes and returns in successive occurrences would favour a useful analogue. Simple corners or stems with different connections would favour incidental similarity. I used the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. The two Yale passages were supplied for comparison. Coordinates refer to the upper left of each linked original.

- [Yale f103r](https://collections.library.yale.edu/download/tiff/1006254) · [offline](../../../images/183_103r_1006254.tif), row 4, inks 183004006–027, x542–1113 y381–454. Four tall pairs each have a right turn above the bar connecting the stems. The first three turns have pale centres to different degrees. The last is dark and angular. In the first two runs a low cup precedes two lobes and a long downward curve. In the last two a second cup occupies the comparable position. The triangular heads and long thin descents occur only in the first and third runs.
- [Yale f37v](https://collections.library.yale.edu/download/tiff/1006147) · [offline](../../../images/074_37v_1006147.tif), row 18, inks 74018007–013, x1014–1459 y1959–2079. The [current locations](../../dictionary/10-review/visual/symbols/current/locations.tsv) end this row at 74018013. The larger vertical range includes the long right tail there. At 74018007 and 009 a narrow waist connects two lobes. The top of the second stands almost directly above its lower loop. The boundaries between these runs and before the last ring are marked possible in the [book’s run table](../../dictionary/10-review/visual/symbols/current/words.tsv), runs 7401802–04. Expanding each G13 in 74018008 and 010 gives a low pocket with its own right leg, two further down-right strokes and a bowl whose rim curves back left. In the second instance a thin line from the row above comes down to the pocket.

## A continuous comparison

I used the first eight lines below the heading on [f253r](https://commons.wikimedia.org/wiki/File:Bible_Emauzsk%C3%A1_253r.jpg) · [offline colour image](originals/253r.jpg), left column x135–499 y92–322. The coordinates below refer to that 960 × 1280 JPEG. They do not refer to an enlargement, a library master or the bundled DjVu.

| Prague passage | Yale counterpart | What survives comparison |
|---|---|---|
| Line 1, x255–270 and x367–381 y107–125. Again line 4, x228–240 y190–205. | G64 at 183004010, 183004015 and 74018009 | Two small compartments meet at a pinched waist. The angular ends in Prague align with long, straight upper and lower edges. On f103r the upper eye projects above the adjacent low cup and is displaced to the right. The more upright f37v instance is the better comparison. At this resolution the closure of every Prague corner is uncertain. |
| Line 2, x262–275 y136–152. Again line 4, x190–205 and x302–316 y189–206. | G3 at 183004008, 183004013, 183004019 and 183004024 | Two short legs under a broad cap leave a light area at the top. That area sits **over both legs**. On f103r a loop or turn projects **to the right of the right stem**, while the left shaft extends above the connecting bar. Both Voynich shafts reach down from well above body height. |
| Line 1, x143–177 y106–124, and line 5, x197–231 y216–232. | Expanded G13 at 74018008 and 010 | Closely spaced downstrokes recur. Here they stand upright against horizontal edges. I cannot isolate the same free slants between a low pocket and a sweeping return. Two neighbouring legs could look like strokes of a single character in a small crop. |

The strongest objection is that the upright G64 at 74018009 really does have a similar outline, and pen width can change the shape of the compartments. But that outline is also shared with [numeral examples in the earlier Cappelli study](../../cappelli/README.md). The accompanying tall pair and returning bowl would help distinguish the scripts. Neither was reproduced here. A dated local hand that paired the two-lobed mark with the same distinctive side loop, or repeatedly made the same changes to the slants and return, would warrant a closer comparison. This small sample cannot exclude other Glagolitic hands.

This leaves us no closer to reading either passage. It does not identify a Glagolitic letter, assign a value to G64 or establish a new character division. It supplies no independent geographical evidence for [LOC1](../../../HYPOTHESES.md), no expansion for D5 and no new test of D8 or N1.

## Offline evidence

The [ledger](sources.tsv) records URL, credit, version, date, SHA-256 and size. The [complete Commons category](https://commons.wikimedia.org/wiki/Category:%C4%8Cesk%C3%A1_Bible_Hlaholska) · [saved listing](originals/category.html) had three files. All are saved.

- [Colour f253r](https://commons.wikimedia.org/wiki/File:Bible_Emauzsk%C3%A1_253r.jpg) · [record](originals/253r.html) · [image](originals/253r.jpg).
- [Additional monochrome leaf](https://commons.wikimedia.org/wiki/File:Bible_Emauzsk%C3%A1.jpg) · [record](originals/emauzska.html) · [image](originals/emauzska.jpg).
- [Complete DjVu](https://commons.wikimedia.org/wiki/File:CZ_NK%C4%8CR_XVII.A.1_%28Vy%C5%A1ebrod_Glagolitic_Bible%29.djvu) · [record](originals/emmaus.html) · [517 images](originals/emmaus.djvu). I verified the container length, all page headers and the Commons checksums for all three downloads. Only the colour leaf supplied the comparison table.
- [Publisher](https://www.slu.cas.cz/cs/publikace/ceska-bible-hlaholska) · [record](originals/edition.html) · [cover](originals/cover.jpeg). I used the publication description. I did not consult the printed edition. Saved web pages preserve the original links, so use the local image links here offline.

The [Yale ledger](../../../index.csv) supplies the two original photographs and checksums. Run [plate.py](plate.py) with Python 3.11 or later, Pillow and DejaVu Sans to verify the downloaded hashes and reproduce the photograph sheet. Its boxes retain the original orientation and proportions.
