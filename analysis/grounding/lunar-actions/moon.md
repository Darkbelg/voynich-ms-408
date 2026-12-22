# Can either crescent on f68r give us a word for the Moon?

## Choice before counting wheel hits

The [earlier visual study](../../sky/moon-faces/README.md) locates two faces with a crescent on the left on [f68r](../../../images/123_68r_1006196.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006196)). The other two have repeated tufts or rays. On the left panel the crescent is below, on the middle panel above. The opposed positions give a useful control against taking whichever face is at the top. They are two drawings on one sheet. Neither carries a known name.

I took all the writing within the four rims. The [visual register](../../parallel/index.html#123/0/123040001) gives segments 38–42 around (1205,2650), 49–54 around (3550,935), 7–9 within the upper tufted head at (1235,775), 79–85 within the lower one at (3505,2570). Coordinates are Yale pixels from upper left. I inspected the four faces and the register before counting across the wheels. Prior studies of these pages exist, so this is a targeted comparison.

No complete indexed run is common to both crescents. Keep their longest shared uninterrupted fragment within a run, **G87 G3 G57**. Check exact complete runs, beginnings, anywhere within a run, and the two full source strings separately. A specific lunar marker should favour crescents over tufts. A repeated condition for the Moon in different signs should recur in equivalent writing bands across signs. Count both ram and both bull panels separately and collapse duplicates for sign coverage. Compare other openings of the same length and unrelated star labels. Check all three groups visually wherever the crescent comparison succeeds or meets a tufted control. Keep the uncertain neighbouring ink open.

## What the ink allows

**I would leave “Moon” unassigned.** The opening is a useful way to find parallels, especially on the two bull wheels and Gemini. It does not isolate a name or a condition.

| Face | Indexed run in reading orientation | What to inspect on [scan 123](../../../images/123_68r_1006196.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006196)) |
|---|---|---|
| Left panel, lower crescent | [12304001](../../parallel/index.html#123/0/123040001) ▲ ■ ✦ ◈ ★ ✦ | x1108–1263 y2425–2498, turn 351° counterclockwise. Small low oval, two uprights rising to the rim, low angular loop. A high bent stroke follows almost immediately, then two lobes and a low slant. The rim complicates the top of the uprights. |
| Middle panel, upper crescent | [12305201](../../parallel/index.html#123/0/123052001) ▲ ■ ✦ ● ◈ ✦ | x3631–3727 y936–1073, turn 119°. A low oval, uprights with a dark return at upper right, then an angular loop. There is a short pale curve before the high bend. Its independence is unclear. I see no comparable stacked lobes here. |
| Middle panel, lower blue tufts | [12308502](../../parallel/index.html#123/0/123085003) ▲ ■ ✦ ? | x3272–3357 y2560–2684, turn 257°. Small sloping enclosure and two high joined strokes. A heavy patch runs into low marks on the right. I would keep the proposed third part doubtful here. Both surrounding divisions are uncertain too. |

The two crescent inscriptions agree broadly at the start and differ internally. Both end with G57. The register gives the opening in 2 of 13 runs within the crescent rims and 1 of 13 within the other rims, counting the disputed match. The [earlier two readers' agreed lone-star locations](../results/captions.tsv) give zero in 46, even internally, although 17 start G87 G3. These are 38 on this same scan and eight on the reverse. Star labels may follow different conventions. A term for a celestial body other than a star, a calendar expression and an ordinary construction shared by both kinds of faces are all possible.

## Testing the twelve wheels

I used the [earlier inventory of continuous bands](../centres/rings.tsv) and the [visual book's component display](../display.cjs). All 998 runs enter the broad count. Unknowns block a match at that position, and doubtful gaps are accepted as divisions. The calculations concern indexed components. Some components share one ink identifier. Neither the identifiers nor their subdivisions establish letters.

| Matching rule | Runs | Wheels | Distinct signs |
|---|---:|---:|---:|
| Either six-part source as a whole run | 0 | 0 | 0 |
| G87 G3 G57 alone | 1 | 1 | 1 |
| At start | 59 | 11 | 9 |
| At start, requiring three distinct ink identifiers and no cut through the third | 42 | 10 | 9 |
| Same plus both edges firm and all parts known | 10 | 6 | 5 |
| Anywhere within one run | 73 | 12 | 10 |

The only standalone match has a doubtful right edge. Turn [f72v1, x1980 y2874](../../parallel/index.html#132/0/132008009) 168° counterclockwise. A high curling stroke closely follows the small low form ([scan 132](../../../images/132_72v_part_1006205.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006205)). There is little reason to isolate the three there.

The strongest positive result is broad coverage, particularly in the second band from outside, 27 beginnings on nine wheels covering eight signs. The outermost has 20 across six signs. The innermost surviving band has 11 across six signs. These categories overlap on a two-band wheel. **G87 G3 G57 ranks second among 173 different resolved three-part beginnings.** Five other beginnings reach at least nine signs. The most common, G87 G3 G296, reaches all ten in 193 runs. Of the 59 candidate beginnings, 38 are on just one spread, [scan 130](../../../images/130_71v_and_72r_1006203.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006203)), which contributes 354 of the 998 runs.

Look at [f71v, x2063 y2095](../../parallel/index.html#130/0/130004005) and [x1951 y2179](../../parallel/index.html#130/0/130004009). Two adjacent groups share the opening and end differently. That suits a recurring stem or construction. In the [earlier bull comparison](../bull-test/slot_test.md), the apparent overlap with group A is weaker. At [x1672 y1325](../../parallel/index.html#130/0/130033001) the third part and the remaining three parts of A all belong to **130033003**. The crescent examples have separate identifiers there. Treating the first part of that complex as an independent word ending would decide a disputed division in advance.

A [historical example in Harley 5402, f11r, §54](https://ptolemaeus.badw.de/ms/60/106/text/1#I.54) ([offline text](../../sky/aldebaran-medieval/calendar/originals/harley-text.html#I.54), [line locations and photographs](../bull-test/historical/README.md), [register](../bull-test/historical/sources.csv)) uses the Moon in Taurus for planting and for a medical warning. It also leaves the Moon implicit in some entries. Even a secure lunar reading would need an independently readable action or quantity to specify its use. A stronger test would predict a contrast between crescent and rayed bodies on another sheet and a repeating position beside separately identified sign names. Neither follows here. This comparison supplies no translated word or date.

Run `python3 moon.py` in this directory with Node available. [moon.tsv](moon.tsv) records all four face interiors, all 46 star controls and every positive wheel location with gaps and ink identifiers. [Yale archive register and checksums](../../../index.csv) · [Earlier image study and source history](../../sky/moon-faces/README.md). No new external sources.
