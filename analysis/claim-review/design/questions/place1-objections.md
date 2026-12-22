# Objections to place1.tsv

Checked without opening any photograph. Sources: `design/claims.tsv`, `PLAN-revised.md` section 8, `herbal-index/voynich.tsv` (V), `vessel-comparison/canisters.tsv`, `inscriptions.tsv`, the current `locations.tsv`, `parallel/pages/157-184.json` (page outlines and folds), `parallel/outside.csv`, `overlaps.json`, `recipe-parallels/reader-b/tiers.tsv` and the refs of each claim. Everything not named below was checked and stands.

What holds: all 159 views lie inside their scans, all marks lie inside their views, every tier A claim from L001 to L057 has at least one row, all vessel boxes match `canisters.tsv`, all "% of the way down" figures match `inscriptions.tsv`, and all word boxes used as marks match `locations.tsv`.

## Fatal

1. **fatal · L1002, L1026, L1038 · the claim's own expected answer is entered as the rival's.**
   Problem: `answer_if_claim` is "a drawn line joins them" and `answer_if_rival` is "no". The record behind L001, L010 and L011 itself says there is no connector, so claim and rival both expect "no". The rows are of kind `physical`. The verdict table of the plan lets a physical placement be *Ruled out* when all readers see the contrary, but never a placement by layout. Scored as written, "no" would go to the physical rule and rule out F203 with V38, V37 with F202 and V41 with F212 on evidence that the claims predict. The comment ("No leaves the row at layout only") is not in a scored cell.
   Fix: put "no" in both cells, with kind `link`. Add the rule: "yes, a drawn line joins them" lifts the row to physical support; "no" and "touch" change nothing. Do the same for the "to neither" answer in L1007, which is now in neither cell.

2. **fatal · L1011 · the expected answer is wrong even if the claim is true.**
   Problem: the question asks for *every* blade whose tip hangs between uprights E (x about 3504) and D (x 4390), and expects 3 for D and 0 for E. F203 has a dark round blade of its own on that side: V:337 has two round blades *flanking* the root with a box reaching x3985, and the record's contact point (3888,2605) is where that blade meets the leftmost blade of F204. A correct reader will list it under E and so contradict "0 for E".
   Fix: expected if claim: "E: the dark round blade left of F only; D: three smooth blades (low 3, high 3)". Expected if rival: "one or more of the three smooth blades right of F joins E". Ask the reader to give colour and edge (smooth or scalloped) for each blade, so that the two kinds can be separated in scoring.

3. **fatal · L1132, L1133, L1134 · L051 cannot be decided by these rows.**
   Problem: (a) The claim is that *three* tiers go on across the fold. "At least one" cut drawing is accepted as agreement. (b) `reader-b/tiers.tsv:44` says the sliver near (500,1630) on scan 180 "might repeat the fan. Do not count it twice", and README line 18 says the same. The same edge photographed twice gives cut fragments on both scans also when the rows end at the fold, so the rival predicts the claimed answers. (c) The claim can be true with "none", because rows can go on in separate, whole drawings. (d) The evidence used by the claim, tiers at matching height and no vessel column before the gutter, is never asked.
   Fix: replace by four questions. (i) Scan 179, strip x2000 to 2698: for each tier, the height of the lowest root tip and of the first line of writing under it, as a share of the page height. (ii) The same on scan 180, x400 to 1100. (iii) Scan 180, x400 to 2875: "Is there any tall painted object like the one in box A of the paired view?" with V35 as example. (iv) With a mark at (500,1630) on scan 180 and F185 on scan 179: "Do these show the same part of one drawing, two different parts of one drawing, or two drawings?" State that the row can reach layout agreement only.

## Serious

4. **serious · L1001, L1003, L1004, L1036, L1037 · the rival is given an answer it does not predict.**
   Problem: the best rival (an unassigned pair that accompanies the writing; for L011, a row of its own) expects exactly the same heights and stalk ends as the claim. The `none` row for L001 and L003 says so. Yet the rows give the rival "below the foot of C" or "below the lowest line". An expected answer would then be counted as a win over the rival.
   Fix: set `answer_if_rival` to "same as claim; does not separate them". Use the rows only as input to the three layout rules (nearest vessel, same band, same panel) of plan section 8.

5. **serious · L1005, L1006 · the V41 rival has no possible answer.**
   Problem: L1005 gives the rival "part of it lies on the panel of B". The rival for L002 is only that V41 is *nearer*, and F204 ends at x5088 (V:338) against a fold at x5211, which that rival accepts. In L1006 the option "the block that starts beside object B" cannot be chosen: the lines beside V41 start at x5505 or further right, beyond the fold, and upright D stands at x about 4420. "Below every line of writing" is not a prediction of the rival either.
   Fix: L1005: both cells "no", layout input only. L1006: use the options of L1003 (below the last line / among the lines or beside the end of the last line / above the block) and drop object B and object C from the wording. Record separately that the nearest-vessel rule gives V41 and the panel rule gives V38, so L002 stays *Still plausible with disagreement* whatever readers say.

6. **serious · none row L004, dark discs · a testable half of the claim is left out on a wrong ground.**
   Problem: the row says there are no coordinates and that claim and rival agree. Plan section 8 lists "dark discs to F203" as a PQ2 item, and point F (3888,2605) already marks where one disc meets the blade beside it. The claim fails if a disc's stalk runs to D.
   Fix: add a row with the marks and view of L1010: "Take the blade on the left-hand side of F and follow its stalk. Which upright does it join?" Claim: E. Contrary: D. Add a count row: "List every dark, nearly round blade in this view and the upright its stalk joins".

7. **serious · L1017 · L007 is tested in one half only.**
   Problem: the claim says F203 has *no* caption. The row tests only that the run J lies in V38. A second short run beside F203 would refute the claim and would never be reported. The record also says the small rings on the collar are not writing, and that is not asked.
   Fix: add (i) view 2700,1900,4300,3800, mark E: "Apart from the block of long lines, is there any short separate run of pen writing beside, above or under the drawing on upright E? List each with its place, low and high total." Claim: 0. Rival: 1 or more. (ii) the form question ("What kind of marks fill box N?") on box E, 3418,2476,3590,2598. Claim: evenly repeating motif.

8. **serious · L1017, L1008, L1009 · order of asking gives answers away.**
   Problem: L1017 boxes the run in V38 and stands before the census row L1029, which must be asked first. L1008 asks for the number of drawings after L1001 to L1007 have shown "the upright of a plant drawing" at two marked places, E and D, so the total 2 is known. L1009 states "Uprights E and D both end near lines of writing", which is the answer to L1003 and L1006.
   Fix: add an `order` column. For scan 180: census L1027 to L1029 and count L1008 first (no plant marks shown), then L1003 and L1006, then L1009 and L1013, then the marked-run rows. Reword L1009: "Follow uprights E and D to their top ends. Is there writing at each end, and if so is it one block?"

9. **serious · L1033, L1034, L1047, L1048 · the rival answer is impossible.**
   Problem: `locations.tsv` has no writing at all to the right of these four runs at their height inside the view. "They run on into the writing beside it" cannot be given, so agreement is worth nothing. The recorded rival of L009, that the line on V37 is an end of the adjoining paragraph, concerns the paragraph above right that meets the rim near (3060,1100).
   Fix: drop the four rows as tests and keep them, if wanted, as catches for "there is no writing beside the object". For V37 ask: "Which block of writing is nearest to the row in box N, and does the outline of the object lie between them?" with the options yes, no, the outline is broken there, cannot tell. L1035 and L1049 have writing beside them and are sound.

10. **serious · L1144 with L1145, L1147 with L1148 · a true claim can fail.**
    Problem: "the same pattern" is demanded in both directions. The strips are 180 by 120 and 53 by 309 px and show only a part of the vessel. The full object may show dots, blue paint or writing that the strip does not reach. "A pattern that differs" would then go to the rival. Seven yes/no features also fit many of these vessels, so agreement says little.
    Fix: count only one way: every feature present in the strip must be present on the second scan at the matching place. Add the PQ5 form of the plan: five equal-size crops (the claimed place and the tops or left edges of four other vessels, for V36: V33, V37, V39, V40; for V44: V31, V37, V42, V45), "Which shows the same drawing as the strip? 1 to 5 / none".

11. **serious · L1145 · the side is assumed.**
    Problem: the row asks what adjoins V36 "on the left". The record says only "adjoining green leaf". By the overlap of label 181951 (scan 181 x231 to 352, scan 180 x2569 to 2772) the strip x520 to 700 falls at about x2900 to 3080 on scan 180. F201 with its green blade begins at x3047, on the *right* of V36.
    Fix: "at what adjoins it on either side, and say which side".

12. **serious · L1139, L1140 · the band lists are not comparable and not specific.**
    Problem: L1140 tells the reader to leave out the oval top, L1139 does not, so one list may have an extra entry though the strip is the same object. "Blue, unpainted, blue" can fit other vessels too. The recorded height match (1660 to 2350 against 1642 to 2350) is not asked. The rival, a further vessel on f101v, can have the same order.
    Fix: use the same wording in both ("leave out any oval at the top"). Ask in both for the height of each border as a share of the marked box. Add the five-crop PQ5 row as in 10, with V30, V33, V34 and V35 as the others.

13. **serious · L1150 to L1152, L1156, L1157 · identity with F114 and H129 is not asked.**
    Problem: L1150 and L1151 can show that the hook is on another leaf and cut. They cannot show that it is F114. L1152 asks only whether the tip reaches the edge. If F114 ends just inside the edge, the strip can still show it, so "well inside" is the only contrary answer and is a weak one. For H129 the recorded match also uses the green curl above, which is not asked.
    Fix: add a PQ5 row for each: the strip against five equal-size right-edge or left-edge crops of the neighbouring scan. For F114 also ask in both views the height of the hook as a share of page height and which way it opens. For H129 add "Is there a green shape above the heads, and what is its form?" to both rows.

14. **serious · L1016 · two right answers, one of them from a misreading.**
    Problem: `answer_if_claim` accepts D, "or B if the overlap record is right". The overlap box in `overlaps.json:24` is (1800,3000,2310,3250). The last line, 54, ends at x1440, outside that box. The box holds the ends of lines 52 and 53. Only its words "last row" are wrong. Accepting B means that two of five boxes count for the claim.
    Fix: expected answer D only. Move the note on `overlaps.json` to the comment with this explanation. B, A, C, E or "none" all count against the match.

15. **serious · L1081 · another leaf in the view adds an object.**
    Problem: the view starts at y300. The strip that L054 calls V36 lies at (520,230,700,350), so 50 px of its red paint show at the top of the "left-hand column". A careful reader counts 3, which is the rival's total. The upper object V42 begins at y413.
    Fix: start the view at y365 (page edge about y349 to 360) and say "on the main leaf". Give the column as x230 to 730.

16. **serious · L1084 to L1112 and L1075, L1111 to L1113 · the stated rival of L019 cannot be caught.**
    Problem: the best rival is that paint or fading *hides* writing. A reader who sees dense paint answers low 0, high 0, and that counts as agreement with "exactly 16". The task text even tells him to leave out patches of paint. L1113 asks about one patch on V45 only.
    Fix: add to the census wording: "Name any part so darkly painted, rubbed or damaged that a row of writing there could not be seen." Expected answer for the claim: 0, 0 and no such part. With such a part, L019 can reach at most "no writing visible". Add "too dark to tell" to the options of L1113.

17. **serious · all "What kind of marks", "Where does the ink lie" and "same leaf" rows · the catches always have the same answer.**
    Problem: in the form rows, option 2 (writing) is right in all 5 catches and expected in 19 of 20 real rows. In the "where" rows, option 1 (outside) is right in all 12 catches. In the "same leaf" rows, option 2 is right in all catches, while option 1 is expected in every real row, so the harmless-looking word marks and the narrow edge marks sort themselves. A reader who always says "writing" or "outside" passes every catch.
    Fix: shuffle the option order per row by seed, with "cannot tell" last. Add catches with the other answers: trim (the striped rim or tooth band of V37, V39 or V43, from the record in `vessels-late.tsv`), plain paint, and ink that crosses or lies in an outline. If no MS 408 item is certain enough, take them from the labelled control pictures.

18. **serious · L1135, L1136 · not one certain answer.**
    Problem: "complete on this panel, with clear parchment round it" is two statements. The box of F178 overlaps those of F177, F179 and F183, and that of F188 overlaps F187, so clear parchment all round is unlikely. The box of F188 starts at y189, above the recorded top edge of the page there (y221 to 253), so the drawing may touch the top edge.
    Fix: change the option in L1134 to L1136 to "it stops short of the fold or edge on both sides". Replace F188 by F192 (874,1018,1425,1558), which is clear of the top edge.

19. **serious · L1134 and none row L051 · the record is misreported.**
    Problem: the comment says that box A is only inferred to be the partial fan. `reader-b/tiers.tsv:43` gives its anchor (2250,1490) with "Rightmost fan partial", and that point lies in F185. The `none` row says the fragment on scan 180 has no coordinates. `tiers.tsv:44` gives (500,1630), and V:320 gives a further sliver, F186 (443,185,664,1038). Also, F185 ends at x2363 while the page edge there is at x2466 to 2477, so its recorded box stops about 105 px short of the edge and the expected answer "cut off at, or running past, the edge" may be wrong. F180, whose box ends at x2455, is nearer.
    Fix: cite both rows, mark the two slivers on scan 180, ask L1134 also for F180, and delete the `none` row.

20. **serious · L1131 · wrong prediction for the rival.**
    Problem: if the blades rise from the *mouth*, they pass behind the front rim and nothing continues over the front of the vessel. "Outlined shapes continue the blades down across the object" is not what the rival expects. The rival can be true with a mere wash, and the claim with either.
    Fix: both cells "does not separate them", or drop the row. L1130 decides the claim.

21. **serious · L1130, L1012, L1080, L1114 · an option between claim and rival is not assigned.**
    Problem: "touch the rim and stop there" (L1130) supports "do not enter" and contradicts "stop above the rim". "Touch, each keeping its own outline" (L1012) agrees with L005, which says only that no stem or root is shared. "Two outlines that touch without a shared wall" (L1080) is the rival's stacked vessels. "Crossing a drawn outline" (L1114) is a live answer, since the run at x632 lies within the box of V44 (to x711) and those of F234 and F235.
    Fix: L1130: touch = "does not enter" agreed, "stops above" not. L1012: touch = claim. L1080: touch = rival. L1114: crossing = neither, coordinator looks; ask also which object is crossed.

## Minor

22. **minor · L1008 · an extra condition.** The expected answer includes "whose lower end is cut off", which is no part of L003 or L005. Fix: expected answer "low 2, high 2"; report the cut end separately.

23. **minor · L1015 · weak contrary answer.** Strokes on f103r may be complete below the edge of the upper leaf, so "complete" does not refute L006. Fix: mark the row as supporting only; L1014 and L1016 decide.

24. **minor · L1023 · the catch is solved by box size.** Box N and box C are both 242 by 123 px. The others are 175 by 75, 150 by 87, 58 by 103 and 126 by 88. Fix: give all five boxes in L1023 one size, and likewise in L1016 (use 390 by 100 centred on each run), so that only the ink decides.

25. **minor · L1050 · decides nothing.** The rows in V41 are about 51 and 64 px apart, the lines beside it about 63 to 80. A reader may fairly say "the same". Writing in a small field may be tight or not, whichever paragraph it belongs to. Fix: mark as supporting only; L1049 decides.

26. **minor · L1024 · hidden tubes count for the rival.** "High 1 or more" is met by one tube whose inner end is hidden. Fix: ask for joined, detached and hidden as three separate numbers, and give the rival only "low detached 1 or more". Delete the `none` row for L010, since L1024 to L1026 exist.

27. **minor · L1038 · only one of two drawings.** L011 names F212 and F213, and only the left-hand one is asked about a link. Fix: add the same row for the right-hand one, or ask "each of them" in L1038.

28. **minor · L1003, L1080 · one option is much more detailed than the others.** "Among the lines of that block, beside a line end or in a gap between words" and "a drawn shaft or wall joins them in one continuous outline" repeat the record. Fix: "among the lines of that block" and "yes, one outline encloses both".

29. **minor · L1138 · the rival is too narrow.** A further vessel under the page edge would also be cut off. "The left part of an object, cut off on its right" therefore fits both. Fix: enter it in both cells and let the comparison with scan 178 decide.

30. **minor · L1022 · fold and sheet edge.** Box N stands on the panel left of the fold at x2875. A reader working on f102r1 may call it "another surface". Fix: reword that option to "on another sheet, visible beyond a cut edge or through a hole".

31. **minor · L1001, L1004, L1025, L1036, L1037, L1150 · sources in the comment only.** The `voynich.tsv` line that gives the expected answer is missing from `source`. Fix: add `analysis/herbal-index/voynich.tsv` with the line number.

32. **minor · whole file · no block and no reader column.** The rule "the reader of this row must not see the other row" stands in the comment of one row of each pair, and the comments also hold the expected answers, so they cannot be handed over. Fix: add columns `block`, `order` and `not_with` (the qid the same reader may not see), and build the packets from `qid`, `view`, `marks`, `question` and `options` only.

## Decisions

Each objection was checked against the tables and coordinates before the sheet was revised. No photograph or page rendering was opened. The revised sheet is [place1-final.tsv](place1-final.tsv). It keeps the twelve columns of `place1.tsv`.

| No. | Decision | What changed, or why not |
|---|---|---|
| 1 | accepted | L1002, L1007, L1026 and L1038 are now kind `link`. Both answer cells expect no link. Only "a drawn line joins them" changes the row, by lifting the claim from layout to physical support. |
| 2 | accepted | L1011 asks colour and edge for each blade and counts smooth-edged blades only. A dark, round, scalloped blade that joins E agrees with the claim. |
| 3 | accepted | L1132 and L1133 ask the rows, their counts and their levels on both photographs. L1166 asks for a further object column. L1167 and L1168 ask whether an edge piece is seen twice or goes on. L051 can reach layout agreement only, and the rows are marked exploratory because the levels already follow from the recorded boxes. |
| 4 | accepted | L1001, L1003, L1004, L1025, L1036 and L1037 carry "same as claim; does not separate them" in the rival cell. |
| 5 | accepted | L1005 carries the same answer in both cells. L1006 drops objects B and C from its view and options. A `none` row for L002 records that the nearest-object rule and the panel rule disagree on the recorded boxes. |
| 6 | accepted | L1162 follows the green area left of point F to its upright. L1163 counts the dark round blades and their uprights. The `none` row for L004 is removed. |
| 7 | accepted | L1160 counts short separate runs beside the drawing on upright E. L1161 asks the form of the marks on the recorded collar. |
| 8 | accepted in part | Asking order is given as `block=` and `order=` at the start of each comment, with census and count rows first. No column was added, because the column layout had to stay. L1009 is reworded. |
| 9 | accepted | L1034 is replaced by L1164 (the outline between the run and the nearest block of writing). L1033, L1047 and L1048 remain as catches only, since the index has no writing beside those runs. |
| 10 | accepted in part | Feature rows L1144, L1145, L1147 and L1148 are scored one way only. Line-ups L1170 and L1171 are added. Their other boxes come from the same scan as the claimed place (plan section 8, PQ5), because the builder shows one MS 408 scan per row. |
| 11 | accepted | L1145 asks for the green leaf "on either side" and for the side. |
| 12 | accepted in part | L1139 and L1140 share one wording and give band borders as percentages of the box. Line-up L1169 is added, with four boxes because scan 178 holds four such objects. |
| 13 | accepted in part | L1152 is supporting only. L1172 lists the shapes along the whole left edge of scan 177. L1173 gives the box, level and form of the stalk end. L1174 and L1175 are line-ups. L1156 and L1157 also ask the green shape above the heads. The other boxes again come from the same scan. |
| 14 | accepted | L1016 expects the box on line 53 only. Its five boxes have one size and stand on lines drawn by seed. |
| 15 | accepted | L1081 has one box round the whole column and a view that starts below the top edge of the leaf. It is the first row asked on scan 181. |
| 16 | accepted | All 45 census rows ask for parts too dark, rubbed or damaged to show writing. The form rows gain the option "too dark, rubbed or damaged to tell what is there". |
| 17 | accepted in part | Options in the three closed families are shuffled per row by seed. Eight catches with other expected answers are added (L1176 to L1183): bare parchment and marks outside the leaf outline. No catch could be made for trim, "wholly inside" or "crossing": the tables hold no certain item with coordinates, and boxes may not be placed by eye. |
| 18 | accepted | L1134 to L1136 ask both sides of three lettered drawings. The catches use drawings in mid panel. |
| 19 | accepted | L1134 asks the right-hand drawings of the three rows, cites `tiers.tsv:43`, and decides nothing. The old `none` row for L051 is replaced. |
| 20 | accepted | L1131 is kind `describe`, with "does not separate them" in both cells. |
| 21 | accepted | L1012: touching counts for the claim. L1080: touching counts for the rival. L1130: touching is reported as agreeing with "do not enter" only. L1114: crossing is neither cell, and the question asks which object. |
| 22 | accepted | L1008 expects "low 2, high 2". The cut end is reported and not scored. |
| 23 | accepted | L1015 is kind `support`. |
| 24 | accepted | L1022 and L1023 use boxes of 250 by 125. L1016 uses boxes of 390 by 100. |
| 25 | accepted | L1050 is kind `support`. |
| 26 | accepted | L1024 asks joined, detached and hidden as three totals. The rival cell is "detached: low 1 or more". The `none` row for L010 is removed. |
| 27 | accepted | L1165 asks the same link question for the right-hand drawing. |
| 28 | accepted | L1003 and L1006 offer "among the lines of that block". L1080 offers "yes, both are parts of one continuous outline". |
| 29 | accepted | L1138 carries the same answer in both cells and is kind `describe`. |
| 30 | accepted | The fourth option of the "where" rows now reads "on another leaf than the one that fills most of this view (seen beyond its edge, across the gutter or through a hole)". |
| 31 | accepted | The `voynich.tsv` lines are added to `source` in L1001, L1004, L1025, L1036, L1037 and L1150. |
| 32 | accepted in part | `block=`, `order=`, `not_with=` and `pair=` stand at the start of each comment, and four `rule` rows at the end explain them. No column was added. The builder does not yet read these tags. |
