# Objections to counts.tsv

Checked without opening any photograph, crop or rendering of MS 408. All 398 rows were compared with `claims.tsv`, `PLAN-revised.md` section 9 and the verdict table, `AMENDMENTS.md`, `use-questions-baths.tsv`, `use-questions-cosmos.tsv`, `tools/ask.py`, `people.tsv`, `centres.csv`, `rings.py`, `layout.md`, `challenge.md`, `observations-one.md`, `crops.csv`, `pages.json`, `current/words.tsv`, `recorded-counts.tsv` and `index.csv`.

**What holds.**
- All 38 assigned claims have at least one row that is not a catch. All 12 wheels, the seven other diagrams and the 19 bathing pages have a recount.
- Every view lies inside its scan and every mark inside its view. The full-page bath views equal the sizes in `index.csv`. The panel limits on scans 123, 126, 156 and 157 equal the recorded splits.
- Every recorded head of a wheel lies inside the recount view of that wheel. The D014 marks are recorded heads of band 1.
- Page totals in the answer column equal `recorded-counts.tsv` and add up to 230.
- No question or option states a recorded total.
- Each of the 84 catches has one certain answer. The 27 "in a line of writing" boxes equal their source rows and have indexed ink above and below them.
- The expected answer has no fixed place among the options: it stands first in 21 of the 70 closed rows where it is one literal option.

**Totals:** 9 fatal, 28 serious, 10 minor. Fatal means that the rows named cannot be answered, or cannot decide their claim, as written.

## Fatal

### 1. Fatal · 87 rows that say "Using your list for Z001" (or another row number) · the reader never sees that number
`tools/ask.py` shuffles the rows, gives each a neutral number, and keeps the `qid` in the key. The question text still says "Z001". The reader cannot tell which list is meant. A dependent question may also come before its recount. Z057 (the doubtful Leo figure), S021 (the seventh small star) and B019 to B024 then prime the count they should follow.

**Fix.**
- Add columns `block` and `step`. Shuffle blocks, not rows, and keep the steps in order: recount first, closed questions after it, pointing questions last.
- Let the builder replace each `qid` in a question by the neutral number it assigns. Stop if any `qid` is left in the reader's sheet.

### 2. Fatal · B002, B012, B030, B040, B050, B064, B077, B087, B097, B107, B117, B127, B137, B147, B157, B167, B177, B187, B206 · the claim does not say that bodies are drawn whole
`answer_if_claim` for D173 (and D174 in B064) is "bodies are drawn whole inside the outlines, not cut off at a common level". Neither claim says this. The plan states that figures inside an enclosure are allowed in a body diagram. Organ pictures with fluid could also show figures cut off at a level. The claim can be true when the answer goes against it, on all nineteen pages. The comment itself calls the row weak.

**Fix.** Keep the rows, because the waterlines are needed, but take D173 and D174 out of the claim column and empty both answers. Label the rows "description, serves D154".

### 3. Fatal · S020 (D081) · the edge of the box runs through the stars to be counted
Box 5212,1285,5316,1388 is the extent of the recorded *centres*, not of the stars. Recorded centres lie on the top edge (5261,1285), the left edge (5212,1381), the bottom edge (5316,1388) and within one pixel of the right edge (5315,1315). A question about stars "inside box A" cuts at least four of the seven in half, and the corner marks are drawn over them. The count is decided by the box.

Two further faults:
- "List each by row (top, middle, bottom)" gives away the claimed layout of one above two rows of three.
- `answer_if_rival` "6 inside low–high" also covers a range of 6 to 7. That is the existing record, and it is no evidence for six.

**Fix.**
- Box A: about 5150,1225,5380,1450. Ask for the stars whose centre lies inside it.
- Ask for each star by clock position from the middle of the box, without rows.
- Low and high both 7 supports the claim. High 6 supports the rival. A range of 6 to 7 is undecided and goes to S021.
- Use the same wider box in S018 and S024.

### 4. Fatal · S025 (D094) · ink runs are counted, the claim is about inscriptions
The claim is 28 radial *inscriptions*. The question asks for "every separate ink run" along a radius. An inscription with one gap gives two runs, so a wheel with 28 inscriptions can give 30 or more. A fused pair gives fewer. "28 outside low–high" would then count against a true claim.

**Fix.** Ask: "List every place round the wheel where writing stands along a line pointing to or from A. Writing that stands one behind the other on the same line is one place. For each give the clock position and the number of separate runs." Decide D094 on the places.

### 5. Fatal · S027 (D102) · almost any wheel gives the claimed answer
The claim passes if *any one* kind of divider marks 4, 8 or 12 equal directions. The register already records four blue pairs and four green spokes, so the answer is known to agree. The registered rival, "an unidentified cosmological wheel", allows the same. The key also contradicts `use-questions-cosmos.tsv`, where 12 equal divisions count for the *rival* and four larger ones among 4, 8, 12 or 16 count for the claim.

**Fix.**
- Keep S027 as a plain recount with empty answer columns.
- Add one closed question: do 4, 8, 12 or 16 directions each carry their own short piece of writing or their own head, with four of them larger than the rest?
- Without such a pattern the row ends as *Insufficient evidence (same picture)*.

### 6. Fatal · S019 (D078) · the expected answer cannot occur
The claim answer is "at equal steps along one straight line or one arc". The sectors concerned are recorded with one star, two stars, a triangle (`challenge.md`, SE) and four. One star has no steps, two always lie on a line, and the triangle already contradicts the answer. The claim is about the *numbers* 1, 2, 3, 4 and says nothing about spacing. `use-questions-cosmos.tsv` marks D078 as the same picture on both readings.

**Fix.** Drop S019. Decide the numbers from S014. Give the inference "ordered count" the status *Insufficient evidence (same picture)* in the none row.

### 7. Fatal · Z005, Z006 (L151), Z078 (L152), Z064 (L153) · stars of the bands are joined in the same way
These rows ask whether the central star is joined to the central picture. L149 describes the stars of the bands as "at its hand or joined to it", in the same file. So "held or joined" is what a member of the series looks like too. The recorded rival of L151 says that a central star is the *thirtieth position of the sign*. A star joined to a fish's mouth can still be that position. The lines are on record as well, so the answer is known.

Z064's rival answer, "near the hand but not joined, as the stars of the bands stand by their figures", contradicts L149.

**Fix.**
- Decide on place in the series: is the star at the distance of a band, is there an empty place in the nearest band at its clock position, and does it have a piece of writing like those of the band places?
- Keep the line questions as description only.
- Verdict no higher than *Still plausible* (belonging by layout, plan section 12), unless an enclosure separates the star from the bands.

### 8. Fatal · B021, B022, B023 (L161) · height cannot separate head and band
The claim says a stack belongs with the head *and* the band to its left. The rival says it belongs to the band. A stack beside the band and above the head fits both. The record also fixes the answer. Patch 1 ends at y 1453 with its head at y 1500, patch 6 at y 1605 with its head at y 1615, and patch 10 at y 1674 with its head at y 1702. All three lie above the crown of their own head, so all three would count against a claim that does not deny it. "The heads of the row" also leaves open which head is meant, because the row slopes.

B024 cannot help: the record says no ink joins any patch, and the file scores that for neither side.

**Fix.** Drop B021 to B023. Keep B019 and B020 as counts. Give L161 a none row "same picture" for head against band. Only the rivals "writing fills the spaces" and "writing belongs to the scalloped edge" can then be weakened, by one patch per band with none before the first.

### 9. Fatal · B200 (D155) · the claim is tested on the rival's example
The figure at (981,3090) is the register's own example of a *leaning pose without purpose*. D155 makes no claim about it. The recorded answer is "no clear vessel", which the key scores against D155. The claim is true or false whatever is seen here.

**Fix.** Empty both answers and mark the row "comparison figure". Use it only to say whether the pose occurs without an object.

## Serious

### 10. Serious · B004 and the eighteen like it (D202) · hidden chests are counted as uncertain sex
The claim answer allows three figures in *any* other class over nineteen pages. One of those classes is "chest hidden or cut off". The record mentions half-hidden heads on f82r and f84r and figures on f75v that show only head or upper chest. The limit will be passed because of overlap, not because the sex is unclear. The comment postpones the needed share to "before the readers start", so the rule is not fixed.

**Fix.**
- Fix the rule now: only figures with a visible chest or groin count.
- Claim: breasts on all of them but at most three. Rival: no breasts, a beard or male genitals on more than one in ten. Between these: undecided.
- Report the number of hidden chests beside it.

### 11. Serious · B001 and the other page recounts (D202) · "about 230" has no tolerance
Each page is scored on D'Imperio's page number read from poor OCR, which is not the claim. For the section, nineteen ranges are added up. The sum of the highs less the sum of the lows can easily reach 30 or 40, so 230 will nearly always lie inside. The rival names no number.

**Fix.** Score the section only: both readers' middle values within 5 % of 230 (219 to 241) and the summed range no wider than 10 %. Page differences are reported, not scored. On f80r accept 16 or 17, since the rows read 17.

### 12. Serious · B002, B003, B004 and their repeats · groups will not match between readers
Readers make their own groups by "one enclosure or one coloured field, or one unbroken row". Two readers can cut f75v, f82r or f84r differently, and the letters then no longer agree. "Matched by place" has no rule.

**Fix.** Ask for the position of every head to a tenth of the page width and height. The script matches heads by nearest place and derives the groups. State that a figure under an arch or behind another belongs to the field it stands in.

### 13. Serious · B002 and its repeats · edge of an enclosure and surface of a colour are one answer
"Cut off by the edge of its enclosure or by the coloured field" joins a rim that hides the legs with a surface the body stands in. Only the second is a waterline. D154 needs the difference.

**Fix.** Ask for level and cause: a drawn rim in front of the body, the surface of a colour, another figure, or not cut off.

### 14. Serious · all recounts, and B002 to B004 · nobody cuts the enlargements
The comments promise "enlargements cut as a fixed grid over the view". `ask.py` makes one picture of at most 1,560 pixels per row. A bath page is then shown at 0.42 of its size, f69v at 0.40, f68r3 at 0.41 and a wheel at about 0.5. Fingers, breasts, threads to stars and short runs cannot be judged at that scale. "Cannot tell" would become the normal answer.

**Fix.** For every full-page or wheel view, add a fixed grid of overlapping tiles at original size, named by row and column. Say in the reader's instructions that lists are made on the tiles and checked on the overview.

### 15. Serious · 77 rows · instructions stand in the comment, which readers do not get
"Give the group letter and head number" (B005 to B008 and repeats) and "Give the clock position of the gap" (Z008) are only in the comment column. `ask.py` does not pass that column on. A "yes" on one of nineteen pages could then not be checked by the coordinator or compared between readers.

**Fix.** Move these sentences into the question.

### 16. Serious · Z001 to Z091 (D005) · no rule for the set, and the rival is misread
The claim covers ten signs together, but every wheel is scored alone. The rival is "*about* thirty places filled as space allowed". It does not predict that 30 lies outside the range, as the key says. On the record Pisces has 29, so the claim as worded fails on one sign whatever the others give. A wide range such as 27 to 33 also "contains 30".

**Fix.** Fix a set rule: how many of the ten signs need a range that contains 30 and excludes 29 and 31, for both readers, and what one exception does. Suggested: all ten for *Supported*. Nine with a clean 29 means that "each" is wrong and the row is *Weakened* as worded. Three or more signs outside supports the rival. Ranges wider than three do not count.

### 17. Serious · D011 rows and its none row · only one of two calendar alignments is tested
The key gives Pisces 31, which is March. The evidence cited in the claim is LJS 449, view 24, with 28, 31, 30, 31, 30, 31, 31 from Pisces. That starts in February. `sky/README.md` records both alignments. From February the expected totals change on every wheel but Leo. The none row skips scans 128–129, Gemini, Virgo and f73r as uninformative, and with a February start those are the wheels that expect 31.

**Fix.** Give both series in the key: from March 31, 30, 31, 30, 31, 31, 30, 31, 30, 31, and from February 28 or 29, 31, 30, 31, 30, 31, 31, 30, 31, 30. Score all ten signs. The claim is weakened only if both series do worse than a fixed 30. Delete the none row.

### 18. Serious · Z002 and the other star lists (L149) · a single exception decides
The claim answer is "one star to each figure, and no free star". The register records positions without a visible star, and the claim is held in spite of them. A lost or faint star would count against a true claim. The caption, or place in the ring, is the third part of the claim and is not asked anywhere.

**Fix.** Set the shares beforehand: at least nine figures in ten with exactly one star at the hand or joined supports the claim. More than one in five without a star, or with a star nearer to a neighbour, supports the rival. Add to the figure list "a short ink run at this place: yes / no / doubt". Without it the claim is tested in part only.

### 19. Serious · Z003, Z004, Z015, Z041, Z063, Z093 and repeats (D001) · each question tells the answer to the one before
- Z004 begins "Look at the animal or animals at the centre", and Z015 "What horns does it carry?". Both answer Z003. Z063 and Z093 say that a figure stands there.
- Z093 offers two kinds of bow among six objects, which points at the archer.
- Horns are asked only on some wheels, so the set of questions itself marks rams and bulls.

**Fix.** Ask the same block on all twelve wheels: (1) what stands at the centre; (2) for each living being its number, limbs, horns, tail and covering, with "not applicable"; (3) what is held, with one option "a bow or other shooting weapon"; (4) for an object, its shape. Merge the bow options.

### 20. Serious · D001 rows · parts of the claim are untested and some answers fit the rival
- *Scales* (Z070): "an object without any living being" is accepted for any object. No row asks for a beam with two pans.
- *Two fish and two crustaceans*: the number of animals and their opposite directions are not asked.
- *Lion* (Z055, Z056): four legs and no horns fit any quadruped. Ask for a mane or a tufted tail.
- *Couple* (Z041): empty hands fit the lovers of a May or June picture as well as Gemini.
- *Woman* (Z063): "nothing" is scored for the claim but is no sign of Virgo.
- *Archer* (Z093): a hunter with a crossbow is also a month picture.
- The *order*, which is the claim, appears only in a comment.

**Fix.** Add the missing features. Make "nothing held" neutral. Write the sequence rule into the key: which subject counts for which sign, which month cycle is the rival, and how many of the ten must agree in order.

### 21. Serious · Z075, Z076, Z077 (D002) · legs are left out, and the three features are not required
The none row drops the number of legs because claim and rival both describe four. `use-questions-cosmos.tsv` found the opposite: all six readable Scorpios have more than four legs, and pincers are not needed. LJS 463 draws a snouted beast with six legs and a curled tail. Pincers, a barbed tip and segments can all be missing on a true Scorpio, so three "no" answers would wrongly weaken the claim.

**Fix.** Ask for the number of visible legs. Six or more legs, or pincers, supports the claim. Two or four legs without pincers supports the rival. Tail tip and segments are description only. Delete the none row.

### 22. Serious · Z083 to Z085, Z097 to Z099 (D014) · two runs are not two values
One caption with a gap gives two runs. A caption at the waist and one at the head also give two. The gestation table predicts two *parallel series* that repeat at every place. Three places per wheel cannot show a series, and the absence of pairs is already in the register. Z086 and Z100 ask about "the band of figures" on wheels with three bands.

**Fix.** Ask along the whole of band 1: "does each place have one group of writing or two, and do the second groups always stand at the same side?", with the options one series / two series / varies. Mark the rows as re-observation. In Z086 and Z100 say "any band".

### 23. Serious · Z007 (L151) · the key contradicts the register
The register lists "only the upper star has a short adjacent run" as evidence *for* the claim. The key scores one star with a run as the rival's answer. The recorded observation would weaken a claim that cites it.

**Fix.** Decide beforehand what the run means. If a run marks a place in the series, take that item out of the claim's support and say so in the key. Otherwise score the row for neither.

### 24. Serious · Z008 (D006) · asked on Pisces only, and half of the rival is missing
Only this wheel gets a question about a gap, which tells the reader that a figure may be missing here. The rival also says that the thirtieth place was *replaced by the captioned central star*. On that reading there is no gap and the count is 29, exactly as the claim says. Two options, clean parchment and "something else that is drawn", have no meaning in the key.

**Fix.** Ask for gaps on all twelve wheels. Score "clean parchment" and "something else drawn" for neither. State that 29 with no gap does not separate the claim from the replacement rival.

### 25. Serious · Z057, Z058 (D007) · faint lines count as a figure, and the box cuts a head
- Z057 accepts "faint curved lines that could belong to a figure" for the claim. That is the existing record and the very thing in dispute.
- The recorded head at (1228,1345) lies 15 pixels above the lower edge of box 1190,535,1780,1360 and 38 pixels from its left edge. A reader who leaves out the cut head gives 2, which is the *rival's* answer.
- The third rival, 31 places, is not in the key.

**Fix.** Faint lines: undecided. Box: 1080,470,1850,1500, which still holds only the same three recorded heads. Ask Z057 after the recount. Add 31 to the key of Z052.

### 26. Serious · Z042 to Z044, Z080 to Z082, Z094 to Z096 (L147) · the rival gives the same answers
The rival is "a later addition *or separate group*". A separate group by the same hand has the same ink, the same size and clear space around it. Someone adding figures later in the blank margin would also keep clear of the writing. Only different ink or crossing lines can speak, and only against the claim. The register's own evidence, the same body, star and *label*, is asked for the star alone.

**Fix.** Make the "same" answers neutral. Add: "does each band-0 figure have a short piece of writing placed as with the band-1 figures?" and "is the space between band-0 figures the same as in band 1?".

### 27. Serious · S014 (D076, D078) · sectors are undefined, and the disputed cluster is removed by instruction
- `challenge.md` says the earlier counter found no continuous spokes and chose groups by the writing and by gaps. A sector "between two neighbouring bands of writing or lines" can come out differently. The lower left and left groups are the likeliest to be cut elsewhere.
- "Leave out the small stars of any tight cluster" settles the main dispute of D078 in favour of 1, 2, 3, 4. The question should not decide it.

**Fix.** Ask for every star, large or small, with its clock position, its distance from the centre in tenths, and its size class. Ask separately for the clock positions of the bands of writing. The script forms the sectors and gives the totals with the cluster as 0, 1 and all.

### 28. Serious · S004, S005, S010, S011 (D069) · only one disc of each pair is asked, and one-way evidence is used both ways
The claim has two parts: crescent is Moon, rayed head is Sun. Only the second is asked. If the other disc has no crescent the claim fails, yet nobody would notice. `use-questions-cosmos.tsv` also warns that LJS 463 shows the Sun as a crowned king without rays, so "none" is no evidence against the Sun.

**Fix.** Ask both questions about all four discs. Claim: rays on one and a crescent or part shading on the other, in both panels. Rival: a crescent or shading on both and rays on neither. "No rays" alone counts for neither. Delete the none row.

### 29. Serious · S034, S035 (D099) · the rival is another three-way division, not another shape
The T-shaped division is on record, so S034 will give the claim's answer. The conflict in the register is that this shape does not separate continents from another threefold scheme. S035 has no example behind it.

**Fix.** Mark S034 as a re-observation that can only weaken. Replace S035 by the orientation: which way does the half lie when the page is upright, and does each of the three parts hold its own writing? Cap the row at *Still plausible*.

### 30. Serious · S030 to S032 (D107) · "all alike" is scored against the claim
`use-questions-cosmos.tsv` records that LJS 449 draws the four seasons as four nude men, all alike, with nothing in their hands. So "all alike" and "none hold an object" can be true of seasons. "Half or more" in S032 has no source. "In two kinds" has no meaning in the key. Two faces and two backs already make two kinds.

**Fix.** Only a different object or task for each figure supports the claim. Everything else is undecided. Take turning out of S031.

### 31. Serious · F005, F006 (D119) · one option fits the claim but is not scored, one is scored wrongly
- "They run into the field above without an end of their own" is what towers *holding up* the sky would show. The key ignores it.
- `use-questions-cosmos.tsv` says not to use courses of masonry, because a cistern is drawn as a walled shaft. F006 scores them for the claim.

**Fix.** Score the first option for neither and say why. Move "courses of masonry only" to undecided. Windows, doors, battlements or a roof support the claim. An open rim, neck, lid or foot supports the rival.

### 32. Serious · F009 to F011 (D131, D133) · the rival is given the wrong picture, and the flask is not described
- F009: in the ages of man each figure also has something of its own. "All alike, or nothing held" is not the rival's prediction.
- F010, F011: height and gaze are asked, the shape is not. The register names flask shape and grip as the test. A bearded man in the Wheel of Life also holds up a round-bellied object, and a season figure may look at its cup.

**Fix.**
- F009: ask what each figure holds, as a list. Flowers, grain, grapes and fire or warm clothes support a season scheme. Other things are undecided.
- Add to F010: shape (round body with narrow neck / bowl / jug with handle / bag / other) and grip (by the neck / by the body / by a handle).
- Doctor: at face height or above, gaze on it, and round with a narrow neck, all three together.

### 33. Serious · F013 to F015 (D136) · the expected answers do not follow from readable winds
A figure at one corner is on record, so "at every corner" is known to be doubtful. Readable winds are either blowing heads or bent trees and clothes. The second kind is not asked. Readable elements are plain labelled discs or arcs, not "each different". Several options have no meaning in the key ("some corners", "alike in pairs", "from some").

**Fix.** Use the question already written in `use-questions-cosmos.tsv`: a head with lines from the mouth, or plants and clothes bent to one side. State what a head at some corners only means (undecided). Make F014 description. Say in a none row that "about seasons and weather" is not tested.

### 34. Serious · F001 to F003 (D115) · a sick person may lie with open eyes on bare ground
Open eyes, hands along the sides and nothing under the body are scored against "dead or very sick". None of them excludes sickness. Hands on the belly also fit the registered rival of a woman in labour. No released example stands behind these rows.

**Fix.** Score one way only: closed eyes, a shroud or a bier support the claim. Everything else is undecided. Without a readable picture of a sick or dead person on disk the row is *Not tested*.

### 35. Serious · B058, B059, B071, B072 (D173, D174) · the wrong feature is required, and f78r lacks the right one
`use-questions-baths.tsv` found that a body outline is *not* required, since the womb diagram in Wellcome MS 49 has none. "No such outline" is still scored against both claims. The feature organ pictures share is paired parts about a middle line. B059 asks this for f77v only. D174, the claim about f78r, never gets that question. In B072 a wavy rim is scored as an organ, but natural pools and springs have one too.

**Fix.** Outline present supports the claim, absent is neutral. Copy B059 to f78r and add "with one central vessel". Make B072 description only. The words "other tube scenes" in D173 are not covered: add B059 for the other pages with tubes, or say so in a none row.

### 36. Serious · B005 to B008 and repeats (D162, D163), B003 and repeats (D164) · one weak sighting on nineteen pages is enough
- *D163.* The plan requires a seat with an opening, heat or smoke below it, and a cloth or funnel. The rows score each alone, so any pot counts. "A narrow tube ending at the lower body" will be seen wherever a bather stands in a tube mouth, which is the rival's picture.
- *D162.* A stream at a foot occurs wherever water falls near a figure. A band round a leg is not bleeding.
- *D164.* "On some page" with 230 figures and two readers will give a chance hit. That the section treats gynaecology and sex needs the text.

**Fix.**
- D163: at least two of the three parts at the *same* figure, for both readers. Separate "stands in a wide opening" from "a narrow tube or funnel under a seated figure".
- D162: only a cut, a blade, or drops or a stream that *begins* at the skin of the foot or ankle. Pages with no visible foot are left out, not scored for the rival.
- D164: both readers name the same figure. The verdict covers the observation only. Record the direction of every held object, as in `use-questions-baths.tsv`.

### 37. Serious · B198, B199, B188 (D155) · resting on a rim counts as an action
"The hand touches its rim or top" is scored for the claim. A registered rival is "reaching for support while entering a pool", which gives the same answer. `use-questions-baths.tsv` accepts only a hand *inside*. "The figure that bends towards it" also tells the reader what to see.

**Fix.** Inside: claim. Rim: undecided. Write "the figure nearest the object at A".

## Minor

### 38. Minor · B196, B197 (L163) · the disputed gap is left to the reader
"Clearly wider than the gaps inside a run" is the judgement the register calls unsettled. "Some do" in B197 has no meaning in the key. The register says a new page is needed because the gaps here are used up.

**Fix.** Ask for every gap in each space in order of width, without a cut. Cap the row at *Still plausible*, exploratory. Score "some do" as undecided.

### 39. Minor · B186, B194, B195 (L162) · "uppermost group holds 12" depends on the grouping
Two heads are said to stand outside the bays. Under the grouping rule of B001 they may form groups of their own, and the top group then has 10. The six *written* bays are not asked directly.

**Fix.** Take L162 out of B186 and use B195 alone. Add "is there writing in this space?" to B195.

### 40. Minor · S003, S007 (D064, D065) · stars on a band limit
Recorded centres lie 8 pixels from the limit at 1960 (M40), 12 from 1625 (M24), 13 from 1625 (M25) and 20 from 1300 (M10). Such a star can be listed twice or not at all. A range of 28 to 30 satisfies both answer columns of S003.

**Fix.** Add: "A star belongs to the band that holds its centre; list each star once." Score a range that contains 28 or 30 as undecided.

### 41. Minor · Z025 to Z062 on scans 130 and 131 · parts of the neighbouring wheels are in view
Two to four recorded heads of the next wheel lie inside the views of Z025, Z032, Z039, Z047, Z052 and Z061. A figure at the edge could be counted for the wrong wheel.

**Fix.** Add: "Leave out figures that belong to another wheel at the edge of the view."

### 42. Minor · Z065 (L153) · the box holds a star of the inner band
Box 3875,1195,5105,1995 contains the inner-band heads at (4133,1374), (3960,1654) and (4991,1205), and the inner-band star at (4194,1242) recorded in `wheels.md`. "The star nearest the central figure" could be that one.

**Fix.** Ask for all stars inside the inner band of figures, by clock position and distance from A, and let the script pick.

### 43. Minor · catches on the wheel and star views · recorded places are marked, although the comment says they are not
The comments say "No heads are marked" and "No star is marked". The catches on the same view mark two or more recorded heads or stars. They do not give a total, but they show the reader where counted items are.

**Fix.** Put wheel and star catches on places without a head or star, or show them after the recount. Correct the comment.

### 44. Minor · the 27 "in a line of writing" catches · one fixed answer
All 27 have the same options in the same order with the second one right. After a few pages a careless reader passes without looking. None of the 84 catches tests counting.

**Fix.** Vary the order and let a third of the boxes lie in a drawing or on clear parchment. Run the recount form on two readable control diagrams with a known number, from `diagram-controls.tsv`.

### 45. Minor · D002, D014, D069, D102, D107, D119, D131, D133, D136, D155, D162 to D164, D173, D174, D202 · two sheets with different keys
The two `use-questions` files ask about the same claims with other options and other expected answers. `AMENDMENTS.md` B8 uses both. One claim could pass on one sheet and fail on the other.

**Fix.** Keep one question per feature. Where both exist, keep the version with readable examples and delete the other before the lock.

### 46. Minor · B001 and the other page recounts · mixed beings
Reader A of the earlier study notes a figure with a fish-like lower part on f79v. "Every human figure" leaves open whether it counts.

**Fix.** Add for all pages: "Mark a being that is only partly human as 'mixed' and list it."

### 47. Minor · S001 (D050, D054) · a tier B row outside the range, with a wording of its own
It says that later questions refer to it, but none does. "Six faces of each colour, in the order on record" leaves the order out of the key, so the script cannot score it.

**Fix.** Write the order R O R O O R R O R O R O, clockwise from just left of noon, into the key. Drop the sentence about later questions.

## Decisions on the objections

The revised questions are in `counts-final.tsv`: 557 rows, of which 193 are questions (38 of them recounts), 247 are enlargements, 84 are catches and 33 are "none". The 12 columns stayed as they were, so what the critic wanted in new columns stands at the head of each comment as `block=<recount>; step=1|2|3.`, and an enlargement is a row of kind `tile`. Every objection was checked against the tables it cites. No photograph, crop or rendering of MS 408 was opened, so every box and point comes from recorded coordinates or from a rule.

| No. | Decision | What changed, or why not |
|---|---|---|
| 1 | Accepted in part | No row number stands in any question or option; the check script stops if one does. A dependent question names its recount as "the RECOUNT of view V on this scan". Star lists, waterline, hands and sex marks are now parts of the recount itself, so nothing needs head numbers from another row. Block and step stand in the comment: 1 recount and enlargements, 2 closed questions, 3 pointing questions and catches. Not done: `tools/ask.py` still shuffles row by row. It had to stay unchanged, so the hand-out must be sorted by block and step before the lock. |
| 2 | Accepted | The 19 waterline rows are gone. Level and cause are part 2 of each page recount, as description that serves D154. Neither D173 nor D174 is scored on them. |
| 3 | Accepted | Box 5150,1225,5380,1450 in S020, S018 and S024; it holds the seven recorded centres and no other. Places are given in tenths of the box, without rows; a clock position fails for a star at the middle. Low and high 7 for the claim, high 6 for the rival, 6 to 7 undecided and on to S021, which is shown last. |
| 4 | Accepted | S025 lists places with the number of runs in each. D094 is decided on the places. |
| 5 | Accepted | S027 is a plain recount without a key. S028 is the closed question on directions with their own writing or head, keyed as in `use-questions-cosmos.tsv`; the numbers stand in the key only. Otherwise *Insufficient evidence (same picture)*. |
| 6 | Accepted | S019 dropped. The numbers come from S014; the inference "ordered count" has a none row with *Insufficient evidence (same picture)*. |
| 7 | Accepted | Part 2 of every wheel recount lists the stars that belong to no figure, with distance from the centre, circle line between, line, size and writing. A gap question gives the empty places. Z005, Z006, Z078 and Z064 are description or re-observation. L151, L152 and L153 end no higher than *Still plausible* unless an enclosure is seen. The rival answer of Z064 no longer contradicts L149. |
| 8 | Accepted | B021 to B023 dropped. B019 and B020 are counts; B020 also asks where each patch stands. B024 stays, because only a physical link could lift a layout row. None row L161: same picture for head against band. |
| 9 | Accepted | B200 is a comparison figure with both answers empty. |
| 10 | Accepted | Rule in the none row D202 and in each page key: only figures with chest or groin shown count; at most three without breasts for the claim, more than one in ten for the rival, undecided between. Hidden chests are a class of their own and are reported. |
| 11 | Accepted | Section rule in the none row D202: both readers' sums within 219 to 241, summed range no wider than 23. Page totals are reported, not scored. f80r: 16 or 17. |
| 12 | Accepted | Every head gets a tile and a place in tenths of that tile, finer than tenths of the page. The script matches heads by nearest place and derives the groups. The arch and behind rule is in the question. Readers still letter their groups, because the brief asks for answers per group; the letters are not used for matching. |
| 13 | Accepted | Level and cause are asked apart: rim or wall in front, surface of a coloured field, another figure, page edge or damage, nothing. |
| 14 | Accepted | 247 rows of kind `tile`, named `<recount>-r#c#`: for every view longer than 2,080 px a fixed grid of tiles of at most 1,560 px, which `ask.py` shows at full size, overlapping by 200 px or more. The recounts say that lists are made on the tiles and checked on the overview. |
| 15 | Accepted | The instructions to name the figure and to give the clock position of a gap stand in the questions. |
| 16 | Accepted | Set rule in the none row D005, as suggested: all ten, nine with a clean 29 or 31, three or more outside, ranges wider than three do not count. |
| 17 | Accepted | Both series are in the none row D011 and in the key of every wheel. All ten signs are scored. Weakened only if both series do worse than a fixed 30. The none row that left five wheels out is replaced by the rule. |
| 18 | Accepted | Shares fixed in the none row L149: nine in ten, and more than one in five. The figure list asks for the number of groups of writing at each place. |
| 19 | Accepted | The same three centre questions on all twelve wheels, in the same words: what stands at the centre, each animal by legs, front limbs, horns, tail, body, fins, mouth and facing, each figure by what it holds, each object by shape. One option for a shooting weapon. The old centre rows are dropped. |
| 20 | Accepted | Sequence rule in the none row D001: the feature of each sign, the labours of the months as rival, nine of ten for the order, three absent or two at work against it. Empty hands, a held star and a bow count for neither. |
| 21 | Accepted | Legs are asked. Six or more legs, or pincers, for the claim; two or four legs without pincers for the rival. Tail tip and segments are description. The none row D002 is deleted. |
| 22 | Accepted | One question on the whole of band 1 on scans 133 and 134, marked re-observation and keyed as in `use-questions-cosmos.tsv`. Z084, Z085, Z098 and Z099 dropped. Z086 and Z100 say "any band". |
| 23 | Accepted | Z007 is scored for neither side, and the comment says why. |
| 24 | Accepted | The gap question is asked on all twelve wheels. Clean parchment and "something else drawn" count for neither. The key says that 29 with no gap does not separate the claim from the replacement rival. |
| 25 | Accepted | Faint lines are undecided. Box 1080,470,1850,1500. Z057 and Z058 are step 3. The other rival, 31, is in the key of the Leo recount. |
| 26 | Accepted | The "same" answers are neutral in Z042 to Z044, Z080 to Z082 and Z094 to Z096. Writing at the band-0 places is read from part 1 of the recount. A new spacing question is added on each of the three wheels. |
| 27 | Accepted | S014 lists every star, large or small, with size class, and the bands of writing apart. The script forms the sectors and gives the totals with the cluster left out, as one and as all. Position is a tile place, from which the distance follows. |
| 28 | Accepted | One row per disc asks both questions on all four discs. Key as suggested; "no rays" alone counts for neither. The none row D069 is deleted. |
| 29 | Accepted | S034 is a re-observation that can only weaken. S035 asks which way the half lies and whether each part holds writing. Capped at *Still plausible*. |
| 30 | Accepted | Only a different object or task for each figure supports D107. Turning is listed in the recount and not scored; S031 is description. |
| 31 | Accepted | F005 and F006 are keyed as suggested. "Run into the field above" counts for neither, and "courses of masonry" alone is undecided. |
| 32 | Accepted | F009 is a list. F010 asks height, shape and grip. A doctor needs height, shape and gaze together. |
| 33 | Accepted | F013 is the question of `use-questions-cosmos.tsv`. A head at some corners only is undecided. F014 and F015 are description. The none row D136 says that "about seasons and weather" is not tested. |
| 34 | Accepted | One-way scoring. No released example of a sick or dead person exists, so the none row D115 sends the claim to *Not tested* unless one is released before the lock. |
| 35 | Accepted | Outline present for the claim, absent neutral. A new row on f78r asks for matching halves with a single central vessel. B072 is description. The none row D173 says that the other tube scenes are not covered: the record does not list them. |
| 36 | Accepted | D163 is one question per page: two of the three parts at the same figure, wide openings left out. D162 counts only a cut, a blade, or drops or a stream that begin at the skin; pages without a visible foot are left out. D164 needs the same figure from both readers, and the direction of every held object is in the recount. |
| 37 | Accepted | Fingers inside for the claim, rim undecided. "The figure nearest to it" replaces "the bending figure". |
| 38 | Accepted | B196 lists every gap by width; the script makes the cut. Capped at *Still plausible*, exploratory. "Some do" is undecided. |
| 39 | Accepted | L162 is out of the page recount. B195 asks whether writing stands in each space. |
| 40 | Accepted | Both sentences are in the questions of S003 and S007. A range that contains 28 or 30, or 58 or 60, is undecided. The script also assigns the band from the place. |
| 41 | Accepted | The sentence is in all twelve wheel recounts. |
| 42 | Accepted | Z065 dropped. The star is picked by the script from part 2 of the recount. |
| 43 | Accepted | Catches on wheel and star views were drawn again by a seeded script, 150 px or more from every recorded head, star or disc, and are step 3. The comments are corrected. |
| 44 | Accepted in part | The 27 catches on writing now ask whether writing stands on both sides of a run, with three right answers (11 both sides, 9 begins its line, 7 ends its line) and a drawn order of options. The counting controls DC02 and DC11 are named in a none row; they are not MS 408 scans and cannot go through `ask.py`. Rejected: boxes in a drawing or on clear parchment. No certain answer can be fixed for such a box without opening a photograph. |
| 45 | Accepted in part | Every key here now agrees with the readable-example version in the two use-question sheets and cites its row. The second question could not be deleted: only this file may be written. The coordinator must drop one of each pair before the lock. |
| 46 | Accepted | "Mixed" is in all nineteen page recounts and is reported apart. |
| 47 | Accepted | The order is in the key of S001. The sentence about later questions is dropped. |

Beyond the objections: rows without marks have an empty marks field, because `ask.py` skips a row whose marks are "-". Every closed question also offers "part not drawn", "cut off or hidden" and "drawn but unclear", with a clear or doubtful flag, as the plan asks.
