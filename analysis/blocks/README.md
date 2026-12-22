# Where does a passage start in MS 408?

[Compare the ink and the signs](index.html) · [Inspect the stars in order](index.html#stars) · [See the readable manuscripts](index.html#history) · [Return to the visual book](../parallel/index.html#200)

**My working reading is a series of short entries on the late starred pages.** A margin star usually points to the start of a passage. The strongest written clue we tested was △ G7, a high returning bar with a long shaft. It often appears where writing resumes across the page, including in an illustrated section without the same star column. The shape also occurs well inside lines. I would mark proposed passage boundaries separately and keep the sign in the text. There is no established word, sentence boundary, subject or translation here.

At [f113v, line 7](../parallel/index.html?lines#200/0/200007001/1) the previous line stops at x1350. Writing resumes beside a red-centred star at x411, around y596, and reaches x2428. Compare [f113r, line 25](../parallel/index.html?lines#199/0/199025001/1) near x237 y1623, where writing widens from a right edge of x1194 to x2198 and a similar tall form has no star. Full pages are [f113v offline](../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271) and [f113r offline](../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270). Coordinates refer to the original colour images, from the top left. Row numbers count indexed body lines. An ink number may have a different line component.

## What we tested against medieval writing

These are deliberately selected examples of readable writing. Their layouts suggest tests. They cannot establish the language or genre of MS 408. The readers knew the comparison books or their genres. Their notes separate visual observations from checks against the existing readings.

| Model | Check in a readable witness | Prediction for MS 408 |
|---|---|---|
| A changing heading followed by a fixed instruction | In Heidelberg Cpg 5 f17r the six month names change. *In dem monat soltu* (“In this month you should …”) begins 6/6 first lines and 0/54 later lines. [Local](../medieval-reference/cases/german/originals/17r.jpg) · [Heidelberg](https://digi.ub.uni-heidelberg.de/diglitData/image/cpg5/4/17r.jpg) | Several signs should recur after allowing for the decorated initial or a short changing heading. |
| A lunar sequence | In Heidelberg Cpg 644 ff. 9r–10r a reader found *An dem* at 20/22 headed openings. Day two delays it. Days 25–29 share a line and day 30 lacks a separate heading. [Notes, scans and originals](readers/calendar.md) | Check for a repeated frame displaced from the edge. Counting heads alone cannot recover the cycle or distinguish a reproductive application from other medical astrology. |
| Separate preparations | Cambridge Add. 9309 f4r lines 4–19 has two headings followed by *Take*. A likely third instruction starts with *Anoþ(er) take* inside line 12. On f4v the large T can begin *Ther*. [Local f4r](../medieval-reference/cases/english/originals/4r-large.jpg) · [Cambridge](https://images.lib.cam.ac.uk/iiif/MS-ADD-09309-000-00009.jp2/full/!1800,5400/0/default.jpg) · [Local catalogue](../medieval-reference/cases/english/originals/catalogue.html) · [Catalogue](https://medieval.lib.cam.ac.uk/catalogue/University%20Library/MS-ADD-09309) | A recurring initial may have several continuations. A new instruction may begin inside an entry. |
| Repeated fields or connected prose | Four selected field names in the Vienna *Tacuinum* begin a line only twice in the first 16 cases and twice in 14 later matches. In a French witness the same phrase can cross the physical edge or fit on a line. [Scans and originals](readers/reference.md) | Test the same sequence on both sides of a break and inside uninterrupted lines before calling it a boundary. |

[Calendar and lunary](readers/calendar.md) · [English and Occitan preparations](readers/remedies.md) · [Latin and French controls](readers/reference.md) · [Earlier work, including Bouchard](readers/prior.md). The earlier reports already discuss stars, alternation and possible breaks without stars. Agreement between editorial paragraph starts and stars can follow from the editor seeing the same marks. We used the project's visual index and ordinary Yale colour photographs throughout. No EVA spaces, labels or paragraph decisions enter the tests.

## Stage 1. Find candidate blocks before looking for words

I selected continuous ranges and excluded the motivating f114v and f115r. The [plan](design/plan.md) predates the choice of sign sequences. Some preliminary margin counts and a warning about unmarked writing on f116r were already known. Twelve faces, f103r–108v, supplied 171 stars and 160 eligible star rows. The [development record](design/development.md) and [selections](design/choices.json) fix the candidates before joining text to margins on the nine test faces, f111r–114r and f115v–116r. These are six physical leaves. These pages were held out for these predictions only. Other project work had already seen the images.

- Eight independent reader assignments, two per range, used x0–840 strips of the colour scans. The right edge of the preceding line was hidden. Both readers could see the beginnings of many rows. [Raw records](readers/) preserve their readings and notes. All readers were AI agents using the same model family. Their agreement measures repeatability on the same ink.
- For each pair of certain centres at most 35 px apart we used the mean location. Match a star to the nearest regular row within 55 px, taking the median height coordinate of signs 2–6 at the left. Ignore first-sign identity and previous line length. See [centres and runner-up rows](tests/stars.tsv). Seven first lines, one ineligible transition and one unassigned centre account for the difference between 128 stars and 119 eligible star rows.
- A comparison row has no assigned star. It may still start a block. The test excluded page openings and transitions involving a row beginning more than 300 px to the right of that page's median start. The existing [row map](../parallel/lines/map.js) orders the ink. Old run identifiers tell us which ink to gather. We flatten the runs within each row and ignore their spaces. A displayed sign is a unit of indexing only. [All rows](tests/lines.tsv) retain ink numbers, variants and unknowns. Uncertain and feature-only guides block a match. They remain in the row denominators.
- On the first test, a short line ends at least 15% of the typical writing width early. The reference edges are the median left start and the 90th percentile right end on each face. A tall initial is at least 1.6 times the median guide height of the next five shapes. These are choices for measurement.

| Feature on the nine test faces | Star assigned | Other rows |
|---|---:|---:|
| Short previous line | 62/119 | 37/303 |
| Tall initial | 94/119 | 186/303 |
| Both | 52/119 | 26/303 |
| Either | 104/119 | 197/303 |
| Initial △ G7 | 47/119 | 17/303 |
| Initial △ G7, among tall initials alone | 45/94 | 17/186 |
| First three △ ◆ ● | 9/119 | 2/303 |
| ◆ ● at positions 2–3, allowing any initial | 19/119 | 42/303 |
| ◆ ● ▲ starting at position 2 | 8/119 | 14/303 |
| ■ ● ● starting at position 3 | 1/119 | 7/303 |
| ▲ ■ ● anywhere in positions 2–12 | 22/119 | 41/303 |
| Previous line ends ▼ ▼ ▷ | 10/119 | 9/303 |
| Previous end ▼ ▷ followed by △ ▲ | 3/119 | 3/303 |

[Full scores](tests/results.tsv) · [By face](tests/pages.tsv) · [Different alignments](tests/sensitivity.tsv) · [Shifted rows](tests/offsets.tsv) · [After short and other rows](tests/strata.tsv)

**The position matters.** Among 99 short lines with comparable neighbours, the next row had a star 62 times. The short line itself had one 17 times, the row before it 17 times and the row after the predicted start 13 times. This favours entry starts over a margin reference to an arbitrary nearby row. The strongest failure comes from [f112r offline](../../images/197_112r_1006268.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006268). Compare x1000–2260 above and below y1510. A change of column width produces 20 of the 37 apparent false alarms. Here the contrast reverses to 4/11 against 20/33. The following local test addresses that problem.

**G7 helps find possible beginnings.** Both first-sign selection rules chose it on the twelve earlier faces (61/160 against 23/385). On the nine test faces 47 of the 64 eligible rows beginning with it were star-aligned, but it missed 72 of 119 star rows. The direction holds on all six leaves when pooling the two sides where available. On f111v alone it reverses to 2/19 versus 4/31. Restricting the test to ff. 111–113, which share no leaf with the two pilot faces, gives 36/87 versus 11/200. Shifting every star up 15 pixels gives 37/118 versus 27/304. Excluding close calls between two lines gives 41/99 versus 14/283.

The association with the star itself is uncertain. After a short line, development rows show nearly identical G7 rates with and without a star (55/101 and 16/30). The later rows give 40/62 and 12/37. See the [ambiguous alignment on f111v](index.html#pair/5), x424–1024 y1450–1820, [offline](../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267). The centre at y1658.5 is closer to the low writing of row 28. Row 29 has a high opening after a much shorter row. Reassigning it would improve the G7 prediction. I kept the original score.

Three additional readers inspected six whole pages. They proposed unstarred breaks on f113r row 25 and [f116r row 31](index.html#pair/6) near x270 y2031, [offline](../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276). Of 60 clear eligible starts, 49 aligned with stars and 42 began with G7. The readers saw both the initials and line endings, so this cannot independently confirm either predictor. Use [the certain subset](tests/certain.tsv) excluding 27 uncertain cases. The preliminary whole_page rows in the sensitivity table put those among the controls.

**The proposed fixed expressions fail.** The rule required a hit in at least half the assigned starts, twice the comparison rate and hits on at least three leaves. Every nominated sequence failed. The transition ▼ ▷ | △ ▲ hits on only one leaf and [also occurs inside](tests/internal.tsv) f112v row 32 at position 41 and f113r row 39 at position 33. Counting the components of a single G13 as one indexed outline with its slant count changes the nominated ending to ● ★ ✚ (14/119 versus 17/303) and the transition to ● ✚ | △ ▲ (1/119 versus 0/303). The choice of counting unit matters. The result still leaves room for several formulae, spelling variation, headings of different lengths and smaller units inside a block. We cannot identify a sentence ending from this test.

## Do star colours distinguish the entries?

[Inspect the colour strips](index.html#stars) · [Per face](tests/colours.tsv) · [Switch counts](tests/switches.tsv) · [Blinded ratings](tests/blind.tsv)

On the later nine faces all **119/119 neighbouring pairs** switch between red and pale centres. The equality between 119 pairs and 119 eligible row assignments is accidental. The colour test has 128 stars minus nine first stars. A random order preserving each page's counts would average 63.8 switches. Two fresh readers received [shuffled cutouts](design/blind.md) mixed with 32 earlier examples. Both agreed with the original colour on all 128 later centres. Earlier pages have 141 switches and 14 repeats in 155 clear pairs. Four pairs touching a disputed colour were set aside. The second and third stars on f103r are both pale. The last on f113v and the first on f114r are both red. The count resets at page boundaries.

My first hypothesis is a visual aid for keeping one's place. Alternating types of content or a decorative convention would also give this order. The median distance to the next assigned star is three rows for both colours (58 red, 60 pale). Colour alone gives no basis to assign two topics or a calendar.

## Stage 2. Try to make the clue fail away from the stars

For this [follow-up](design/transfer.md) I used the 20 consecutive illustrated faces f75r–84v, then a [further check](design/challenge.md) on body writing from f1r–57r. The inputs were outside the star study. The signs and row map still come from the same visual book. The two sides of a leaf, successive rows and signs within a row are dependent observations.

I call a row **wider** if its right edge passes the previous right edge by at least 15% of its own span. Require a span of at least 900 px for the second row, left edges within 120 px and vertical separation at the left of 35–110 px. For example, f76r line 30 reaches x2307 from x315 after the previous row stopped at x1286. It opens △ ▲ □. So does row 35, but their following signs differ. [Compare the two](index.html#pair/2) · [Local f76r](../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210)

| Section | Wider rows opening △ | Other rows opening △ | Wider rows opening ■ G3 | Other rows opening ■ G3 |
|---|---:|---:|---:|---:|
| f75r–84v | 24/39 | 18/613 | 5/39 | 37/613 |
| f1r–57r | 9/65 | 8/839 | 22/65 | 66/839 |
| Same nine test faces, retrospective | 50/80 | 13/314 | 18/80 | 16/314 |

[Rows with coordinates](tests/all-rows.tsv) · [All comparisons](tests/replication.tsv) · [First transfer](tests/transfer.tsv) · [Local width against stars](tests/local-stars.tsv)

- On f75r–84v the direction holds on nine of ten leaves with both kinds of row. Matching the estimated room above the first 100 px within 15 px on the same page gives **15/28 versus 2/28**. Requiring both rows at least 900 px long with no gap over 150 px gives **19/30 versus 18/595**. Requiring instead a long predecessor and control endpoints within 10% gives 19/30 versus 13/534. The longer △ ◆ ● occurs at just 3/39 versus 7/613.
- On the early pages there are six leaves with hits among 37 leaves contributing both types. The more demanding checks fall short of the four-leaf criterion. After matching, 5/54 versus 0/54 comes from just three leaves. Without large interruptions, 2/20 versus 5/549 rests on two. G3 performs better here by count, including 17/54 versus 4/54 after matching. Compare the [two shafts and one shaft on f46r](index.html#pair/4), lines 6 and 11. [Local](../../images/091_46r_1006164.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006164)
- The return to the starred pages uses a different subset of 394 eligible transitions. Of those with an assigned star 59/112 widen, versus 21/282 others. The test helped diagnose the page width problem after we saw it. It adds no new leaves.
- A [counterexample on f75r](index.html#pair/3), x381 y2308, ink 135072001, has △ despite the previous row ending only three pixels earlier. [Local](../../images/135_75r_1006208.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006208). Conversely f76v line 10 widens and starts with G6, ink 138016001. [Local](../../images/138_76v_1006211.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006211)
- Two readers received 20 shuffled beginnings, the first five examples of each combination of wider/ordinary and G7/other. Both described a shaft and two horizontals on the ten G7 examples and also on the G6 example. They noted ambiguous contacts and one cropped return. This balanced inspection tests the recognisability of a feature. It cannot estimate its prevalence. [Reader one](readers/inkshape.md) · [Reader two](readers/inkshape2.md) · [Key](tests/inspection.tsv) · [Window 10](look/10-start.png)

### Could G7 just use the available space?

That is the strongest alternative to a distinct opening convention. On f75r–84v, 20 of the 24 initial G7s on wider rows are at least three times as wide as the median of the next five guides. Seventeen exceed the widest opening of any other group. The [critic](readers/critic.md) found no closely size-matched alternative for those examples. Ordinary letters could be enlarged where room permits or decorated across the line. An illustration can also shorten a row without ending an entry. [Widths](tests/width.tsv) · [Matched starts](tests/pairs.tsv)

G7 also occurs at positions 7–30 on 15/39 wider rows against 21/523 other rows of sufficient length on f75r–84v. Even removing every initial G7 leaves 6/15 versus 21/507. The corresponding whole samples are 18/44 versus 19/502 early and 26/80 versus 6/300 late. [Counts by row](tests/interior.tsv)

For an [exploratory check](design/overhead.md) I compared interior positions beneath writing at similar x and with similar estimated room above them on the same page. This is a count of **positions**, with many sharing a row. On f75r–84v there were 8 G7s in 597 matched positions on wider rows versus 1 in 597 comparison positions. The eight hits came from six rows on five leaves. Counts were 9 versus 1 among 1,368 pairs late and 5 versus 2 among 466 pairs early. Removing large gaps leaves only one contributing early leaf with hits on wider rows. The direction survives matching in the two later sections but the counts are small and the controls depend on bounding boxes. See [position scores](tests/overhead.tsv), [pairs](tests/overhead-pairs.tsv) and [all positions](tests/overhead-positions.tsv).

See [f76r rows 42 and 45](index.html#pair/7), [local](../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210). At x1353 y2660 the high form is the 26th indexed sign, ink 137042023. Writing lies above it. A descending stroke meets the left side, making the extent of the outline doubtful. At x1304 y2872 a small loop occupies the matched position, ink 137045023. This example was selected from the matches after scoring. It explains why I favour a property of the opening **row** over a rule that identifies each G7 with punctuation.

## What this lets us try to read

Use a star, the previous line's extent and the opening shape as **separate observations**. Preserve both possible starts where the star lies between rows. Keep parallel passages available as whole blocks before estimating words. A useful next test would hide the whole first row and predict the *order* of repeated groups farther into an entry on other leaves. A series of instructions should be distinguishable from ordinary wraps if several groups recur in the same relative order despite different line lengths. A date interpretation would need an independently recognisable sequence linked to changing entries. For a gestation claim it would also have to predict a second event or interval specific to conception or delivery. Nothing in these tests supplies that evidence.

I would change my assessment if the initial pattern disappeared in comparisons matched for decoration and available space, or if a longer recurrent expression predicted a particular illustrated situation away from these layouts. No new words, paragraph labels or punctuation were inserted in the visual transcription.

## Reproduction and sources

The [Yale ledger](sources.tsv) gives 154 ordinary colour originals, coordinates by scan in the tables, institution, original download URLs, local paths, retrieval information and SHA-256. It includes both excluded pilot faces for provenance. The existing medieval archives have their own ledgers for [German](../medieval-reference/cases/german/sources.tsv), [lunary](../medieval-reference/cases/paired/sources.tsv), [English](../medieval-reference/cases/english/sources.tsv), [Occitan](../medieval-reference/cases/occitan/sources.tsv), [Latin](../medieval-reference/cases/latin/sources.tsv) and [French](../medieval-reference/cases/french/sources.tsv). The [book](../parallel/README.md) provides the display plates and guides. The comparison gallery uses these colour JPEGs at the original scale. Use the linked TIFFs for a close judgement.

From this directory, with the local archives, Python 3, Node, vips and Chrome installed, run the following. The scripts use the saved independent observations. They do not regenerate reader judgements.

```sh
bash design/margins.sh
python3 study.py
python3 score.py
python3 blind.py
python3 transfer.py
python3 windows.py
python3 challenge.py
python3 after.py
python3 overhead.py
python3 gallery.py
sh details.sh
python3 verify.py
sha256sum --quiet -c design/*.sha256
awk -F '\t' 'NR>1 {print $8"  "$4}' sources.tsv | sha256sum --quiet -c -
```

The design checksums preserve inputs and decisions between stages. The audit found the original window search could admit a two-sign suffix on short rows. I retained the locked run and independently enumerated full triples in [after.py](after.py). Both nominated sequences and every row classification agree. The stricter counts excluding uncertain whole-page decisions are also there. I reran the analysis and compared every output table and gallery data file, checked all 154 original hashes, and verified the ink identifiers and rectangles of all 702 displayed positions against the book in Chrome.
