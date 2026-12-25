# Does each large plant page have a combination of its own?

25 December 2026 · [All 129 panels with ink numbers and boxes](pages.tsv) · [Photographic readings](readers.md) · [H6, H7 and L3](../../../HYPOTHESES.md#ranked-assumptions)

**Yes, if a sequence can cross a space.** Every panel has at least one sequence of seven consecutive positions that I could find only on that panel in the searchable manuscript. If we want a possible single word, the answer depends on how we handle gaps.

| What counts as a distinctive combination? | Panels out of 129 |
|---|---:|
| Seven consecutive positions, allowing spaces | 129 |
| A complete indexed group that never occurs as a complete group elsewhere | 128 |
| A complete group whose sequence also never occurs inside or across other groups elsewhere | 123 |
| An exclusive whole group with clear gaps or segment edges on both sides here, counting even doubtful divisions elsewhere as rival whole groups | 109 |
| The same exclusive whole group at least twice here | 5 |

The last two rows each start from the 128. [Across the 129 panels](summary.tsv), the median is **eight** distinct groups confined to one panel as whole groups. Just two panels have exactly one. [Among plants alone](summary.tsv) the median is 13. The [earlier study](../shared/README.md) found shared groups on every panel. The same account can contain common and distinctive writing.

## The short inscription on f65r

![Short inscription below the lowest leaf on the left](f65r.png)

[Local scan 117](../../../images/117_65r_1006190.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006190) · [Counts](probes.tsv) · [Separate observations](readers.md#f65r)

This is the exception for whole groups. In the book the first four positions appear as a group on **23** plant panels and the next three on **32**, including this one. Together they occur only here, ink 117001001–007, x409–625 y2512–2594. The visible gap is roughly 15 px, against about 46 px before the third cluster. The book boxes leave 11 and 43 px. A leaf obscures the last shape of the third cluster at 117001011. It cannot be used to insist that no distinctive word exists here.

Two independent readers see an extra short slant near x483–496. Inserting that slant in the query leaves no other complete eight-position match. The alternative first group alone has one complete counterpart outside the large plants. The seven positions count the current assignments. The [earlier spacing review](../../reading-book/evidence/unused16/README.md) already left joining the two groups open.

## One group or two?

![First row on f10v, with the tall shaft near the middle](f10v.png)

[Local f10v](../../../images/022_10v_1006095.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006095) · 22001005–012, x1325–1664 y463–617. This is the only exclusive complete group among the 56 eligible runs on f10v. A raised curl sits over two cups, followed by another cup and a ring. The high arm of the next shaft reaches back over a gap of about 40 px at the height of the low writing. Two cups share a bar to its right, then two more precede a descending curl. The [reader](readers.md#f10v) would leave the internal division open.

![Same broad sequence on f105r, with room before the shaft](f105r.png)

[Local f105r](../../../images/187_105r_1006258.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006258) · 187025030–037, x1749–2081 y1965–2112. The book divides the same eight broad forms after the ring, three and five. The arm is longer and turns farther down on the left. The two shafts have [different recorded variants](../../parallel/README.md#short-group-names). This is a reason to compare the writing across the space, with no assurance of an identical word.

**The other panel with just one exclusive group** is [f38v](../../../images/076_38v_1006149.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006149)). [At the left of the red stem](f38v.png), 76003019–024, x1733–1965 y2374–2466, look for the two loops with diagonal tails after a barred pair and a ring. I found no second occurrence even ignoring spaces. The gap before the group remains uncertain.

In total [537 of 1,247](embedded.tsv) exclusive groups have a counterpart when other divisions are allowed. This leaves 123 panels with at least one surviving candidate. The exceptions are f6r, f10v, f29v, f56v, f65r and f94r. See the last column of [the panel table](pages.tsv).

## Where to look

[On f1v](../../../images/004_1v_1006077.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006077)), the [first group](f1v.png) at ink 754–757, x590–738 y1804–1945, begins with two tall shafts followed by a faint low bar. Its four positions occur only here. So do eight other groups on this panel under the whole-group rule. The first indexed group is exclusive to its panel in **52 of 108** readable openings. The other 21 openings are unresolved and stayed out of this comparison.

[Comparing openings on the same panel](openings.tsv) gives 44 exclusive first groups against 17 at the next physical row in 93 pairs. Taking the next proposed entry instead gives 33 against 12 in 68 pairs. The relative length matters.

| First group compared with the next entry's first group | Pairs | First exclusive | Later exclusive |
|---|---:|---:|---:|
| Longer | 32 | 22 | 3 |
| Equal | 15 | 4 | 3 |
| Shorter | 21 | 7 | 6 |

The first later row with a group of the same length gives 29 against 15 in 75 pairs. Such rows include continuations. [Entry openings already differ from continuations](../../reading-book/evidence/README.md#where-does-a-sentence-end). The 15 equal-length entry pairs leave too little to pick a reliable name position. These comparisons overlap and were exploratory.

[Only six exclusive groups recur on their own panels](repeats.tsv), two on f3r and one each on f19r, f34v, f49v and f66v. Only the f66v pair has clear boundaries at both occurrences. [The photographs](readers.md#f66v) call that match into question. I see an extra open cup on row 4 after the shafts. The working book gives both passages a ring here.

**What this lets us read.** We can pick out candidate passages. The same test also finds long combinations made from common groups. A part, a preparation or an unusual spelling could be just as distinctive. To test a name, keep combinations distinctive among the large plants even if they occur elsewhere, then ask whether they predict the right plant among independently matched drawings. Filtering for absolute uniqueness throughout the book would discard the very second use needed to test that. The [previous caption comparison](../../translation/labels/README.md#L20) and [prior studies including Bouchard](../../plant-precedents/README.md) tested transfer. No plant name follows from this count.

## Reproduction and limits

Run `python3 -B analysis/rescan/distinct/count.py` from the root. [Code](count.py) · [Input checksums](inputs.tsv) · [Photograph ledger](photos.tsv). The [register](../../herbal-index/voynich.tsv) has 134 drawings on 129 panels, five with two drawings. As in the [panel audit](../../root-to-page/audit/report.md#full-plants-and-repeated-edges), count each panel once. Keep both plant panels on scan 164 apart from the ingredient panel and separate the three on 170.

The [visual book inventory](../../parallel/inventory.cjs) supplies the order, assignments and panel positions via the [existing projection](../shared/inventory.cjs). Check against [current locations](../../dictionary/10-review/visual/symbols/current/locations.tsv) and [runs](../../dictionary/10-review/visual/symbols/current/words.tsv). Each join counts once, parts separately. G13 stays whole with its slant count. The family rule pools tip, arm, return and contact variants. Pooling slants too or retaining all those details still gives 128 panels with an exclusive group. An independent recount using pooled slants agreed on 1,219 groups, 128 panels and five panels with repeats. It uses the same book.

Of 37,258 comparable groups in the book, 10,740 are on plant panels. Requiring at least two positions leaves 35,812 and 10,329 respectively. Do not equate doubtful ink with a matching sign. Firm edges here require clear, start or end flags without modifiers. Use the actual first run even if unreadable. For later openings take the first run in the next physical row, the first later row matching length or length and initial, or the first row after a recorded [entry end](../../reading-book/layout/anchors.tsv) on the same panel. Drop a pair if the selected opening cannot be compared.

[Fixed lengths two through seven](windows.tsv) use consecutive positions within comparable runs, including singletons. Stop at a rejected run, panel or segment edge, or forward box gap over 150 px. Seven is the first length covering all panels against the book in this search. It has no assumed linguistic value. For the seven-position examples in [pages.tsv](pages.tsv) and the [embedded check](embedded.tsv), also allow rivals made from assigned, non-tentative positions in incomplete runs, stopping at unknowns. Some [apparent matches change](extra-matches.tsv). Every panel still supplies a seven-position example. Open ink, lost leaves and alternative divisions prevent an assertion about all original writing.

The examples give ordered ink numbers with split part suffixes and original pixel boxes. The whole-group example favours firm edges. The seven-position example can be different. All details are unmarked extracts of the ordinary colour scans. Earlier retrieval dates left unknown in the [existing ledger](../shared/sources.tsv) remain unknown. The two restored originals match the [Yale index](../../../index.csv). No book assignment was changed.

To reproduce the photo details from the [local originals](photos.tsv), run these commands from the repository root.

```sh
d=analysis/rescan/distinct
vips crop images/004_1v_1006077.tif "$d/f1v.png" 390 1760 560 300
vips crop images/022_10v_1006095.tif "$d/f10v.png" 1120 365 750 355
vips crop images/076_38v_1006149.tif "$d/f38v.png" 1450 2230 750 355
vips crop images/117_65r_1006190.tif "$d/f65r.png" 340 2400 560 280
vips crop images/120_66v_1006193.tif "$d/f66v-4.png" 1725 575 560 250
vips crop images/120_66v_1006193.tif "$d/f66v-8.png" 1850 860 560 250
vips crop images/120_66v_1006193.tif "$d/f66v-12.png" 1120 1170 560 250
vips crop images/187_105r_1006258.tif "$d/f105r.png" 1540 1900 750 355
```
