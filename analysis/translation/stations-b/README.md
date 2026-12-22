# A later list of lunar mansions

Agrippa's *De occulta philosophia libri tres*, II.33, [1533], pp. 175–178, gives a **conditional test of an ordered list**. If the entries in another source describe these same actions in the same order, a reference to healing the sick should recur at **14, 22, 23 and 27**. The four mentions differ grammatically.

| Station | Wording | Sense | Printed page |
|---|---|---|---|
| 14 | ad sanandum infirmos | for healing the sick | [177](originals/1343391.jpg), top line |
| 22 | sanandis morbis | for healing diseases | [177](originals/1343391.jpg), y 1042–1085 |
| 23 | sanatione ægrotorum | healing of the sick | [177](originals/1343391.jpg), y 1111–1154 |
| 27 | sanat infirmitates | heals ailments | [177](originals/1343391.jpg), y 1511–1552 |

A test for the Latin stem *san-* must **also** include 5, *largitur sanitatem*, “grants health.” Station 6 *impedit operam medentis*, “hinders the work of the healer,” has the opposite practical implication with different wording. See [176](originals/1343390.jpg), y 548–808. At 26 *pro salute captiuorum* could refer to the captives' safety or well-being. No act of healing is named. No active clause in this chapter specifies purging or drinking medicine. *Glutiens* at 23 is a gloss on a name.

**A second test can distinguish an action list from a list of lucky days.** Sailors benefit at 3, 14 and 17 and fare badly at 12, 19 and 27. In the same entry 14, land travel fares badly. Healing thus meets favorable sailing at 14 and adverse sailing at 27. Divorce appears at 15, 21, 23 and 25, intersecting healing only at 23. An alignment chosen on one feature should predict the others without changing start or direction. This later source does not establish that the earlier manuscript used any such list. I used no manuscript text or label analysis in compiling this table. It supplies no reading on its own.

## How to check the table

- [Readings](readings.tsv) records the station names, alternative names, gloss, Latin action clause, English rendering, signed feature selections and uncertainties. The Latin was read from the four scans. It joins broken lines, expands abbreviations including nasal overbars, regularizes spacing, long s and accents, and retains printed u/v spelling. Punctuation is for readability. Square brackets flag tentative expansions or letters. The name at 24 and abbreviation at 20 remain uncertain. A question mark at 5 marks an absent name gloss.
- [Matrix](matrix.tsv) gives 28 rows in printed order. Each feature has `+` where the outcome is supported, `-` where impeded or harmed, and `.` where unmentioned. Favoring discord is positive in the discord column. It says nothing about whether discord was desirable. The general rating `good_day` is `?` throughout. The text does not give one. No medical properties from the chapter above the heading on p. 175 enter these records.
- Feature groupings are editorial. For example, `captives_out` combines ransom at 11, liberation at 13, 16, 18 and 23, and escape at 22. The wording at 12 concerns improvement, at 19 ruin, at 26 welfare. The `prison` column covers fortifying, prolonging or destroying imprisonment or prisons. Generic travel, land, sea, travel companions and return stay separate. Check the Latin before using any broader grouping.
- The chapter begins on [175](originals/1343389.jpg), y 1190–1553. The rule on [176](originals/1343390.jpg), y 875–1100, places seven beginnings per quarter, distributed 3, 2 and 2 through its three signs. The first stations of the quarters begin at Aries, Cancer, Libra and Capricorn. The printed second station has *uigesimasecunda* for the seconds, despite the approximate 26 seconds in the general rule. I have left the printed values alone.
- `page_bands` uses printed page and vertical range. The matrix gives matching `page`, `pdf_page`, `local`, `online` and `xyxy` columns, separated by a vertical bar when an entry crosses pages. Coordinates are left, top, right, bottom from the upper left of the 1400-pixel-wide JPEGs. Bands include adjacent words on the same line. At 28 the word *itinerantes* crosses onto [178](originals/1343392.jpg), y 160–250. The [render of PDF page 199](pdf-199.png) confirms the continuation.
- Run `python3 analysis/translation/stations-b/build.py --check` from the project root for the offline hashes, manifest mapping, row count, selected action sets and reproducibility checks. Omitting `--check` regenerates the matrix and source register from the readings. Neither command changes the originals.

## Sources

Heinrich Cornelius Agrippa von Nettesheim, [Köln] [Soter] [1533], VD16 ZV 269, Stiftung der Werke von C.G.Jung, Zürich, via e-rara. [Catalog record](https://doi.org/10.3931/e-rara-4309) and [offline manifest](originals/manifest.json) with [original manifest](https://www.e-rara.ch/i3f/v20/1343192/manifest). The [complete offline book](originals/agrippa.pdf) is the [394-page PDF](https://www.e-rara.ch/download/pdf/1343192.pdf). [Source register](sources.tsv) includes acquisition dates and SHA-256 hashes. The local binary files follow the repository's existing ignore rules.

| Print | PDF | Image | Original |
|---|---|---|---|
| CLXXV | 196 | [1343389](originals/1343389.jpg) | [e-rara](https://www.e-rara.ch/i3f/v20/1343389/full/1400,/0/default.jpg) |
| CLXXVI | 197 | [1343390](originals/1343390.jpg) | [e-rara](https://www.e-rara.ch/i3f/v20/1343390/full/1400,/0/default.jpg) |
| CLXXVII | 198 | [1343391](originals/1343391.jpg) | [e-rara](https://www.e-rara.ch/i3f/v20/1343391/full/1400,/0/default.jpg) |
| CLXXVIII | 199 | [1343392](originals/1343392.jpg) | [e-rara](https://www.e-rara.ch/i3f/v20/1343392/full/1400,/0/default.jpg) |

The lead was [Bouchard's local image register](../../bouchard-overlap/originals/research/2026-11-17-f69v-mansions/agrippa_sources.json) ([GitHub original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-17-f69v-mansions/agrippa_sources.json)). Its three hashes agree with the archived images for 175–177. The additional image for 178 comes from the same manifest.
