# Which way to compare a short group

[Dictionary entries](entries.tsv) · [Inspection sites](sites.tsv) · [Study method](../method.md) · [Reservation](../reservation.md)

The position of a paired height or a free oval often recovers the view chosen by earlier readers. Use it to compare short groups across the foldout and root drawings, with both half turns available. **The rule would reverse two groups on either side of a correctly aligned one on the same row of f99v.** It does not establish a starting sign, reading direction, name or translation.

## What was tested

The [rule](lock.md) was written after the wheel study. Its [digest](lock.sha256) matches the saved text. A digest alone cannot establish timing. The [selection script](make.py) took all 129 inspected boxes satisfying the size, run and angle criteria in the old concordance. Width 120–425 and height 55–210 refer to the prepared views. At least three runs and a known angle were required. Only scan 158 had the additional restriction of an angle strictly between 45° and 315° counterclockwise. Rings and earlier unresolved boxes were outside this test. Earlier box choices already affect the endpoints and midpoint. The revised maps played no part in scoring.

[Reader A](a.tsv) and [reader B](b.tsv) separately assessed nine shuffled sheets under [the same instructions](read.md). They saw the displayed crops without the key or forecast. See sheets [1](view1.png), [2](view2.png), [3](view3.png), [4](view4.png), [5](view5.png), [6](view6.png), [7](view7.png), [8](view8.png) and [9](view9.png). The [key](key.csv) records the earlier angle and the random additional half turn, seeded with 408133. The present check of the ink followed scoring and knew the outcomes. It supplies context and leaves both readings intact.

* **P** uses the half containing the centre of a close pair of tall bent or looped shafts.
* **O** uses the end with a small free closed oval lacking stem or tail.
* Both readers must give the same one-sided answer. Displayed left means keep, right means reverse. The combined rule uses P first and O only where P cannot decide. Shared absence, both sides, uncertainty and disagreement yield no decision for that cue.

The readers matched on 113 of 129 P codes and 106 of 129 O codes, including 16 and 31 shared uncertainties respectively. At trial 3 on f99r one reader left P uncertain at a cut and the other placed the pair at displayed left. At trial 14 on f99v both were unsure whether the low round touched the shaft. O was unavailable even though P could decide.

## Results against the earlier view

[Scoring code](score.py) · [Every result](outcomes.csv) · [Scores including both sides of f99](summary.tsv) · [Earlier views of successes and all misses](examples.png)

I checked the combined decisions against both raw files and the key. The 129 outcomes match. Keep and reverse count correct answers on exactly the decided trials in each row. Skips are out of all boxes on that scan.

| Scan | Cue | Correct | Wrong | Keep | Reverse | Skips |
|---|---|---:|---:|---:|---:|---:|
| 158 | P | 22 | 2 | 12 | 12 | 45 |
| 158 | O | 23 | 0 | 16 | 7 | 46 |
| 158 | Combined | 32 | 2 | 22 | 12 | 35 |
| 175 | P | 12 | 2 | 6 | 8 | 17 |
| 175 | O | 6 | 0 | 4 | 2 | 25 |
| 175 | Combined | 12 | 2 | 6 | 8 | 17 |
| 176 | P | 9 | 2 | 9 | 2 | 18 |
| 176 | O | 10 | 1 | 9 | 2 | 18 |
| 176 | Combined | 11 | 3 | 12 | 2 | 15 |
| All | P | 43 | 6 | 27 | 22 | 80 |
| All | O | 39 | 1 | 29 | 11 | 89 |
| All | Combined | 55 | 7 | 40 | 22 | 67 |

The two faces of f99 together gave 23 correct and 5 wrong against keeping 18 and reversing 10, with 32 skipped. On f99v alone keeping won 12 to 11. The three scans come from a foldout and two sides of one leaf. Repeated layouts within each are dependent.

There were 25 shared predictions in the same direction, all correct, two opposite predictions, both lost under P priority, and 22 P-only cases with 18 correct. **All 13 O-only cases were unflipped** (ten on 158 and three on 176). Keeping wins 13 to 12 there. Every successful O reversal also had a decided P. The strong pooled O score leaves the fallback untested on inverted material.

## Inspect the ink

Numbers are trial IDs. The [sites](sites.tsv) give unturned Yale rectangles with exclusive far edges. Descriptions use the earlier page view, approximated by a clockwise quarter turn where needed. These are targeted comparisons selected after scoring. Open the full scans below to check nearby lines and illustrations.

* **f99v, scan 176, x1349–2336, y1643–1798.** Read across the picture for comparison only. In 29 a ring stands left of a narrow loop with a descending line and a small bend. The paired height lies just right of centre. In 45 the ring sits much nearer the pair, with a longer low run on its right. In 32 a narrow loop with a sloping tail intervenes again and little room remains after the pair. All three groups have a left ring and project upwards. Both readers saw the inverted 29 and 32 with the ring at right and pair centre at left. The ring would restore both. These are the only conflicts, flanking 45 in the same band. Changing how much intervening ink or rightmost curl a crop retains can change the shaft side.
* **f99r, scan 175.** Below the first block, 7 has room between its low oval and two high strokes at left. Farther right in 95, low linked strokes and a round precede a pair just past the midpoint. The side rule reverses 95. In 23 below the next block the pair stands at the far right after a pale curl and low barred work. Even a modest shift of the cut would leave this miss.
* **Foldout, scan 158.** In 24 a small round and a close pair sit across the direction of the adjacent rim. In 5 a dark two-lobed form occupies the left end and P alone recovers the view. In 51 a crossed line and round precede a faint pair just right of middle beside another line. In 62 a dark raised pair crosses low bars well to the right of two curls. These are the two foldout misses. In all six P misses across the three scans the projecting ends still rise in the earlier view. Projection itself is a strong rival, especially given how those views were chosen.
* **The lone O error** is 19 on f99v, below the hole. The large open curl on the left and short slants lead to a thin return and a small separate right ring. Compare 128 and 129 near the top edge of the same leaf, each with a left ring and no clear paired height. A round at an end can occur on either side. The stroke touching the round in 100 may belong to a drawn root.

## Earlier exposure and limits

The [first foldout reader](../../01-orientation/notes/h.txt#L97) already cited tall forms when setting the angles. The [second reader](../../01-orientation/second/c.txt#L38) also used stem projection. For 51 the two angles were 267° and 272° counterclockwise, for 62 they were 186° and 187° ([first](../../01-orientation/notes/h.txt#L40), [second](../../01-orientation/second/c.txt#L123)). On f99 the [first reader](../../01-orientation/notes/i.txt#L187) used raised loops, including the [same f99v band](../../01-orientation/notes/i.txt#L227). The [second check](../../01-orientation/second/j.txt#L44) targeted selected sites, vessels and margins. Each f99 box here had an earlier angle of zero. These references can share the cues under test. Agreement with them is a check on comparison across layouts.

I compared the key to the [earlier exposure notes](../../01-orientation/all/scans.csv), [regions](../../01-orientation/all/regions.csv) and [physical repeats](../../01-orientation/all/physical-repeats.csv) and inspected all three TIFFs in overview with detailed checks of the cited groups. Trial 57 at scan 175 (2290,128)–(2455,220) shows the top of a numeral on an underlying leaf, [previously attributed](../../01-orientation/notes/i.txt#L163) to scan 177. Trial 122 just below shows the visible 99. Both abstain. Other flagged slivers on the left of 175 and right of 176 fall outside the selected boxes. The second reader also [flagged the right margin](../../01-orientation/second/j.txt#L54). No neighbouring scans were opened to confirm those attributions.

Of 12 pairs of intersecting target rectangles, just 6 and 54 both received a combined decision. The overlap is seven pixels wide at x1913–1920, y5922–6086 on scan 158. They show separate neighbouring runs with distinct pairs, one with a low trailing loop and one with a round very near its shafts. No repeat of the same decided group was apparent. This does not exclude other exposures elsewhere in the manuscript.

To distinguish a useful end cue from a consequence of the cut, define comparison views by surrounding layout first. Test both turns equally often where the pair is unclear. Compare shaft position against projection and repeat the comparison with plausible wider ends. Until then the evidence helps align forms for inspection and leaves their sound and meaning open.

## Offline sources

Yale University Library, Beinecke MS 408. Existing originals consulted 18 December 2026. The [local index](../../../../index.csv) has no original retrieval date. SHA-256 values below match the TIFFs. No new external sources.

| Scan and index row | Original | SHA-256 |
|---|---|---|
| [158 · 85v and 86r foldout](../../../../images/158_85v_and_86r_foldout_1006231.tif) · [159](../../../../index.csv#L159) | [Yale 1006231](https://collections.library.yale.edu/download/tiff/1006231) | `030470c91b605d232038f259eedb3e3f13273a98672efcc82319c709ca719891` |
| [175 · 99r](../../../../images/175_99r_1006246.tif) · [176](../../../../index.csv#L176) | [Yale 1006246](https://collections.library.yale.edu/download/tiff/1006246) | `65a9e79c833c16dc44137ab15424d645833a1b08a6e1e46ae5b63fe12061a065` |
| [176 · 99v](../../../../images/176_99v_1006247.tif) · [177](../../../../index.csv#L177) | [Yale 1006247](https://collections.library.yale.edu/download/tiff/1006247) | `754d4e0846fc7734fef11a059c3ae74ce19b18695ae8fb5a4169156f6f6d93fc` |
