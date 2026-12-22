# Objections to pairs.tsv

Checked without opening any photograph, crop or rendering of MS 408. All 109 rows (93 pairs, 16 "none") were compared with `claims.tsv`, `analysis/herbal-index/voynich.tsv`, `index.csv`, `vessel-comparison/canisters.tsv` and the notes named in the refs. All 33 historical crops were opened, each with its box drawn on it.

**What holds.**
- Every tier A claim of types R, K and S has a row (88 of 88), and no row belongs to another claim.
- Every MS 408 scan number, folio and index box agrees with `voynich.tsv`. The seven narrower part boxes agree with the refs. V12, V13, V22 and V36 agree with `canisters.tsv`.
- Every box lies inside its image and every file exists.
- Every historical box lies on the claimed picture. Only K053-01 clips the plant (objection 17).

**Totals:** 4 fatal, 13 serious, 9 minor. Fatal means that the rows named cannot decide their claim as written.

## Fatal

### 1. Fatal · all 93 pairs, worst in the 43 without a rival picture · there is no question, and the claimed picture is the only one on offer
The file gives a type ("same plant", "same part", "one model") but no wording, no answer options, no "none of these" and no look-alikes. In 43 rows a reader would get exactly two pictures, so the pairing itself announces the preferred answer. In the other 50 a reader gets two candidates, and the box or the kind of picture often shows which is claimed (objections 6 and 7).

Rows without a rival: R001 (10), R002–R006, R008–R010, R016, R017, R024, R029, R033, R034, R042, R043 (3), K009, K010 (3), K014, K015, K019, K022, K027 (2), K029, K039, K044-01, K053, S070.

**Fix.**
- Freeze one wording per type and use it for every trial, controls included.
- Show one target and six lettered pictures in random order, plus "none of these", as `tools/trials.py` and `tools/check_trials.py` already expect.
- The six are the claimed picture, the recorded rival where there is one, and look-alikes chosen by script (same size class, same part, no recorded link with the target; for historical pictures, the same book).
- Add the columns `target`, `lookalikes` and `seed`, and refuse the lock while any trial has fewer than six options.

### 2. Fatal · R024, R031, R033, R039, R041, R043; K003, K006, K009, K010, K014, K019, K022, K039 · claim and rival give the same answer
The recorded best rival of these rows is a shared drawing habit, a reused layout, a page style or a shared model book. Two drawings made by one habit also look like "the same plant" or "one model", so a yes agrees with both readings.
- K003 is the clearest case. Its rival is a "shared model book used for several plants, without F203 being selected from f37v". "One model" is true under that rival too.
- For K039 the rival is "page style on one folded sheet".

**Fix.**
- Ask for the shared arbitrary particulars, one by one with their place (MQ4 of the plan). Compare their number with a threshold set on known model pairs and on different plants by one hand.
- Put each listed particular as a closed question on 20 unlinked drawings, and strike those that recur (the plan's convention check).
- Take the look-alikes from drawings that share the habit. For R031 add F087 (scan 175 583,1726,834,2139). For K039 use other vessels of the same sheets from `canisters.tsv`.
- Record for K003 that the direction ("selected from f37v, leaving out the upper parts") is not tested by any answer.

### 3. Fatal · R001–R006, R008–R010, R012, R013, R016, R017 · the question is asked at the wrong rank
"Same plant" does not match a claim about a genus, a group or a family.
- **False when it agrees.** "Both are Papaver" is false if both drawings show henbane, yet the pair answer is yes. R007 (vervain) and R011 (asarabacca) share this half of the fault.
- **True when it goes against.** R016 says "same genus, not necessarily one species" and R017 says only "the borage family". R009 and R013 claim a group. "Not the same plant" leaves all four standing.

The comment notes the rank of most of these rows, but nothing acts on it.

**Fix.**
- Add a column `rank` (part, species, genus, group, family) and a column `yes_means`.
- Offer three grades: same plant, close relative but not the same plant, alike only in habit. For genus, group and family rows "close relative" counts as agreement.
- State that such a claim also needs the name result of both drawings, so a pair answer alone can neither support nor refute it.
- R017 can end no higher than "not contradicted". Two family members need not look alike.

### 4. Fatal · K038-01 and S061-01 · "one model" does not test a claim about layout and thirty places
Both claims say that the wheels are laid out like degree wheels with thirty places. The best rival is thirty days of a month, which predicts the same picture. A reader who sees two unrelated drawings and answers "not one model" leaves the claim untouched, and one who answers "one model" does not separate degrees from days. The plan (section 9) already lists S061 as a tradition-level claim.

**Fix.**
- Remove both from the pair questions, or keep one row marked "picture resemblance only, decides neither claim".
- Send the number of places to the diagram counts, where readers list positions and are told no total.
- Ask layout as neutral features: ruled wedges or none, one ring or several, captions joined to figures or not.
- Record degrees against days as *Insufficient evidence (both predict the same picture)*.

## Serious

### 5. Serious · R011, R012, R013, R021, R031, R036, K003, S003-01, S003-02 · the rival belongs to b, not to a
The rival column holds another partner of **b** in these rows, while in the others it holds another partner of **a**. No column says which drawing is the target. If a is the target, the rival is an arbitrary picture that nobody proposed for it, and it loses for that reason. In S003 the "rival" of a Venetian and a Roman picture is an MS 408 page.

**Fix.**
- Add `target` and make b the target in R011 (F133), R012 (F150), R013 (F205), R021 (f32v), R031 (f51r), R036 (f19r) and K003 (f37v).
- For S003 keep f6v as the target and use the rivals recorded for it: Marciana f. 221r (`originals/marciana/0487.jpg`), Marciana image 0543, and Rome p. 498 (`inputs/rome/pages/r-497.jpg`). Keep f16r for a separate trial with the historical picture as target.

### 6. Serious · R018-01, R019-01, K001-01, K004-01 (claimed cropped, rival whole); R032-01 and the like (claimed whole, rival cropped) · the crop shows which option is claimed
For R018, R019, K001 and K004 the claimed drawing is cut to the matching part, while the rival is a whole page with leaves, flowers and writing. The cropped one matches better by construction. S008-01 has the same fault with historical pictures: a whole filipendula against only the underground part of Belluno f. 102v.

**Fix.** Crop all options of a trial to the same part. Recorded rival boxes exist in `analysis/visualize-roots/top-three.tsv`:

| Row | Rival | Scan and box |
|---|---|---|
| R018, K001 | f22v | 44 · 769,2808,2735,3643 |
| R019 | f43r | 85 · 28,2401,2497,3638 |
| R038 | f34v | 68 · 1642,2878,2881,3711 (right arm only; widen to the whole root) |
| K004 | f17v | 34 · 1734,906,2758,2265 (leaves only; widen to the whole branch) |

For S008 show the whole plant of `belluno-222.jpg`, or cut both pictures to the roots and add a second trial for the heads.

### 7. Serious · 52 of the 93 pairs, 42 different drawings · the "box" is the whole page
The index box of a large drawing is the full scan. Such a view contains all the writing and the edges of the leaf. It lets a reader recognise the page, and it compares a page with a plant. Narrower plant boxes are already recorded for several of these:

| Drawing | Scan | Recorded plant box | Source |
|---|---|---|---|
| f1v | 4 | 420,360,2690,3630 | `shelf-study/matrix/SOURCES.md` |
| f3r | 7 | 815,190,2550,3610 | same |
| f37v | 74 | 1180,200,2730,3670 | same |
| f6v | 14 | 1100,590,2650,3690 | refs of S003 |
| f65r | 117 | 95,65,2470,3600 | refs of S008 |

**Fix.** Use these boxes. For the other pages have a separate cropper, who knows no claim, cut the plant after the lock by one written rule and cover the writing. Until then mark the rows "crop pending" instead of calling the page a box.

### 8. Serious · R032-01 and R038-01 · "no narrower box is recorded" is wrong
Only the roots of f45r and f90v1 are claimed, yet the whole pages are given. `analysis/visualize-roots/top-three.tsv` records the parts for exactly these pairs.

**Fix.** R032: scan 89, 1186,2557,2145,3521 (tubes), joined with 452,3224,1496,3595 (tapered tip) to 452,2557,2145,3595. R038: scan 166, 426,2588,2441,3660.

### 9. Serious · K014-01 and K015-01 · a compound claim tested as one, and a claim with no stated object
- **K014** says that the roots *and* the leaves share a design. One answer on two whole pages cannot show which half failed.
- **K015** says that "the bulbs correspond". The register states that the source does not say whether these are the hanging heads or swellings at the root. Whichever part a reader compares, the claim can be declared right or wrong afterwards.

**Fix.** Split K014 into K014-01 (roots) and K014-02 (leaves). For f57r recorded boxes are scan 113 903,2874,1778,3658 (root) and 790,1157,2061,1866 (leaves); f65r needs matching crops. Both must succeed. Turn K015 into "none", with the reason that the source does not locate the parts. A comparison of the blue heads may be kept as exploratory.

### 10. Serious · R018-01 and R038-01 ("plant or part"); R019-01, R031-01, R032-01 (root only) · part and plant are mixed
R018 and R038 claim "the same plant **or part**" but ask only "same part". A reader may answer no while the claim still holds through "same plant". R019, R031 and R032 claim one plant on the evidence of a root, show only that root (or should, see 8), and ask "same plant", which no root crop can settle.

**Fix.** Use one question for all five: "Do these show the same underground part?" Record that a yes supports the part only. The step to the whole plant stays *Insufficient evidence* unless other parts are compared.

### 11. Serious · K022-01, K029-01, K009-01, K027, K044, K052-01 · "one model" is not what these claims say
- **K022** claims one design running across an opened sheet. Two halves of one design do not repeat each other, so the true answer to "one model" could be no. The writer's own comment admits this.
- **K029** claims that the arches show a built basin wall. The rival is ornament on the rim. That is a question about what is drawn, and it can be true without any shared model.
- **K009** claims a repeated arrangement, **K044** a matching vessel form and **K052** a shared structure. K027 claims a shared design between a ceiling of streams and an arcade.

**Fix.**
- K022: ask placement readers whether any line, channel or row of figures meets across the join when both boxes are shown in sheet order, with other facing pages as foils.
- K029: use the plan's VQ19 on both pictures ("what fills the area between the two edges", "feet or capitals on arches"), and add a yes/no on whether the arches carry the wall.
- K009, K027, K044, K052: ask "Which picture has the same arrangement?" and keep "one model" as a second, separate question.

### 12. Serious · R001 (10 rows), R043, K010, K027, S003, S004, S005, S013 · no rule turns the pair answers into an answer on the claim
- R001 needs all five drawings to agree. The file does not say whether one failed pair out of ten refutes it.
- S013 reads "or", so three tries give three chances of success. S004-03 counts only "failing that".
- S003 and S005 name two books each. The record itself treats the Pavia and Bologna pictures of S004 as one design.
- R043 and K010 also claim a *changed order*, which no row tests.

**Fix.** Add a column `rule`.
- R001: all ten needed; a failed pair is reported as "this drawing leaves the set".
- R043 and K010: all three pairs needed. The order needs no reader; it follows from the left edges of the index boxes (F127, F128, F129 on f100r; F191, F192, F194 on f101v).
- S004: Pavia and Bologna count once, and Auslasser is a separate fallback claim.
- S013: any one of three, with the chance level corrected for three tries.
- S003 and S005: state whether one book is enough.

### 13. Serious · ten pairs asked twice, and drawings shown up to eight times
The same two boxes appear in R001-01/R002, R001-02/R003, R001-03/R005, R001-04/R004, R001-10/R006, R043-01/K010-01, R043-02/K010-02, R043-03/K010-03, K038/S061 and K048/S001. R014/K003, R018/K001, R025/K004 and R027/K006 repeat a pair with another crop. The poppy page f44v is used in 8 rows, f6r in 7, and f90r1, F153, F162 and f37v in 6 each. A reader who meets a pair again learns that it matters, and two rows may later be counted as two results.

Several rows are also one trial written twice, with claim and rival exchanged: R011/R030, R013/R020, R022/R036, R025/R026, R032/R040 and K050/K052.

**Fix.** Add `trial_id` and run each distinct trial once. Merge the exchanged rows into one trial with both partners as options, and read both claims from the points. No reader sees one drawing twice. Count each result once.

### 14. Serious · R014, R022, R032, R034, R036, R043, K009, K010, K053 and others · the box holds a second drawing and nothing marks the one meant
Parts of the index boxes that also belong to a neighbour's box:

| Row | Drawing | Overlap |
|---|---|---|
| K009 | F237 | 54 % shared with F238 |
| K053 | F231 | 41 % with F232, 31 % with F230 |
| R043, K010 | F127 | 44 % with F126, 38 % with F128 |
| R043, K010 | F129 | 50 % with F130 |
| R034 | F030 | 38 % with F031 |
| R022 | F240 | 36 % with F241 |
| R036 | F146 | 32 % with F147 |
| R032, R040 | F073 | 32 % with F078, 29 % with F072 |
| R013, R020 | F205 | 35 % with F206 |

F203's box also takes in 43 % of vessel V38, and F212's 27 % of V41. R011's small drawing lies largely inside the box of the other plant on f27r, and the two boxes of R029 overlap by 259 × 1,621 pixels. Only the comments of R029 and R043 mention an overlap. For F205 the register warns that the green blade may belong to F206, which is one of the features compared.

**Fix.** Add `mark_x,mark_y`, the centre of the drawing meant, and a mask that greys out the neighbours, set by the blind cropper. State in the trial: "Judge only the drawing at the mark." Put the ownership of the F205 blade to the placement readers first.

### 15. Serious · 15 trials with historical pictures · the name is legible in the crop
Names or captions stand inside the box of the claimed picture in K048/S001, K049, K050, K052, K053, S003-02, S004-01, S004-03, S008, S013-02, S013-03, K038/S061 and S070. Others show them in the rival (S005, S006, S004-02, S013-01). A reader can match by name or recognise the book. The comments record this, but no row says what will be done. In S004-03 the whole page is given, with a list of eight names for henbane beside the plant, although the comment measures the plant itself.

**Fix.** Add `mask_boxes` for every historical picture, made by a masker as for the deck. Where a caption crosses the plant, flag the row `caption-visible` and report it apart. Use 230,30,1400,2620 for S004-03 and mask the names at the upper right.

### 16. Serious · S039, and in part S061 · pairs exist but none is given, or a wrong reason is recorded
- **S039** is "none" because no single pair decides a line of descent. Its picture half, that Canon. Misc. 408 and LJS 46 share one picture tradition, rests on named and saved pairs: Canon views 18, 19, 20, 21 and 22–23 against LJS 46 PDF pages 68, 102, 51, 86 and 57 (`shelf-study/transmission/README.md`; page images `pages/ljs46/p-067`, `-101`, `-050`, `-085`, `-056`). The henbane pair has recorded boxes too (`sloane4016/0101.jpg` 235,38,626,336 and `canon408/0121.jpg` 290,161,990,676).
- **S061** says that scan 130 has no partner. The cited note names one, the Vatican bull wheel `BAV/0012.jpg`.

**Fix.** Add five "one model" rows for S039 with look-alikes from the same two books, and mark the textual half "not tested here". Correct the S061 comment. If the wheels are kept as an exploratory comparison, add the bull wheel.

### 17. Serious · K053-01 · the rival is left out by a wrong inference, and the box clips the plant
The comment leaves the rival empty because "f46r (H093)" is contradictory. The source settles it: `analysis/visualize-roots/top-three.tsv` gives, for drawing 231, H093 **f46v**, "Overlapping toothed leaves", scan 92, 970,1696,2350,2563. The folio is the slip, not the number.

The box 71,8,1040,1470 on `r-433.jpg` also cuts off the right-hand blade, which reaches about x 1095, while it keeps the painted border at the left.

**Fix.** Add the rival: ms, scan 92, H093. Use 130,8,1110,1470 for the historical plant and mask the two text columns.

## Minor

### 18. Minor · whole file · there are no catch questions
The file holds no pair with a certain answer, so a careless reader cannot be noticed here.

**Fix.** Add catches from pictures already in the file, checked by eye for this review:
- **Certain yes:** Pavia `0051.jpg` and Bologna `aldrovandi-153-24r.jpg` (three red flowers, three leaf pairs, a hand as root); Pavia `0046.jpg` and Bologna `omeka-original-070c…jpg` 95,55,430,410 (two red roots with faces).
- **Certain no:** Cotton `054.jpg` and Wellcome 336 `scan-024.jpg`; Belluno `belluno-029.jpg` and Pavia `0052.jpg`.

Mask their captions and keep these pictures out of the same reader's S004 and S013 trials.

### 19. Minor · S070-01 · the whole wheel hides the test
The claim is a copy of the Paris type, and what tells it apart is the run of dots per sector. The project has already recorded that this run fails. Whole-wheel resemblance is weaker evidence, and the Getty picture shows its sign and station names.

**Fix.** Mark the row exploratory. Mask the names and add as rival another saved mansion wheel, Vatican `BAV/0051.jpg` (f. 21r). Leave the dots per sector to the diagram counts, with no total given.

### 20. Minor · K019-01 · the recorded near rival is missing, and the numbers are untested
The register names f81r as the page with seven heads above but six below. It is the natural rival. "Seven above eight" is part of the claim but not of the question.

**Fix.** Add scan 147, 190,230,2040,3330 as rival. Send the heads per pool to the counts, and give no reader the numbers.

### 21. Minor · K044-01, K029-01 · rivals are saved but not used
**Fix.** For K044-01 use the second cup in the Chantilly spread, box 12300,5400,13040,6240 (converted from x, y, width, height in `canister-parallels/illumination/README.md`). For K029 use a bath with a plain front wall, Valencia `f4r.jpg` 180,550,940,1230.

### 22. Minor · K001/R018 and K006/R027 · different boxes for the same part
- The f18v root starts at x 712 in K001 and x 475 in R018. The narrower one may cut the left end of the bar, where the compared swelling stands.
- For the f90v1 leaves K006 stops at x 2300, while two other records run to x 2327 and 2356, so the right-hand blade tips may be lost.

**Fix.** Use 475,2495,2789,3743 on scan 36 for both rows, and 700,961,2360,2490 on scan 166 for K006.

### 23. Minor · R001-10/R006, R013, R029, R039, R041 · both drawings lie on one scan
Parchment tone, page edge and overlapping crops show that the two belong together, while a look-alike from another page does not.

**Fix.** Show all options in grey at one scale with the background evened out. Take at least two look-alikes from the same scan.

### 24. Minor · comment column · it holds the answers
Comments such as "R025 claims that pair" or "strong", and file names such as `david.jpg`, tell a reader the claim.

**Fix.** Keep `claim`, `source`, `comment`, the paths and the letters R, K and S out of every packet. Give neutral trial numbers.

### 25. Minor · the 16 "none" rows · they share one pid and do not say where the claim goes
"None" sixteen times cannot serve as a key, and a claim without a question must not slip to *Still plausible*. The order test, the castle trial and the archer tally are named in some rows. S039, S041, S042, S044, S054, S057 and S064 name no test and no status.

**Fix.** Use `none-S041` and so on, and add `goes_to`: the test that decides the claim, or *Not tested* or *Insufficient evidence* with the reason. Record for S037 and S044 that a yes on one of their single pictures does not support the whole tradition.

### 26. Minor · K055 and S004 · circular use of the Italian herbals
K055 is the claim that Florence, Pavia and Bologna share one set of pictures. The same books supply the known model pairs that set the threshold for every K and S row.

**Fix.** Set the threshold without the Bologna pictures, whose membership is the least certain, and report it with and without the Florence and Pavia pairs.

## Decisions on the objections

The revised questions are in `pairs-final.tsv`: 116 rows, of which 99 are pairs (84 distinct trials) and 17 are "none". The 14 columns had to stay as they were, so what the critic wanted in new columns now stands in the comment of each row: the trial number, the target (always a), the rank and the answers that agree, the rule, the crop, overlap and caption flags, and "Goes to" for a claim without a pair question. Every box and record named below was checked against the tables. Historical pictures were opened; no MS 408 image was.

| No. | Decision | What changed, or why not |
|---|---|---|
| 1 | Accepted in part | Each row names its trial and its target. No row is a two-picture yes/no question: it is the claimed option of a line-up of six with "none of these", worded as MQ1 to MQ4 of the plan and `TRIAL.md`. No look-alike or seed columns: the layout is fixed, and the look-alikes are picked by script after the lock. Look-alikes that the record names are in the comments. |
| 2 | Accepted | Thirteen of the 14 rows are flagged: a plain yes agrees with claim and rival, and only the particulars against threshold T and the convention check decide. R029, K048, K049, K053, S008 and S013 have the same kind of rival and got the same note. F087 is named for R031 and the other vessels of the two sheets for K039. K003 records that the direction is untested. The fourteenth, K022, left the pair questions (see 11). |
| 3 | Accepted | Every R row states its rank and which answers agree. In genus, group and family rows "close relative" counts and the name results of both drawings are required; R007 and R011 are included. R017 can end no higher than not contradicted. The type stays "same plant", because the file knows only three types. |
| 4 | Accepted | S061 is now "none": *Insufficient evidence*, with the number of places sent to the diagram counts. K038-01 stays as one exploratory trial that decides neither claim. |
| 5 | Accepted | Turned round so that a is the drawing with two recorded partners: R011, R012, R013, R021, R031, R036 and K003, and K006 for the same reason. The K003 target is the whole f37v plant, because F124 is recorded for its upper leaves. S003 now uses Marciana f. 221r (60,90,1245,1680) and Rome p. 498 (165,70,930,1168) as rivals, both boxed from the pictures. f16r moved to the new S003-03, with the Venice picture as target. Marciana 0543 is named as a look-alike, since there is one rival column. |
| 6 | Accepted in part | The rivals of R018, K001 and R019 are cut to their recorded roots, and the S008 rival is the whole plant (250,105,620,955). For R038 and K004 the recorded rival boxes are entered, but they hold one root arm and a few leaf pairs. No wider box is on record and the scans may not be opened, so both rows are flagged not ready until the blind cropper widens them. |
| 7 | Accepted in part | Recorded plant boxes are used for f1v, f3r, f6v, f65r and f37v. For f37v and f6v the box is the union of the recorded boxes, because the K003 refs place the lowest leaf pair out to x 2830, beyond the `SOURCES.md` box. The other 44 rows with a whole page keep the index box, as no plant box is on record, and are flagged "crop pending". Rows whose two options differ in crop are flagged not ready. |
| 8 | Accepted | R032 b is 452,2557,2145,3595 and R038 b is 426,2588,2441,3660; both are in `top-three.tsv`. The R040 rival uses the same f45r box. |
| 9 | Accepted in part | K014 is split into roots and leaves with the two f57r boxes, and both must succeed. No part box of f65r is on record, so both rows are flagged not ready. K015 is not turned into "none". It stays as one exploratory row on the whole drawings with its rule fixed now: a hit must name the rounded part, and a miss leaves the claim *Not tested*. That removes the freedom to choose the part afterwards and keeps the trial the plan lists. |
| 10 | Accepted | R018, R019, R031, R032 and R038 all ask "same part". Each says that a yes supports the part only. |
| 11 | Accepted in part | K022 is now "none" and goes to the placement readers. K029 asks "same part", meaning what is drawn, and names VQ19. K009, K044 and K052 keep the type "one model", the nearest of the three, but state that the answer on the same arrangement or form decides and the model answer is recorded apart. K027 is rejected: its own words are "shares a design". The reading of the overhang is sent to VQ19. |
| 12 | Accepted | The rules are written into the rows. R001: all ten pairs. R043 and K010: all three, with the order read from the index boxes. S003, S004, S005 and K027: pictures of one book family are one witness, and one row is drawn by seed (plan section 11). S004-03 is a separate fallback. S013 is two tries, since the two Pavia pictures are one book. K044: both needed. |
| 13 | Accepted | Rows with the same pictures share a trial number, exchanged rows included, so 99 rows are 84 trials. R022 and R036 stay apart because their targets differ. Each row lists the other trials that use one of its drawings, which may not go to the same reader. |
| 14 | Accepted in part | Overlaps of 20 % or more were computed from the index and `canisters.tsv`, in both directions, and written into 43 rows. The figures agree with the critic's. There are no mark columns: mark and mask are left to the blind cropper, as the objection proposes. The F205 blade goes to the placement readers first. |
| 15 | Accepted in part | Every row with a historical picture says "caption-visible" or "No caption", for each picture. S004-03 uses 230,30,1400,2620, which still holds the start of the name list. No mask boxes: the task says to hide nothing here, and the masker does that as for the deck. |
| 16 | Accepted | S039 has five "one model" rows, Canon. Misc. 408 against LJS 46, boxed from the pictures. Rule: four of five. The textual half is *Not tested* here. The henbane pair is the supplementary row S039-06; its recorded boxes hold the flowering spikes only. The bull wheel is named under S061 and K038-01. It gets no row, because the scan 130 box holds two wheels. |
| 17 | Accepted | The K053 rival is H093 f46v, scan 92, 970,1696,2350,2563, as `top-three.tsv` has it. The Rome box is 130,8,1110,1470; the picture confirms that the old box cut the right-hand blade. |
| 18 | Rejected | The file holds one or more rows per claim, and a row without a claim has no place in it. Trials with a known answer already exist in `design/pairs-deck.tsv`: 35 with a copy among the six, 32 with the same plant from another book, 32 with the partner absent. The four proposed pairs can be added there. |
| 19 | Accepted in part | S070-01 is marked secondary: the counts decide. The Vatican mansion wheel is named as a look-alike, not as rival, because the record names no rival picture. |
| 20 | Accepted | The K019 rival is f81r, scan 147, 190,230,2040,3330. The head counts go to the diagram counts. |
| 21 | Rejected for the rival column | Neither picture is a recorded rival of its claim: the second Chantilly cup is described beside V13, and Valencia f. 4r is recorded for f81v. Both are named in the comments as saved look-alikes, with their boxes. |
| 22 | Accepted | One box per part: the f18v root is 475,2495,2789,3743 in both rows, and the f90v1 leaves are 700,961,2356,2490, the exact union of the three records. |
| 23 | Accepted | The six rows with a and b on one scan ask for at least two look-alikes from that scan. Grey panels at one scale are what `tools/trials.py` already makes. |
| 24 | Accepted | Trials have neutral numbers. The pid, claim, source and comment columns and the file paths stay out of every packet. |
| 25 | Accepted in part | Every "none" row ends in "Goes to:" with the test or the status. S034, S037 and S044 say that a yes on one of their single pictures does not support the whole. The pid stays "none", as the task prescribes; pid and claim together are the key. |
| 26 | Accepted in part | K055 records that it cannot be supported by the model pairs that assume it, and that T is reported with and without the Florence and Pavia pairs. The Bologna part does not apply: the plan's model pairs contain no Bologna picture. |
