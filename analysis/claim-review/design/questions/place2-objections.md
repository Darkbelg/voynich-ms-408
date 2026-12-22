# Objections to place2.tsv

Checked without opening any photograph, crop or rendering of MS 408. All 109 rows (77 questions, 22 catches, 10 "none") were compared with `claims.tsv`, `index.csv`, `inventory/panels.csv`, `analysis/root-to-page/inventory.csv`, `analysis/herbal-index/voynich.tsv`, `analysis/vessel-comparison/canisters.tsv`, the current word table and the notes named in the refs. Pixel comparisons below are arithmetic on recorded coordinates, many of which are approximate.

**What holds.**
- All 31 tier A claims from L101 to L163 have a row. No row belongs to a tier B or C claim.
- Every view lies inside its scan and every mark lies inside its view.
- Every drawing box agrees with the inventory, and every W box agrees with the word table. The crop boxes on scans 138, 142, 147 and 151 agree with `crops.csv`.

**Totals:** 6 fatal, 17 serious, 9 minor. Fatal means that the rows named cannot decide their claim as written, or that their expected answer cannot be reached.

## Fatal

### 1. Fatal · U095 (L162) · twelve heads cannot be counted inside box A
Box A starts at x370. `method.md:37` puts the left outside head at strip x265, and the strip origin is x55, so that head centre is at x320, 50 px left of the box. A careful reader should report eleven whole heads. The claim (twelve, with two outside the bands) would then fail because of the box. The first band, near x395, stands only 25 px inside the same edge, so U093 is at risk too.

**Fix.** Drop box A from U093, U094 and U095 and ask about the whole view (55,70,2470,910). Add the option of a separate lower group, since the record notes one near (636,562) that complicates the count. State beforehand how such a group is scored.

### 2. Fatal · U056, U059 (L148) · the claim's answer contradicts the recorded positions
Places are asked relative to head points, but the third and fourth runs lie under heads.
- Scan 133, run 3 is x1455–1540 and head C is x1495. Run 4 is x1660–1815 and head D is x1720. By the marks shown, run 3 is under C and run 4 is under D. Neither is "between C and D" or "right of D".
- Scan 134, run 4 is x2005–2150 and head D is x2025.

`previous.md` says the last figure on f73r leans so far that its head overhangs the writing, and tells the reader to judge the space beside the body. A correct reader therefore answers against a claim that may be true.

**Fix.** Ask by bodies: "For each run, name the figure whose waist or hips are nearest on its left and the one nearest on its right, or none." Keep the head letters only as names for the figures. Score the ends of the row only: a run with no body to its right, and a first body with no run to its left. Use the same wording in U063.

### 3. Fatal · U057, U060, U064 (L148) · the star question tests no rival and its answer is on record
- The rival is that the caption belongs to the star. That does not require the star to stand directly above the run. `open-a.md` has each figure reaching to a star on its right, and says that the figure, the star and the space all fit the same order. "Not all" is therefore just as likely under the rival.
- The recorded star centres already give the outcome. On scan 133 star 3 is x1605 against a run at x1455–1540. On scan 134 star 4 is x2245 against x2005–2150.

**Fix.** Remove the three rows, or mark them "description, decides nothing". Add a none row: figure against star is *Insufficient evidence (both predict the same picture)*. L148 can then be tested only on "preceding figure or following figure". The verdict must also say that it rests on three open rows and that transfer to closed rings is assumed.

### 4. Fatal · U006–U009 (L110) · neither the count nor the paint separates the claim from its rival
- **Count.** F185's blades have rounded ends and converge into the fold (`voynich.tsv`, `report.md:39`). Their tips point away from the fold on scan 179. The tips on scan 180 would be other blades of the same plant, or other parts, so equal counts are not expected if the claim is true.
- **Paint.** The record already calls the blades green and the tips pale. The answer is known, it goes against the claim, and the comment then excuses it because paint may stop at the fold.
- **Contamination.** Box A on scan 180 (468,1530,581,1790) overlaps the boxes of F191, whose base ends in two leftward points, and of F196, which has curved strands at its left. A reader may count those.
- **Rival.** "Another stem hidden in the fold" predicts any of these answers.

**Fix.** Replace the four rows by two that ask, on each scan, at what pixel height the outermost shapes meet the fold and in which direction their axes run. A script compares the heights after aligning the two scans on the text lines below. State that agreement gives at most *Still plausible* and that the hidden stem stays *Insufficient evidence*.

### 5. Fatal · U068, U069, U071–U074 (L151, L152, L153) · a star tied to the central picture can still be counted in the series
The rival for L151 is that one central star is the thirtieth place of the sign. For L152 and L153 it is that the star is counted in the series. None of these requires the star to sit at a small figure's hand, or in a ring. A star on a line from the fish could still be the thirtieth place. The rival answers ("the hand of a human figure", "a ring where the smaller figures stand") are straw versions.
- U072 and U074 ask only where the star lies. Its central position is the starting point of both claim and rival, so the answer is known.
- L151 has a third recorded ground, that only the upper star has a short run beside it. It is the best evidence for the rival and it is not asked.

**Fix.** Keep U068, U069, U071 and U073 as tests of the drawn line only. Delete U072 and U074. For all four stars add: "Does a separate short run of writing stand beside this star?" with yes, no and cannot tell. Take the number of ring figures from the census rows. State the rule beforehand: a line and no run favours the claim; a run beside the star together with a ring one short of thirty favours the rival; anything else stays open.

### 6. Fatal · U065 (L149) · the letters give away the total, and the easy ring was chosen
- Nine lettered heads are on the view while the reader counts stars, and the claim's answer is "the same number as there are lettered figures". The writer avoided exactly this in U063.
- Equal totals would also occur if stars and people were two separate series of equal length, which is the rival.
- The inner ring of nine is the ring with no recorded missing star. The same scan has a middle figure without a clear star, near (5833,1852), a place without writing near (4345,1525), and Pisces is recorded with 29 people and 31 stars. The difficult cases in the claim's own conflicts column are left out.

**Fix.** Show U065 without letters, to a reader who has not seen U066. Ask instead for the order round the ring: "List what you meet clockwise, person or star, in sequence." Strict alternation favours pairs. Runs of two stars or two people count against. Do this on the inner and middle rings of Gemini and on both rings of scan 127.

## Serious

### 7. Serious · U020, U021 against U014, U016, U023 (L104) · the recorded strand is excused in one row and fatal in the next
A fine strand reaching the neighbouring root is on record for f42r. U020 counts "one fine line reaches across" for the claim. U021 then says to count as one plant everything joined by drawn lines, so the same strand makes the total one and goes against the claim. On the sister pages (U014, U016, U023) any continuous line counts for the rival. The option in U020 also repeats the project's finding almost word for word.

**Fix.** Use one rule for all pages with two plants. Ask U016's question on f42r as well, with the kind of join: a stem or root that continues, a hair-fine line, or none. Decide beforehand that a hair-fine line gives *Still plausible* for both readings. In U021 replace "joined by drawn lines" with "standing on its own stem and base".

### 8. Serious · U013–U014, U016–U017, U023–U024 (L102, L103, L105) · the recorded rival is not tested and no none row says so
The best rival is a second view or second state of one plant. It predicts two unjoined drawings, just like the claim. The comments admit this for each page, but the rows can still end as *Supported* for "two separate plants" on f27r.

**Fix.** Add a none row for each of L102, L103 and L105 with *Insufficient evidence (two plants and one plant shown twice predict the same picture)*. Let these questions support only the narrower claim "two drawings with separate stems". Send the shared fans and swollen roots of L103 to the pair questions.

### 9. Serious · U032, U033 (L109) · an answer that contradicts the claim is scored for it, and the necks do not separate the readings
The claim says that the root strands cross. U032 accepts "yes, and the two do not touch" as agreement. In U033 the claim predicts two necks, but one joined root with two necks predicts two as well, as the comment says. The rival answer "one" belongs to no recorded rival.

**Fix.** In U032 move "do not touch" to "against the crossing". Split the scoring: separate outlines, and strands crossing. Delete U033 or replace it with "Follow each strand that leaves box B toward box A. Does it end at the other body, pass it, or merge into its outline?"

### 10. Serious · U001, U004, U005 (L101) · margins do not decide "one side", and the edges are not defined
- Lines on one sheet may leave a margin at a crease, and two panels may be written up to the fold. The comment concedes that margins do not show two sides. The rival answer can therefore not refute the claim.
- Both photographs include a strip beyond the fold. `outside.csv` lists ink outside the page at x254–360 on scan 180 and at x2449–2480 on scan 179. The views start at x0 and run to x2698, so "the fold or sheet edge" may mean the crease, the edge of the other sheet or the edge of the photograph.
- Box A on scan 179 is meant for lines 1–9 but contains most of short line 10 (1702,2797 to 2241,2919). One short line turns "no" into "mixed", which is scored for neither side.
- U001 is already answered by the word table: all ten lines have boxes on both sides of x5100–5200.

**Fix.** Ask for a numbered list of lines on each scan: does the line reach the crease, and does it stop well short of it? A script compares the number of lines and the places of the short lines. Add "Does any drawn line or painted shape run across the crease in this photograph?" Start the view on scan 180 at about x360, or name the crease in the question. Mark U001 as a re-observation.

### 11. Serious · U010, U011 (L111) · any cut root gives "yes", and the heights cannot be compared
- Two separate drawings can both be cut by a fold, so the rival also predicts yes on both scans. A yes may come from another drawing: F185's blades, F191's leftward points or F186.
- The claim speaks of a dark, spreading root. The question asks for neither.
- Scan 180 is divided into thirds of 1,800 px and scan 179 into thirds of 3,779 px. "Top" means y0–600 on one and y0–1260 on the other.
- The none row says that no F number exists. F186 (443,185,664,1038) is described as "a narrow green sliver at the fold above a dark, partly lost tuft", at the upper left of that panel. It is a likely candidate, although the record does not name it.

**Fix.** Use the same y range on both scans. Ask the reader to list every root that meets the crease with its pixel height, colour (dark, tan, red, green, none) and form (single, spreading). A script compares the lists. Name F186 in the comment as a probable but unconfirmed candidate.

### 12. Serious · U013 (L102) · point C does not mark the stem
The question says "the stem that passes point C". The note gives (2110,2680) as the place of the three roundish green forms, not of the stalk. The point may lie on a blade.

**Fix.** Ask: "Point C lies on or near a green blade. Follow the stalk that carries this blade down to its lower end."

### 13. Serious · U026, U028 (L106, L107) · the question presupposes the meeting, and the limb is not identified
- U026 opens with "the roots under the two drawings meet". That is half of the claim.
- U028 asks for the thickest limb lying across the root zone. H120 is recorded with a swollen red base whose longest prong runs diagonally left, across the same zone. A reader who follows that prong answers "A" correctly while saying nothing about the limb in the claim.

**Fix.** U026: "Do the roots under the two drawings come into contact inside box C? If so, what happens there?" U028: "List every limb inside box C that crosses the line between the two stems. For each, say which stem it grows from and which way its tip points." Score only a limb from the left plant that passes across the right one.

### 14. Serious · U035–U037 (L113) · missing answers and a third drawing in the box
- U035 has no scoring for "the drawing in box A", although a strand rising from F045 is the natural form of the best rival.
- U036 has no answer for a strand that touches F045 without merging, passes across it, or becomes hidden. The claim could be true in all three cases.
- Box C reaches y3330 and overlaps F049 (7426,2742,8951,3664). The lowest point may lie there.
- U035 and U036 call the strand a thing apart from both boxes before U037 asks how many drawings there are.

**Fix.** Score "A" in U035 for the rival. Give U036 the options merges into A, touches or crosses A and stays separate, merges into another drawing (say where), ends free, hidden. Ask U037 first, to a reader who has not seen the other two.

### 15. Serious · U041 (L115) · the claim's answer contradicts the project's own record
The claim is about separate stems. The record says that the green area is hard to partition, and L116 claims that it cannot be divided. "One undivided green area" is thus expected by the project and is still scored for the rival. U040 also speaks of "the green area" as a single thing before U041 asks whether it is one.

**Fix.** Remove U041 from L115 and give it to L116 with the scoring reversed. In U040 replace "before they reach the green area" with "anywhere along their visible length".

### 16. Serious · U042–U044 (L142) · the boxes answer the questions, and nearness does not show ownership
- With C and D both drawn, their centres are x1382 and x1387. A reader compares two rectangles and answers "centred".
- D also overlaps the box of B (x1414–1460, y461–550), and E overlaps B as well, so the nearest outline may be a matter of a few pixels.
- The claim says that the neighbours have their own runs. Only B's run is tested. The recorded run for A (978,503,1132,584, `ink_e.tsv`) is neither shown nor asked.

**Fix.** Mark only the run with a small point and leave out the object boxes. Ask: "Which drawing or object lies nearest to this run, and which lies directly below it?" Add the matching question for A and its run. Cap L142 at *Still plausible*, because the plan allows *Supported* only for a physical link or enclosure.

### 17. Serious · U046, U047 (L117) · a vessel stands inside box B
Canister 26 (410,2291,735,2905) overlaps box B (444,2349,2714,3625) by 291 by 556 px. A painted vessel that stands apart lies inside the box, so "at least one part stands apart" can be a true answer to U046 while the plant is wholly connected.

**Fix.** Say "the plant that passes point A" instead of "the drawing inside box B", and add "Leave out the vessel at the upper left of the box."

### 18. Serious · U049–U051 (L119, L120) · the boxes cut the band in two, and "the broad green blade" is not unique
- The long band belongs to F206, but its end lies inside box B. A line does run from box A into box B, and a reader may answer "yes" for that reason.
- F205 is recorded with two large pointed leaves, and the view also holds F207 to F210 with leaves of their own. U051 does not say which blade is meant.
- The none row says that no position exists. The claim's own conflicts column gives the underside of the leaf near (6590,800).

**Fix.** Define the drawings by points on the brown crown and on the ochre swelling. Ask: "Can you follow one unbroken outline from the crown to the swelling?" In U051 write "the green blade whose lower edge passes near (6590,800)" and mark that point.

### 19. Serious · U053, U054, U058, U062 (L147) · ink colour does not test membership of a series
- The rival is "a later addition or separate group". A separate group drawn in the same session has the same ink, so agreement does not support the claim.
- `open-a.md` records the first figure and first run on f73v as very pale. U058 shows only the second and third heads, and nothing says why the pale figure is left out. That hides the known contrary evidence.
- U054 is asked on f73r only. Feet across the circle line show the order of drawing, not a separate series.
- The two main grounds, the total of thirty and the same combination of body, star and run, have no question and no none row.

**Fix.** Mark all upper figures on each page and two from the ring. Ask which are paler or thinner. Add: "For each lettered figure, is there a star at a raised hand, and a short run beside the body?" Add a none row that sends the total to the census and treats it as already recorded. Let "later" and "separate" be two verdict lines.

### 20. Serious · U075–U081 (L157) · the strongest contrary evidence is withheld, and equal totals can agree by mistake
- The claim names two tubes. The scoring asks only for the same total, so three and three would count for it.
- The recorded conflict is a difference in height: 1930 and 2190 against 2040 and 2240, or 260 px between the strips against 200. The none row says that these heights are not put to the reader, and no other question replaces them.
- Two unrelated channels that both run into the gutter also give open ends, two strips and one slope.

**Fix.** Require two on each side. Ask for the pixel height of each strip's upper and lower line where it meets the edge, and its width there. A script compares spacing and width after scaling, with a tolerance fixed now. Cap the claim at *Still plausible*, since the join is hidden.

### 21. Serious · U089, also U087 and U088 (L160) · "broken" is what the source of the claim describes
The source (`q13.html:1762–1772`) describes a thin blue tube leading to the middle pool and "a further thin blue tube" leading to the bottom pool. Two strips that meet at the middle pool are therefore the claim, yet U089 scores them for the rival. In U087 and U088 the answer "the strip ends in a closed point that touches the painted area" is scored for neither side, although U086 gives it to the rival.

**Fix.** Make U089 a description, or score it only on whether both parts open into the middle pool. Use one scoring for U086 to U088. Decide now whether a closed point touching a pool counts as "joins".

### 22. Serious · U096–U098 (L163) · the reader already knows the heads, and the recorded gap is not between them
- Heads are visible in the same view and the reader has just grouped them in U095. The run count can follow the head count.
- U097 shows only the fourth space, which `ink1.md` calls the clearest break on the plate.
- Its predicted answer conflicts with the record. The gap is strip x1339–1369. The heads are at 1330 and 1450, with their midpoint at 1390. The gap lies over the right side of the first head. In spaces 1 and 2 the gaps used (427–441 and 783–801) also lie nearer a head (410 and 810) than the midpoint. Only space 3 fits. The claim does not need a gap to stand between heads, so the row can go against a true claim.
- U098's answer is recorded in `report.md`, and "writing fills the width" is already known to be false.

**Fix.** Use a second reader and a strip that hides everything below the writing, as in the earlier study. Ask for all gaps in all six spaces with their widths. A script applies one gap threshold to all spaces. Delete U097, or ask it for the four spaces that hold two heads. Mark U098 as a re-observation.

### 23. Serious · 12 of the 22 catches · one constant answer passes them, and three others are poor tests
- All twelve box W catches have the answer "outside the outline", always in third place: U003, U012, U018, U022, U025, U031, U034, U038, U045, U048, U078, U085. The letter W appears nowhere else, so it announces a catch.
- U031, U078 and U085 speak of "the outline of the area in box A". An area has no outline.
- U067 has no certain answer for the eye. A is at y967 and B at y972, and both are approximate head points. Five pixels vanish at viewing size.
- U015 depends on point B lying 28 px outside box D.
- Scans 131, 138 and 147 have no catch.

**Fix.** Give half of the W catches a run that lies inside a drawn outline, for example the inscriptions inside vessels on scans 175 and 176, and vary the letter and the order of answers. For the three area rows ask "inside box A or outside it". Replace U067 by "Which point lies farthest to the left?" (H, x4688, against x4841 for G and I). Replace U015 by "Does point A lie higher or lower than point C?" (y3400 against y2680, with C added to that view). Add one catch on each of the three scans.

## Minor

### 24. Minor · whole file · the claim's answer stands first too often
In 38 of the 52 questions that have fixed options and a fixed expected answer, the first option is the claim's answer or part of it. A reader who favours the first option would support the claims.

**Fix.** Let a script shuffle the options per reader with a stored seed. Keep "cannot tell" last.

### 25. Minor · whole file · many permitted answers are scored for neither side
Examples are "some lines continue" (U001), "mixed" (U004, U005), "they only touch" and "they do not meet" (U026), "one differs" (U053), "bare parchment only" (U083) and five or six letters in U066.

**Fix.** Add a column `answer_open` that lists every remaining option, and refuse the lock while an option is in no column. In U083 count "bare parchment only" against the claim.

### 26. Minor · whole file · the answer options differ from the plan
The plan requires "part not drawn", "cut off or hidden" and "drawn but unclear" for every closed question, and a clear or doubtful flag. Most rows offer only "cannot tell", which mixes hidden with unclear.

**Fix.** Add the three standard options and the flag by script, as in `objects.tsv`.

### 27. Minor · U021, U056, U063, U091, U093–U096 · the order of the questions exists only in comments
U021 asks how many plants there are after U019 and U020 have spoken of a larger drawing and a second one. The rows that must come before others say so only in the comment.

**Fix.** Add an `order` column and a rule that open counts come before any row that shows boxes on the same scan. Hand out a new view only after the earlier answer is saved.

### 28. Minor · U016, U023 (L103, L105) · overlapping boxes
The boxes overlap at x1124–1383 on scan 80 and x965–1297 on scan 86. Parts of one drawing stand inside the other's box.

**Fix.** Say "the drawing whose main stem lies in box A". Add that a part inside both boxes belongs to the stem it grows from.

### 29. Minor · U030 (L108) · suggestive wording and one ground untested
"One unbroken horizontal body" repeats the finding. The second recorded ground, similar leaf divisions on both shoots, has no question.

**Fix.** Ask "What do the two shoots stand on?" with the options one body, two bodies that touch, two bodies apart. Add a question that compares the number of points on the blades of the two shoots.

### 30. Minor · U039 (L114) · writing may be taken for a drawn line
A short run (2670,1075,2767,1149) stands just above the right part of box A and has a tall stroke and a descender (`ink_e.md`).

**Fix.** Add "Do not count strokes of writing" and ask where on the block each line arrives.

### 31. Minor · U082–U084 (L158) · mixed cases have no place
Dots may start at an opening on the sheet and also reach the fold, or some rows may end while others are cut. The three rows allow one answer each.

**Fix.** Ask for a list of rows of dots with the start and end of each. Put "there are no rows of dots" on the rival's side in U082.

### 32. Minor · U091 (L161) · the row cannot support the claim
The none row correctly says that heads and bands predict the same picture. U091 still has an answer that counts for the claim, and the ten letters nearly give the recorded total of ten patches. "Two-line stacks" is part of the claim and is not asked.

**Fix.** Cap L161 at *Insufficient evidence* between heads and bands, and let U091 decide only "left or right neighbour". Show the row first without letters. Add "How many lines does each patch have?"

## Response to the objections (2026-12-21)

Every objection was checked against the records named in it, without opening a photograph, crop or rendering of MS 408. The revised sheet is [`place2-final.tsv`](place2-final.tsv): 126 rows (87 questions, 25 catches, 14 "none"), in the same twelve columns. 25 objections are accepted, 7 are accepted in part and none is rejected outright. Two statements of the critic did not hold: the "lower group" near (636,562) on scan 153 is writing and not heads (objection 1), and inscriptions inside vessels cannot serve as catches, because two tier A claims are about exactly those (objection 23).

| No. | Decision | What changed, or why not |
|---|---|---|
| 1 | Accepted | Box A is gone from U093, U094 and U095, which ask about the whole view 55,70,2470,910; the left outside head at x320 is now inside what is asked. The low group that `report.md:23` notes near (636,562) is writing, not heads (`ink1.md:16`), so it is not offered as heads: new row U118 asks for it, with the rule that a low run adds one run to the space it stands under. A head the reader puts in a lower group is reported apart and does not enter the twelve. |
| 2 | Accepted | U056, U059 and U063 ask for the body (waist or hips) nearest each run on either side, not the head, and only the two ends of the row are scored: a run beyond the last figure and none before the first favours the claim. The recorded positions under the third and fourth heads no longer decide the row. |
| 3 | Accepted | U057, U060 and U064 are withdrawn. A none row states that figure against star is *Insufficient evidence (same picture)* and that the recorded star centres already answer the old question. A second none row says that L148 rests on three open rows, two on one leaf, and that transfer to closed rings is assumed. |
| 4 | Accepted | U006 to U009 are replaced by U006 (scan 179) and U007 (scan 180). They ask where the blades come together and at what height, as a percentage of the box, and whether pointed shapes leave the fold apart from the two neighbouring drawings, whose boxes are now shown. A script aligns the two scans from the word table (y180 = 2298 + (y179 - 2152) x 1.0256) and allows 100 px. Agreement gives at most *Still plausible*. The none row names the hidden stem and the recorded reading that the sliver repeats the fan. |
| 5 | Accepted | U072 and U074, the zone questions, are deleted. The line rows U068, U069, U071 and U073 stay, and each star gets a row on a run of writing beside it (U112, U113, U114). Rule fixed in the comments: a line and no run favours the claim; a run together with a ring one short of thirty in the census favours the rival, with or without a line; anything else is open. No line is no longer scored for the rival. |
| 6 | Partly | U065 shows only the centre of the wheel and asks for the sequence of figures and stars clockwise; the lettered row U066 comes after it (cut: seven or more of nine for the claim, four or fewer for the rival). New rows ask the same of the second ring of Gemini (U109) and of both rings of scan 127 (U110, U111). Not taken over: strict alternation as the test. Two separate series of equal length alternate as well, and a figure turned the other way gives two stars in one interval. The rows score attachment: at least three in four figures with a star that a hand touches or a line joins, and fewer than one star in four standing free. |
| 7 | Accepted | U014, U016, U020 and U023 have one set of options and one rule: a continuing root or stem counts for one plant, a hair-fine line leaves both readings *Still plausible*, touching without a shared line counts for two. U021 counts as one plant what stands on one stem and base, comes first, and has no mark. |
| 8 | Accepted | None rows for L102, L103 and L105 state that two plants and one plant shown twice predict the same picture, and that the rows support only "two drawings with separate stems". For L103 the fans and roots are referred to the pair row R029-01. |
| 9 | Accepted | U032 scores only whether each body has a closed outline of its own. U033 asks what the strands from one body do at the other: passing over or behind counts for the claim, merging for the rival, ending at the outline for neither, and no strand reaching the other body goes against the crossing. The count of necks is gone. |
| 10 | Accepted | U004 and U005 are line lists compared by script (number of lines, and which lines stop early on which side). The view of U004 starts at x360, right of the ink of the other sheet, and box A of U005 now holds all ten lines. Margins are not scored. New row U100 asks whether any drawing crosses the fold on scan 178. U001 is marked as a re-observation, and the comments say that these rows do not show which face a photograph gives. |
| 11 | Accepted | U010 and U011 list every root at the fold with height, colour, form and whether the outline closes. A script compares heights after alignment, within 150 px. Only a dark spreading root that runs into the fold counts. The none row names F186 as a candidate that the record does not identify. |
| 12 | Accepted | U013 starts from the green blade at point C and follows its stalk down; "it joins another stem above the roots" is added. |
| 13 | Accepted | U026 asks whether the roots come into contact at all. U028 lists the limbs that reach across, each by the root it grows from; a thick limb from the right-hand plant counts for the rival, limbs from both for neither. |
| 14 | Accepted | U037 comes first, in stage 1. In U035 "the drawing in box A" counts for the best rival. U036 has four options, with merging into another drawing for neither, and the view of U035 and U036 runs to the foot of the scan. |
| 15 | Partly | U041 is removed from L115, and U040 says "anywhere along their visible length". U041 is not handed to L116: that claim is tier B, outside this sheet, and an undivided green area is what its rival expects as well. |
| 16 | Accepted | The object boxes are replaced by points at the centres of the recorded boxes (derived by arithmetic), and each run is shown by a point above it. New row U103 asks about the run of the drawing at A. L142 is capped at *Still plausible*, since layout alone cannot give *Supported*. |
| 17 | Accepted | U046 and U047 speak of "the plant that passes point A" and tell the reader to leave out the vessel at the upper left of the box and all writing. |
| 18 | Partly | The crown is named by point P (6085,490), the centre of the recorded neck box; the long band no longer runs from one box into another. U051 marks point Q (6590,800) and the none row for L120 is withdrawn. Not taken over: a point on the swelling. The record holds no such point, and nobody places a mark by eye, so the swelling keeps the recorded box of `v39.md`. |
| 19 | Accepted | On each of the three scans all figures above the rim are marked with two ring figures, lettered by a draw: paler ink (U053, U058, U062), overlap (U054, U105, U107) and the combination of star and run (U104, U106, U108). The pale first figure of f73v is included. Ink and overlap bear on "added later" only, the combination on "separate group", and the verdict has those two lines. A none row sends the total of thirty to the census. |
| 20 | Accepted | U075 and U079 ask for the heights of both lines of each strip at the edge. Two strips are required on each side. A script compares the spacing: a factor up to 1.25 fits, above 1.5 for both readers goes against, between is open. The recorded heights give 1.30, which is open. Capped at *Still plausible*. |
| 21 | Accepted | U089 is a description with no answer for either side: two strips that meet at the middle pool are what the source of the claim describes. U086, U087 and U088 share one scoring, in which a closed point that touches a pool counts for neither side. |
| 22 | Accepted | The runs are asked in six views, one per space, cut at the mask edge of the earlier study so that no head shows (U096, U119 to U123), for readers who see no other row of this scan. Each lists all gaps with place and width; a script tests whether one cut gives as many runs as heads in all six spaces. U097 is deleted. U098 is a re-observation and shows only its own box. U099, the catch that showed six boxes, is withdrawn. |
| 23 | Partly | The catches differ in letter, form and answer: 5 inside a constructed box, 2 across its edge, 4 outside a box, 4 outside an outline, 1 point inside a box and 9 comparisons of points or boxes. All 25 answers are recomputed from the marks by the check. U067 asks for the point farthest left and U015 for the lower of A and C. Scans 131, 138, 147 and 179 have a catch. Not taken over: inscriptions inside the vessels of scans 175 and 176 as "inside" catches. L014 and L015 are tier A claims about that very writing, so its place is not a fixed fact; the "inside" catches use boxes built from the word table. |
| 24 | Partly | The options of every closed question stand in a seeded order (seed 20261221 with the qid). The claim's answer now stands first in 19 of 45 such rows, against 38 of 52. Shuffling per reader would need a change to `tools/ask.py`, which this step may not make. |
| 25 | Partly | Every option of every closed question is scored for the claim, for the rival or in a `[neither: ...]` tag at the head of the comment; the check refuses a row with an option in none or in two of these. "Bare parchment only" in U083 counts against the claim. No `answer_open` column was added, because the column layout was to be kept. |
| 26 | Accepted | Every question ends with "part not drawn", "cut off or hidden" and "drawn but unclear" and asks for a clear or doubtful flag. "Cannot tell" is gone. |
| 27 | Partly | Every question row has one tag, `[stage 1]`, `[stage 2]` or `[fresh reader]`. Open counts and lists are stage 1; rows that show boxes or letters which would give an answer away are stage 2; the six cut views of scan 153 go to readers who see nothing else of that scan. No `order` column was added, because the column layout was to be kept, and `tools/ask.py` shuffles all rows together: it needs a split by stage before packets are built. |
| 28 | Accepted | U016, U017, U023 and U024 name each drawing by its main stem and say that a part inside both boxes belongs to the stem it grows from. |
| 29 | Accepted | U030 asks "What do the two shoots stand on?". New row U102 compares the points of a blade on each shoot. |
| 30 | Accepted | U039 says "Do not count strokes of writing" and asks where on the object each line arrives. |
| 31 | Accepted | U082 and U083 are lists of the rows of dots with start and end. "There are no rows of dots" counts for the rival, and U084 is merged into U083. |
| 32 | Accepted | U091 has no letters, asks for the lines in each patch, and decides only between the left and the right neighbour. The none row keeps heads against bands at *Insufficient evidence (same picture)*. |

**Notes for whoever builds the packets.**
- Sixteen question rows have no mark. Their marks cell is empty, as in `objects-final.tsv`, because `tools/ask.py` reads an empty cell as no marks and fails on a hyphen. The fourteen "none" rows keep the hyphen.
- Rows tagged `[scored by script]` are lists or paired rows; their answer cells state the rule in words. Rows tagged `[re-observation]` (55 of 87) repeat something already on record and cannot by themselves make a claim *Supported*.
- The census rows of `counts.tsv` overlap with the rows for L147, L149, L151, L152, L153, L161, L162 and L163. One reading can serve both sheets.
- Derived coordinates, all by arithmetic on recorded values: point P on scan 180, the points on scan 181, the six cut views on scan 153, and the catch boxes built from the word table.

**Check.** A script (`check_place2.py`, kept outside the project) read the final file with and without csv quoting and confirmed: twelve cells in each of the 126 rows and no empty cell except the sixteen marks cells; every view inside its scan as sized in `index.csv`; every mark inside its view; every letter named in a question present among its marks; every option scored; every cited source file present and long enough to hold the cited line; each of the 31 tier A claims from L101 to L163 present with at least one question; no tier B or C claim; at least one catch on each of the 24 scans, with every catch answer recomputed from its marks; and all 112 question rows readable by the parsing steps of `tools/ask.py`.
