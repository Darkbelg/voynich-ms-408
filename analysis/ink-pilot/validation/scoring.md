# How the comparisons were made

17 December 2026. [Prior procedure](protocol.md) · [lead's first tracing](tracks.tsv) · [independent readers](blind.md) · [disagreements](coverage.md) · [exclusions and alternatives](exclusions.md) · [sources and paired notes](sources.md). The four initial runs finished. For each file I checked for the team's freeze record and recorded the [matching digest](predictions.sha256) before using its rules. Forms was scored first. All readers had finished and their files were hashed before opening any rule. File hashes identify contents, without an external timestamp.

The original TIFFs are authoritative. All crops for inspection preserve native pixels. The [later enlarged views](review/) are navigational. The low-effort readers did not see rulers or scores. Coordinates in the tables are boxes x0,y0,x1,y1 or x centres on the TIFF. In a two-digit row code the first digit gives R number, the second the band in [tracks](tracks.tsv), with 24 added for v1's borderline fourth band. For R3, 32 is the arc. Follow the local tangent on both arcs. Headings are for inspection in increasing x only. Readers by site are v1/v2 for 1–2, v3/v4 for 3–4, v5/v6 for 5–6 and v7/v8 for 7–8. The reader files supply the independent descriptions of each stretch. All classifications below are the lead's later checks. A gap at one height can coexist with contact at another.

## Forms and joins

[Forms rule](../forms/predictions.md) · [sites](forms.tsv) · [single slants](single.tsv) · [joins rule](../joins/predictions.md) · [join comparisons](joins.tsv). Y, N, U are supported, contradicted and undecidable at that site. A dash means not applied. Counts below are yes / no / undecidable. Zeroes do not mean a prediction failed. No entire field left unexamined. Unassessable stretches and edge positions are in [exclusions](exclusions.md). h is the ordinary visible small-body height on the track, in pixels. The wide-gap exclusion is measured along the track.

Page and layout | T wedge | P first paired shafts | S two slants | B first roofed bends | D one slant alone
---|---|---|---|---|---
R1 plant | 1/0/0 | 0/2/0 | 2/0/0 | 0/2/0 | 0/0/0
R2 figures | 7/0/2 | 1/2/1 | 0/0/0 | 0/3/0 | 1/0/0
R3 wheel | 0/0/0 | 0/1/0 | 0/0/0 | 0/1/0 | 0/1/2
R4 dense | 7/0/1 | 0/2/0 | 0/0/0 | 0/3/0 | 1/0/0
R5 wheel | 0/0/0 | 0/0/1 | 0/0/0 | 0/1/0 | 0/0/0
R6 plant | 0/0/0 | 0/1/0 | 1/0/0 | 0/0/2 | 0/0/0
R7 roots and vessels | 0/0/0 | 0/0/1 | 0/0/2 | 0/2/1 | 0/0/0
R8 dense | 3/0/0 | 0/0/3 | 4/1/0 | 0/3/0 | 1/0/1

* **T versus P.** Of 18 readable T, 17 have a visible connecting trace and one uncertain contact. None clearly separated. P has a visible gap at its one positive. Two P misses touch and six have a gap. Other P calls are unresolved. Across the five shared decidable rows 11, 21, 22, 41, 42, averaging each row's hit fraction gives 1 versus 0.20. Dropping outcomes intersecting a margin gives 16/16 versus 1/8 pooled, same shared comparison. Giving every unresolved T a miss and every unresolved P a success gives 18/21 versus 7/15 pooled and 0.852 versus 0.444 on nine shared rows. Both tests retain the direction.
* **Joins.** Its 2.5h rule allows angular closed holes. R8 rows 2–3 qualify under that definition even with a projecting foot. The open cup at R2 row 3 is followed by a double loop, which cannot substitute for the cup. I used the first T per row and the first clear pair of high shafts reaching the low band, allowing a low crossing. Of the 19 eligible wedges, one has uncertain closure (R2 x1543), and there are two additional edge cases. Of the 18 positives, 17 have a thread and one uncertain contact. No visible clear gap. The eight row matches give R1 one wedge only, R2 two wedge only and one both, R4 two wedge only, R8 two both. No paired-only or neither. R4 row 3 lacks a clear in-bounds comparison foot (zeros in the foot fields mean unavailable). Remaining pages have no eligible wedges. Three scan wins, one tie, no losses. Assigning the doubtful neighbour a miss gives 18/19, unchanged pairs since it was not the first. Even assigning both doubtful anchors misses gives 18/21. No untested separated case is counted as a failure.
* **S versus B.** Shared rows 11, 81, 82 and 83 give 0.875 versus 0. Removing outcomes at the margin leaves 7/8 versus 0/14 and the same row means. Assigning uncertainty against S gives 7/10 versus 3/18, equal-row means 0.75 versus 0.167 across six rows. R8 row 3 includes a third free leg, a miss. A high bend after one free leg also occurs. For the frozen single-slant rival, testing from the first free slant after an angled bowl even if another follows gives 3 yes, 10 no and 4 uncertain. Nine of those misses are built into selecting a two-leg sequence. Restrict instead to exactly one plausible free leg and 3 of 4 readable instances succeed. The only shared decidable row with these singles is 83, where S has one of two and the single succeeds. A special role for exactly two is unsupported.

## Raised bends

[Rule](../marks/predictions.md) · [all calls and near misses](marks.tsv) · [detail of the lower edge](review/edge.png). Measure from the bottom of the apparent mark to the short-body band, checking for intervening contact. A break in a shaft high above the band is insufficient, as at [R7 x948](review/edge7.png). Both arcs face upward at their relevant positions, generally within 35° of horizontal. No distinct marginal hand or inverted run in the study boxes. An X excludes a continuous or out-of-range feature, a question mark leaves eligibility open. The primary count uses only “in”. In disputed rows the table shows what would be underneath if eligible. The fixed control keeps the same band at x + 48. A linked pair through a shaft counts where both curved feet and link are visible. A control on the edge of a visible body counts as nonblank.

Page | Eligible | Linked | Other | Unclear link | Paired outcomes in order target only / control only / both / neither
---|---|---|---|---|---
R1 | 1 | 1 | 0 | 0 | 0/0/0/0, lower band outside at control
R2 | 1 | 0 | 0 | 1 | 0/0/0/0
R3, R4, R5 | 0 each | 0 | 0 | 0 | none
R6 | 3 | 1 | 2 | 0 | 1/2/0/0
R7 | 3 | 1 | 2 | 0 | 0/0/0/2, one blank, one additional control outside
R8 | 1 | 0 | 1 | 0 | 0/0/0/1
Total | 9 | 3 | 5 | 1 | 1/2/0/3

Removing the blank leaves 1/2/0/2 on five pairs from three pages. Both discordant directions come entirely from R6. Removing that page leaves no advantage and insufficient comparisons. The R1 cap is centred just inside y690, with its low pair below the cut. Discarding that edge success would give 2/7. R2 x1771 has repeated pale interruptions on the cross stroke. Both readers saw a linked pair, but the original does not resolve a continuous link. Scoring that link absent adds one neither and changes 3/8 to 3/9. Even granting it gives 4/9 and a 2–2 tie on discordant pairs.

The 14 uncertain eligibility rows are withheld already, so treating all disputed gaps as contacts adds zero decisions. If instead all 14 were admitted, 10 more readable negative targets and four unclear links would enter. Counting all five doubtful links absent in that case would give 3/23. At R7 x690 both readers see a gap although v8 allows a fine unseen link. At R8 x647 both see a break though its width is borderline. Removing these two additional negatives together gives 3/6 and leaves only four readable nonblank pairs. That stricter comparison would be underpowered. No version supports the prediction.

## Openings in ordinary rows

[Rule](../spacing/predictions.md) · [input register](pilot.csv) · [tracks](spacing/tracks.txt) · [TIFF paths](spacing/coverage.csv) · [all spans](spacing/map.csv) · [selection and exclusions](spacing/selection.csv) · [pairs](spacing/pairs.csv) · [boxes and diagnostics](spacing/audit.csv) · [scan totals](spacing/results.csv).

The executable tracks use half-native crop coordinates, rounded and extended into context from the initial tracing before calculation. The native output gives actual polyline locations. R3 and R5 are arcs. R3's straight edge has no defensible track inside. R2 track 4 and R7 track 3 have four and one usable openings, below ten. Of 438 internal openings with flanks, 352 fall below the wide rank, five are in the two short traces and 81 have a match, with 75 distinct comparison openings. There are also 14 end, five partial, four outside-midpoint and five inadequate-flank exclusions.

Page | Pairs | Wins | Ties | Losses | Possible interference map
---|---|---|---|---|---
R1 | 11 | 5 | 5 | 1 | [29r](spacing/maps/R1audit.jpg)
R2 | 19 | 5 | 13 | 1 | [82v](spacing/maps/R2audit.jpg)
R4 | 13 | 3 | 9 | 1 | [115r](spacing/maps/R4audit.jpg)
R6 | 9 | 4 | 3 | 2 | [87r](spacing/maps/R6audit.jpg)
R7 | 11 | 3 | 8 | 0 | [101v2](spacing/maps/R7audit.jpg)
R8 | 18 | 4 | 12 | 2 | [107v](spacing/maps/R8audit.jpg)

Red approximate below-band strips flank the wide opening, blue the comparison. The script follows the local normal. The visual check includes a possible lower-row intrusion or drawing at any of the four strips, even if it did not trigger a score. This broad flag is a judgement, not a reassignment of pixels. Clear example at R1 pair 2, where the head of the pair below reaches the left sampling area. At pair 8 the falling stroke on the left instead comes from the same row. Flagged cases give 16 wins, 31 ties and 4 losses. Others give 8, 19 and 3. Requiring densities within one gives 22, 34 and 5. R8 has more wins than losses but two losses of magnitude two cancel the total score difference. The frozen decision uses the counts of wins and losses.

## Reproduction

Run in this directory on the supplied data. Python 3.9.6, Pillow 11.3.0, NumPy 2.0.2. The hand observations are fixed inputs. The first attempt to write the join comparison encountered `TypeError: zip() takes no keyword arguments` on this Python version. An explicit length check replaced the unsupported option and the table was generated successfully.

```sh
python3 joins.py
python3 tally.py > totals.txt
cd spacing
python3 measure.py
python3 score.py
python3 audit.py
python3 diagnostics.py
```

[Counts](totals.txt) have pooled and equal-row results for base, margin removed and adverse assignments. The spacing scripts setup, measure and score are local copies from the spacing team. Only the validation register and paths are used. Do not execute setup as a script. [Hashes before spacing measurement](spacing.sha256). [Review](review.py), [close views](review_extra.py) and [upper-mark views](marks_view.py) create enlarged aids after the blind phase. Use the native unmarked images for decisions.
