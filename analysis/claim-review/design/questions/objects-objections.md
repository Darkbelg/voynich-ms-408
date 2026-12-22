# Objections to objects.tsv and functions.tsv

Checked without opening any photograph, crop or rendering of MS 408. All 208 rows of `objects.tsv` and all rows of `functions.tsv` were compared with `claims.tsv`, `PLAN-revised.md` sections 0, 7 and 12, `AMENDMENTS.md`, `canisters.tsv`, `vessels.tsv`, `vessels-late.tsv`, `voynich.tsv`, `index.csv`, `words.tsv` and the notes named in the refs.

**What holds.**
- All 45 vessel boxes equal `canisters.tsv`, and all 22 look-alike boxes equal the refs of their claims. Every box is tied to the right V or X number.
- Every view and mark lies inside its scan, and every mark lies inside its view.
- Every tier A claim in the assigned range has at least one row or a stated reason. No tier A claim is silently missing.
- The bath and foldout boxes equal the notes cited. The 37 catch frames equal recorded ink runs, and each catch has one certain answer.
- No question names a proposed function, a plant or a V or X number.

**Totals:** 6 fatal, 20 serious, 8 minor. Fatal means that the rows named cannot decide their claim as written.

## Fatal

### 1. Fatal · O-V01 to O-V45 (V002 to V046) · a closed vessel with a lid is scored as a solid ornament
`answer_if_rival` lists "VQ2 closed top, **lid seam alone**, or knob, finial or spike only, and VQ9 not shown". A covered cup with its lid on gives exactly that answer and is a container. The claim is then true while the answer goes against it.

It also contradicts `functions.tsv`. V094 (covered cup) *requires* `VQ2 lid`, so the picture that supports V094 for V01–V18 would weaken V002–V019. Seventeen of the eighteen (all but V01) have a recorded knob, tip, spike, disc or cap, so this will happen often. Section 7 only says that a lid seam does not count as container evidence. It does not say that a seam is evidence for a solid.

**Fix.** Use three outcomes in both answer columns:
- *Container evidence:* open mouth with inner wall or far rim, lifted lid, VQ9 other than not shown.
- *Undecided:* separate lid with seam or overhang, any VQ16 code other than `none`, or a knob above a seam.
- *Rival:* top continuous with the body, VQ16 `none`, VQ9 not shown, no line across below the finial.

An undecided top gives *Insufficient evidence*, never *Weakened*.

### 2. Fatal · O-X01 to O-X18, O-X20 to O-X22 · neither expected answer fits the readings being compared
**The claim can be true when the answer goes against it.** The claim answer demands *no* container evidence. Several claims describe plant parts that are hollow or cup-shaped:
- X03 and X07 are cut or hollow stems, X17 is cut roots.
- X11, X12 and X13 are cup-like flowers with a "blank oval top" or "pale oval tops".

An oval with a visible far rim is what those drawings should show. They would fail for being drawn as claimed.

**The rival gives another answer than the one written.** For X02, X06, X10, X14, X16 and X21 the recorded rival is a bowl, vase, tub or cup *holding the plant*. Such a vessel is not "standing free". Its plant rises from the top, so VQ1 may read joined and VQ3 reads plant stalks.

**Fix.**
- Drop container evidence from both answers for the X rows, and decide on the lower end of the body.
- Claim: the outline of the body runs on without a closing line into roots, a stem or another plant part (VQ12 `continues` or `rootlets`).
- Rival: the body closes in its own bottom line, base or foot, whether or not a plant stands in it.
- Add one own question for all X rows: "Follow both side lines of the drawn body downward. How do they end?" Options: they meet in a closed bottom / they run on into strands or a stem / the strands start separately from under a closed bottom / hidden / cannot tell. "Under a closed bottom" decides nothing.

### 3. Fatal · L-01 to L-16 (V111) · the answer follows from the size of the vessels, and half of it tests another claim
**Almost any line would pass.** The test asks whether a block's first line falls between the top and foot of a lettered object. I compared the vessel boxes with the recorded ink runs of each panel. The vessels cover this share of the height over which there is writing:

| Panel | Share | Panel | Share |
|---|---|---|---|
| L-01 | .98 | L-09 | .46 |
| L-02 | .94 | L-10 | .07 |
| L-03 | .94 | L-11 | .73 |
| L-04 | 1.00 | L-12 | .73 |
| L-05 | .91 | L-13 | .70 |
| L-06 | .93 | L-14 | .91 |
| L-07 | .76 | L-15 | .74 |
| L-08 | .90 | L-16 | .63 |

In eight of the sixteen panels the share is .90 or more. With paragraph breaks placed independently of the vessels, which is the best rival, most blocks there would still "begin within the height of a lettered object".

**The converse is not claimed.** V111 says that a vessel stands where an entry begins. It does not say that every entry has a vessel. "One or more blocks begin where no lettered object stands" is therefore not against the claim, yet it is listed as the rival's answer.

**Fix.**
- Ask only for the position (pixel y) of the first line of every block. Do not show the letters.
- A script measures, for each vessel, the distance from its top to the nearest first line, and compares the median with 10,000 random shifts of the vessel column within the panel. Fix the threshold (p ≤ .01 over all panels) before the lock.
- Score vessels only. Report blocks without a vessel as a count.
- Say in advance what happens in L-10, with one vessel.

### 4. Fatal · Q-09, Q-10 (V125) · an inset lid gives the claimed answer, and the outcome is already on record
The claim is an open mouth, the best rival a lid. The claimed answer is "a smaller oval that sits lower than the outer one, with a band between them going down". A lid seated inside the rim, which the sheet itself offers as VQ16 `insiderim`, draws the same picture. The cited record says so: "A recessed insert or patterned cover could produce the same outline" (`voynich-ninja/vessels/reader-a.md`, section "Is there a lid?"). The rival's answer, a smaller oval *higher* than the outer one, belongs to the other rival, a box on top.

The same two notes already record the claimed answer for V37 and V38: a "green oval set low within a larger ellipse" with short lines running down from the rear arc, and "an inner oval below a higher rear edge" (`canister-parallels/workshops/README.md`). The rows do not say so.

**Fix.**
- Mark both rows "Recorded before", which makes them exploratory.
- State in `answer_if_rival`: "a higher oval speaks for a part on top; a lower oval is shared by an open mouth and an inset lid".
- Cap V125 at *Still plausible*, or give *Insufficient evidence (same picture)*, unless a reader reports a level or things inside (VQ9 `level` or `things`).

### 5. Fatal · Q-06 (V128) and Q-22 (V129 on V44) · the words point at the wrong part
Both questions find the part by "below the narrowest point of the object". The record puts the narrowest point elsewhere:
- **V09.** The lower red cup is followed by a "thin stem, ring foot, low plinth" (`vessels.tsv:10`; `silhouettes/README.md`, no. 9: "drum tapering into thin stem and low plinth"). Below the narrowest point lies the plinth, not the lower cup.
- **V44.** A "second thinner shaft" runs below the lower drum to a splayed foot (`claims.tsv`, V045; `paired/README.md`). Below it lies only the fan of feet. A reader would judge the feet, find no oval, and count against the claim.

V01 (Q-21) has both a narrow neck and a ringed stem, so the same phrase is uncertain there.

**Fix.** Mark the part with a point and never describe it by its narrowness.
- V44: B 532,1065. V45: B 619,2431. V42: B 430,1303. These are the centres of the lower bodies measured in `canister-parallels/paired/README.md`.
- V09 and V01: let the blind cropper set a point on the second wide body from the top, before the lock.
- Wording: "the wide section that contains point B".

### 6. Fatal · Q-01 to Q-04 (V074), and its two rows in functions.tsv · a single vessel gives the claimed answer
The claim answer is a line across the body at every change of width, with the upper part set in or overhanging. The best rival is one vessel with a neck and shoulder. A turned or thrown vessel with a ring at the shoulder shows just that. Bands or rings are already recorded at the steps of these objects: V37 and V38 a "heavy shoulder ring or ledge", V34 "collars" and "successive small steps", V19 a band with "little wall offset". The answer is thus nearly certain to favour stacked boxes, although the project's own judgment from the same drawings is a single profile.

VQ4 `tiers` has the same fault: "stacked tiers narrowing upward" describes both readings.

**Fix.**
- Ask what separate boxes require and one vessel does not: "At this step, are two closing lines drawn, one for the bottom of the upper part and one for the rim of the lower part, with a strip of the lower part's top face between them? Is the upper part shifted to one side of the middle of the lower part?"
- Claim: two closing lines at a step, or a sideways shift. Rival: one shared line, or a ring that runs round both parts.
- A band alone decides nothing. Remove VQ4 from V074.
- Test the wording on the Augsburg shelf (`canister-parallels/workshops/originals/wellcome.jpg`) and on withheld albarelli.

## Serious

### 7. Serious · sheet items VQ2 and VQ5, with V078, V093 and V094 in functions.tsv · one answer is allowed where two are true
"Separate lid with seam" and "ends in knob, finial or spike only" both fit a lid with a knob. The V094 and V093 rows require `lid` and exclude `knob`, so the commonest covered cup can fail by the reader's choice of option. VQ5 has the same fault: "separate feet" and "stem with spreading foot" both fit V01, V02 and V06, which have a stem *and* feet.

**Fix.** Make VQ2 and VQ5 multiple choice, and read the finial from VQ17 only. Remove `knob` from the excluded codes of V093 and V094 and from the required code of V078. Say how `feet` counts for V094.

### 8. Serious · functions.tsv, all profiles · the table does not state how its rows combine
- "Either suffices" for V093 (VQ17 or VQ18), V095 (VQ7 or VQ8) and V129 (VQ2 or VQ9) stands only in the prose. A script would demand both.
- No rule says how many members of a group must fit: V070 and V072 cover 23 objects, V094 18, V095 22, V093 and V074 four each. The claims say "some vessels" (V093) or all of a group (V070, V094).
- V129 lists VQ2 `open lifted` and VQ9 for the whole object. The upper mouth alone would satisfy them, though the note admits that the sheet does not look at the lower drum.
- The codes `seam-setin`, `seam-overhang` and `unbroken` are not in the key. Neither is a code for "cannot tell".

**Fix.** Add the columns `logic` (all / any, with a group letter) and `members_needed`. Suggested: "some" claims need one member that meets every row; group claims need two thirds, and are reported per object. Delete the VQ2 and VQ9 rows of V129. Add the missing codes to the key.

### 9. Serious · V078 (candlestick) · the profile is known to fail true candlesticks, and only one object is tested
The row itself says that a drawn socket "would be coded open and count as container evidence". Section 7 requires a socket *or* a spike; the file requires a spike and the knob code. V45 is recorded with a "brown oval" on top, so its result is fixed in advance.

The claim says *some* of V01–V45. "Candlestick" is also the first-named rival for V15, V18 and V44, but `O-V15`, `O-V18` and `O-V44` do not carry V078.

**Fix.**
- Add a question: "How wide is the opening or top against the widest part below it?" Options: under a third / a third to two thirds / more / no opening. The recorded Mamluk socket is about a third of its base.
- Let a socket under a third, or a spike, count for V078.
- Add V078 to the claim column of O-V15, O-V18 and O-V44. It costs no reader time.
- Until the profile passes on withheld candlesticks, V078 is *Insufficient evidence (no usable profile)*.

### 10. Serious · V092 (Q-05 and the VQ9 row) · contents are taken for transparency
VQ9 `things` is required, but V09's dots may be "ornament, openings or contents", and things can also be seen through an open mouth. Q-05 is the better test but has its own gap. If two vessels stand one behind the other and the draughtsman draws both outlines through, the rival gives the claimed answer.

**Fix.** Drop the VQ9 row. In Q-05 score "both outlines run on" as *for transparency or an uncorrected overlap*, so that it can lift V092 no higher than *Still plausible*. "One outline stops" counts against. State that "and a few others" in the claim's subject names no object and is not tested.

### 11. Serious · V070 and V072 · the same narrow top is a neck in one profile and a lid in the other
Both profiles hang on whether the narrower upper tier is coded as "neck and angular shoulder" (VQ14) or as a lid (VQ16). A reader has to interpret it to answer. The claim's own evidence includes a wooden jar "with lift-off upper part" and a "step below rim as lid seat". A turned box shown without its lid gives VQ16 `none` and an angular step, which this file scores as an albarello. V072 can then be true and fail.

The deciding foot measure is also on record: "drawn base wider than body, albarello foot narrower" (V070, conflicts).

**Fix.** Ask neutrally, for the narrower upper section: is it closed below by its own line; how high is it against the body; does the top show an opening? Make VQ16 `none` undecided for V072. Mark VQ15 "recorded before" in both profiles. State that the pair can separate drawn profiles only, never clay from wood.

### 12. Serious · Q-05 to Q-22, S-06, and V070, V078, V093, V095 in functions.tsv · recorded outcomes are not flagged
The S rows mostly carry "Recorded before". Others with an outcome on record do not:

| Row | Recorded where |
|---|---|
| Q-06, Q-07 (V128) | V09 is "one continuous central support" with shared side pieces (`shelf-study/vessels.md`) |
| Q-08 (V124) | V19's oval "looks like a surface available to write on" (`reader-a.md`) |
| Q-09, Q-10 (V125) | objection 4 |
| Q-11 to Q-14 (V123) | "a greenish oval inside a pale rim" on all four of scan 175 (`reader-b.md`) |
| Q-19, Q-20, Q-22 (V129) | profiles and widths in `silhouettes/README.md` and `paired/README.md` |
| S-06 (V247, scan 136) | "upper border with rounded projections" (`garda-context/observations-one.md`) |
| V093 | "no clear cross or hinges drawn" |
| V095 | "no side pipe or separate receiver" |

By sections 0 and 12 such a test is exploratory and cannot give *Supported*.

**Fix.** Add a column `recorded_before` (yes / no / partly, with the source) to both files and fill it for every row. Do not leave it to the comment.

### 13. Serious · O-V09, O-V19 to O-V43, and VQ1 in all O-V rows · the rival column does not match the recorded rival
- **O-V19 to O-V43 (except O-V32).** The best rival is "row marker or imaginary ornament". A row marker may be a perfectly drawn open jar. Container evidence excludes a solid block, not a marker.
- **O-V09.** The rival is two vessels on one support. Two vessels are still containers, so "container evidence" agrees with both. VQ8 "shared support" asks about *another* object, while the single frame A declares everything inside to be one object.
- **O-V32.** "Overlapped" counts for the rival. V32's leaf contact is recorded, and contact does not make it a plant.
- **All rows.** The claim needs VQ1 "stands free". Contact or crossing by a neighbour is recorded for V15 (root of F055), V29 (leaf of F131), V31 (blades of F149), V32 and V44 (green leaf). They could fail for that alone.

**Fix.** Write in the comment of V020–V044 (except V033) that only "drawn as a container, not a solid" is tested and that the marker half is *Insufficient evidence (needs the text)*. Move the two-vessel rival from V010 to V128. Accept "overlapped without joining" as free in every V row, and drop it from the rival of O-V32.

### 14. Serious · K-01 to K-37 · constant answers pass, and nothing is learned about reading a drawing
All 20 inside/outside catches have the answer "outside". All 7 left/right catches have the answer "right". A reader who always says "outside" and "right" passes 27 of 37 without looking. The rest are 7 times C and 3 times B. Every catch can also be answered from the two drawn frames, so none shows that a reader sees ink or a drawn part correctly.

**Fix.**
- Balance the answers: about ten "wholly inside" and at least three "left". Frames inside vessels can be taken from `inscriptions.tsv`, for example 342,1307,499,1403 in V20 and 2910,583,3037,638 in V36. For "left", set frame A on an object and B on a run to its left, as K-18 does.
- Add 8 to 10 catches on the sheet itself, taken from historical objects whose parts are beyond doubt and which are kept out of the scored controls: an open jar, a cup with a separate lid, a pricket candlestick, a root with rootlets. Fix the certain items per picture (VQ2, VQ5, VQ12, VQ17).

### 15. Serious · N-01 to N-12 (V001) · known repeated strips and X19 would break the count, and "no repeated view" is testable
The last row says that "none a repeated view" has "no visible test beyond the census". The record gives two repeats with coordinates (`shelf-study/vessels-late.md`, "Repeated edges"):
- scan 179 at 182,1660,305,2350 repeats the left side of V31;
- scan 181 at 520,230,700,350 repeats V36.

Both lie wholly or partly inside the census views N-09 and N-11. A careful reader will list them as extra objects. They also show in the views of O-V35 and O-V42. Plan section 8 names V44 as a third case.

"Nothing added" fails as well if both readers list X19, which is recorded as free-standing. Section 7 gives X19 a separate rule. The census also asks for *made objects*, so an added block or tool is no container.

**Fix.**
- Let readers record "whole or cut off at an edge" for each object.
- Before comparing, the script sets apart the two strips and the X19 box, and reports them.
- An addition counts against V001 only after it goes through the VQ sheet and shows container evidence.
- Add two repeat questions of the PQ5 kind for the strips. Look up the V44 strip in the block 2–8 list.
- The views leave out the left 428 pixels of scan 162, 536 of 178, 597 of 164 and 323 of 180. Show the whole scan, or say why the margin cannot hold a drawing of this section.

### 16. Serious · O-X04, O-X05, O-X06, O-X12, O-X13, O-X16, O-X18 · the view cuts off the join that decides the row
The X rows turn on whether the body continues into a plant. The views end before that place:

| Row | View ends at y | Plant continues to y (`voynich.tsv`) |
|---|---|---|
| O-X06 | 2389 | 3761 (record: two lines run on to the root) |
| O-X12 | 1897 | 2237 (stems join below) |
| O-X13 | 1808 | 2330 (stalks join below) |
| O-X16 | 2860 | 3538 (swelling divides into roots) |
| O-X18 | 3266 | 3397, and 764 px further right |
| O-X04 | 3527 | 3761 |

For O-X04 and O-X06 the plant's box is that of the whole large drawing (H121, H122), so its lower edge is an upper limit.

For O-X05 the claim is a *pair* of heads. The second, at 3180,1440,3720,2150, lies outside the view (3827,7,5233,1338). The comment notes the omission, but half the claim stays untested.

**Fix.** For X rows take the union of the 60 % margin and the plant's box, or for H121 and H122 the box extended to the root. Give O-X05 the view 2962,0,5379,2400 and a second mark B.

### 17. Serious · O-X01, O-X03, O-X07, O-X12, O-X13, O-X15, O-X17, O-X22 · one sheet is asked of several bodies
The claims concern "two rims", a "group of jars", "seven oval ends", "two cups", "three cups", tubes and "three vessels". The sheet asks about "the object". Two readers may describe different members, or the group, and then disagree for no reason.

**Fix.** Add to these rows: "Frame A holds several similar bodies. Answer for the one nearest its centre, then say whether the others differ in VQ1, VQ2 or VQ12."

### 18. Serious · O-C01 to O-C06 (V135) · the rows show the total, the marks are ambiguous, and "like those of the plant pages" is not tested
- All six rows share one view. The six points together give away the number, which is the record's count and separates the claim from the rival "seven lampstands".
- The points 4050,3270 and 3945,3130 lie only 175 pixels apart. "The upright object whose top lies nearest point A" may be read differently. The source calls them "swellings or partial swellings", with blue covering parts of two.
- The rival, a tower or column, is only "no container evidence". A covered vessel gives the same answer (objection 1), and a tower's own marks (door, window, battlement, roof) are not asked.
- The likeness to the vessels of the plant pages is part of the claim and has no question.

**Fix.**
- First let two other readers list all upright objects in 3530,2650,5200,4090 without marks. Then ask the sheet with an outline set by the blind cropper.
- Add: "Is any opening such as a door, slit or window, a battlement or a roof drawn on it?"
- Add one matching trial of an object against vessels and medieval towers, or state that the likeness is not tested.

### 19. Serious · Q-19 to Q-22 (V129) · a closed lower vessel counts as a pedestal, and the missing-coordinates note is wrong
The shaft stands on the lower drum, so an opening there would be hidden or absent even if the drum is a receptacle. "No oval" and "a cover with a seam line" are both listed for the pedestal. A cover with a seam suits a receptacle better.

The summary row says that no point is on record for the lower section of V45 or V44. `canister-parallels/paired/README.md` gives the widths of the upper body, link and lower body with their heights for V42, V44 and V45.

**Fix.** Opening, or cover with a seam: for the claim. Plain oval or no oval: undecided. For the pedestal: a drawn feature of a support, such as an openwork wall, an arch or an open underside. Without one the row is *Insufficient evidence*. Use the points in objection 5 and correct the note.

### 20. Serious · Q-11 to Q-18 (V123) · eight questions that cannot give a verdict
Section 7 lists V123 as *Insufficient evidence (needs the text)*, so no answer changes the row. The question also leads: it speaks of "the coloured oval" and "the outer line". The recorded "greenish oval inside a pale rim" on V19–V22 points to "yes, all round", which "decides nothing". An empty opening with a painted inside gives the claimed answer too.

**Fix.** Drop the rows, or keep them as exploratory and say so in `kind`. If kept, ask openly: "Describe the lines and colour of the oval at the top, from the outside in." Q-11 repeats what Q-08 asks of the same oval, so give the two to different readers.

### 21. Serious · Q-08 (V124) · the options overlap, and a simply drawn mouth counts as a lid
"A flat oval with a single outline and nothing inside but colour or ink marks" is scored for the closed lid. An open mouth in a rough drawing looks the same, and the project's notes keep mouth, contents and cover open for V19. "Tilted or lifted off the body" is assigned to neither side, though it shows a lid. The third and fourth options can both be true. "Like the inside of a wall" tells the reader what the line means. The same observation is taken twice, here and in VQ2.

**Fix.** Split it: (a) lines inside the oval: none / a second line along the far side / a second line all round; (b) lines under the oval: none / a seam line / an overhang. Claim: seam, overhang or lifted oval. Rival: second line along the far side only. A single flat oval is undecided. Count it once with VQ2.

### 22. Serious · S-03 (V245) · the view hides the line that contradicts the claim, and the rival is not the recorded one
The claim is "one tube from the top" and two at the right. Its recorded conflict is a thin line *entering at left* (`report.md`; stream at 1079,1722). The view starts at x 502, so a reader cannot say whether that line reaches the page edge. No outcome is set for "one at the top, two at the right, one at the left".

The best rival is "built arcaded pool", which can have the same tubes. The rival column only negates the claim. "Bathtub", "fed" and "drained" are untested, as the notes say, so at most one part of a compound claim is decided.

**Fix.** Set the view to 0,0,2841,2500. Add the outcome: a further tube at the left weakens "fed by one tube". Limit the verdict to "one tube at the top and two at the right edge", and give tub against pool *Insufficient evidence (same picture)*.

### 23. Serious · S-04 to S-07 (V247) and S-08, S-09 (V248) · medieval rock may be drawn as regular scales, and colour is left out
- **V247.** The record already describes the form on scan 153 as a "scale pattern" and "scalloped canopy". S-04 scores regular units for the roof. Whether medieval artists drew rock in rows of scallops is just what needs checking, and "plain" has no outcome.
- **V247, compound.** "From which water enters the bath" is only covered through V248, and for scan 153 alone. Scan 136 has ten recorded paths to ten heads and no question.
- **V248.** The main evidence is "blue among the wavy lines". No question asks for colour. In S-09 a canopy tassel that hangs to a hand counts as water. In S-08 "straight parallel lines" (the recorded rival "rays") and "a single line" have no outcome.

**Fix.**
- S-04: score only after two withheld rocks and two withheld canopies are described with the same options. If rocks show rows, drop the row.
- Add to V248: "Is there blue between or on these lines, and does it join the coloured area below?" (VQ19 of the plan). Claim: wavy open lines *and* blue. Rival: closed outline or no colour. Rays: straight lines.
- Move S-09 to support only. Endings at hands decide nothing.
- Add S-08 and S-09 for scan 136, view 40,700,2680,2310.

### 24. Serious · S-11 to S-13 (V250) · the rainbow's own feature is not asked, and an arch with coordinates is skipped
The rival is a rainbow. What speaks for it is a band of several parallel stripes in different colours, recorded as "concentric coloured bands". No question asks for stripes. A tube that dips into the pool "sinks into a coloured area with no drawn end", which is scored against the claim although the claim places the tubes in the pool.

The claim names two arches on scan 150. Only the larger is asked. Point C marks the smaller one but is not mentioned in the question. The upper arch of the same scan is left out for lack of a box, although it has two points of the same kind (2016,347 and 2359,494).

**Fix.** Add: "How many parallel stripes does the band have, how many colours, and do they run its full length?" Make "sinks into the coloured area" undecided. Ask S-11 and S-12 again for the band between B and C, and for the band above 2016,347 and 2359,494, view 1416,0,2821,1094.

### 25. Serious · V128, V244, V247 to V253, V257 · no rule for answers that disagree, and some rivals share the claimed answer
These ten claims have two or more different questions, and none says what a split means. In V251 the record already predicts one: no spray (S-14, against) and a band joining the side (S-15, for).
- **V244 (S-01, S-02).** The question calls the shapes "arches", the claim's word. "A common base line" has no outcome. Openings cut in a tub wall also leave piers between them.
- **V251.** A cup with a figure in it and a band at its side is still possible, so S-15 alone cannot support a fountain.
- **V253 (S-18, S-19).** The claim is a tub "like the *hooped* tub". "Upright lines, with or without bands" hides the point on which the likeness fails, and a round built basin also has a curved base and upright divisions.
- **V257 (S-20, S-21).** F.md records six different ends and "no clear leaves or branches". None of the recorded ends is assigned to either reading, so the likely answer decides nothing. Cross bars without windows suit towers too. "Enclosed" is not asked.

**Fix.** Add a column `rule` per claim, for example "for the claim only if both agree; one for and one against gives *Insufficient evidence*". In S-01 and S-02 say "small round-topped shapes" and score the base line as undecided. In S-18 separate bands from no bands and make "no bands" a partial match. Mark V257 exploratory and add: "Does one line run round both panels, with a gap or gate?"

### 26. Serious · V246 · left without a question on a wrong ground
The row says that the record "holds no coordinates in MS 408 for the objects named". It holds points beside them. `grounding/readers/figures-a.tsv` and `figures-b.tsv` have scan 152 at 1170,1160 ("round green body with spout", "between striped cylinder with legs and left green globe") and 2354,2633 (green branched tube), and several tubes on scan 140 (for example 980,207 and 1850,175). The file accepts such points for V250.

**Fix.** Write one question for scan 152 around 1170,1160 with a 600 px margin: "How do the round green bodies near point A end: in a stem or leaf, in a tube with a rim, or closed?" Do the same for the swellings on scan 140. State scan 144 as not located. If no withheld examples of both readings exist, use the status *Not tested (no readable example on disk)* and give that as the reason.

## Minor

### 27. Minor · O-X19 (V065) and O-X09 (V055) · the rival's marks are not what the rival predicts
- **X19.** The rival, a solid block, "requires" VQ12 cut face. The sheet offers that under *evidence of being a plant part*, so nobody would tick it for a mineral. A closed box without a visible seam gives the block's answer. The record already says "no stem, mouth, rim or foot".
- **X09.** The rival, a tool, "requires" a symmetric form. A hooked tool is not symmetric.

**Fix.** X19: plain faces without a seam are undecided; mark as recorded before. X09: drop VQ11.

### 28. Minor · sheet headings and options · some words tell the reader what is at stake
VQ12 is headed "Evidence of being a plant part". VQ2 speaks of an "inner wall". "Lid", "neck", "foot" and "finial" are asked of roots and flowers as well. S-12 and S-14 presuppose "either end" and a "bowl-shaped part", which is acceptable.

**Fix.** Head VQ12 "Where the outline goes" and VQ2 "Upper end". Say in the instructions that every item is asked of every drawing and often does not apply.

### 29. Minor · S-16, S-17 (V252) · the number of lines is given
"Two lines come in at the top" states part of the claim, and "one section on each line and no more" is the rival's count. Sections that some lines pass and others do not have no outcome.

**Fix.** "List every line that comes in at the top of frame A, and every short thick section on it." Make the mixed answer undecided.

### 30. Minor · V095 in functions.tsv · the claim covers three kinds of equipment
Fermentation and grinding are part of V095, but the table can test only a spout or tube. A sublimation vessel, the parallel recorded for V17, has neither.

**Fix.** Give the verdict to "distillation or furnace gear with a spout or tube" only, and list the rest as *Not tested*.

### 31. Minor · O-V rows · margins are uneven and neighbours fill the view
The margin is 60 % of the geometric mean of width and height. That gives 75 to 117 % at the right side and 16 to 48 % above and below, partly through clipping at the page edge. In 11 views more than 45 % of another vessel is visible.

**Fix.** Keep the size but grey out other recorded vessels at 50 %, except where contact is recorded (V04/V05, V15, V29, V31, V32, V44).

### 32. Minor · Q, L, N and O rows · the same reader could see the count or meet a question twice
The letters A to D in the L rows show how many vessels each panel is thought to hold. Q-06, Q-08 and Q-19 repeat sheet items for the same object.

**Fix.** Record a `reader_group` per row. Census readers see no other row. L and Q rows go to readers who have not done the sheet for that object.

### 33. Minor · all closed questions · fixed order of options
The eight V123 rows, the four V074 rows and the four V129 rows each keep the claimed answer in one place.

**Fix.** Shuffle the options per item and per reader by seed, with "cannot tell" last. Store the order.

### 34. Minor · columns claim, answers, source and comment · they hold the answers
Comments such as "Cross bars are recorded" and the qid letters V and X would tell a reader the claim.

**Fix.** Build packets only from `scan`, `view`, `marks`, `question` and `options`, with neutral numbers in random order.

## Decisions on the objections

Each objection was checked against the records it cites, without opening any photograph of MS 408. The result is `objects-final.tsv` (239 rows) and `functions-final.tsv` (77 rows). The column layout is unchanged, so what the critic asked for as new columns is in tagged text: `recorded_before`, `readers` and `rule` at the start of each comment, and one `rule` row per claim in `functions-final.tsv`.

| No. | Decision | What changed, or why not |
|---|---|---|
| 1 | Accepted | O-V rows have three outcomes. A lid seam, a lid code or a knob above a line is undecided and gives *Insufficient evidence*, never *Weakened*. |
| 2 | Accepted | X rows are decided on the lower end of the body (new sheet item VQ20) and no longer on container evidence. This replaces the X entry of the table in plan section 7 and needs the coordinator's amendment. |
| 3 | Accepted | Confirmed by recount: the vessels cover 45 to 100 % of the written height in 15 of 16 panels. L rows now ask only for the first and last line of each block, without letters. A script compares vessel tops with 10,000 random shifts (p ≤ .01). Blocks without a vessel are counted and are not against the claim. L-10 adds one distance and gives no result of its own. |
| 4 | Accepted | Q-09 and Q-10 are marked as recorded before. A lower oval alone is *Insufficient evidence (same picture)*. Only a level or things inside (VQ9) speaks for an open mouth. |
| 5 | Accepted | The paired README gives the points, so Q-19, Q-20 and Q-22 carry point B. Q-06 finds the part from the recorded point 3050,2570. Q-21 (V01) has no recorded point and is described by its place above the feet until the blind cropper sets one. |
| 6 | Accepted, tightened | Q-01 to Q-04 ask for a sideways shift, a lean and the lines at each step. Two lines with a strip between them count only after the wording check, because the record already has a "ledge" on V37 and V38 and a flat shoulder draws the same. VQ4 is removed from V074. |
| 7 | Accepted | VQ2 and VQ5 are tick-all. The knob option is gone from VQ2 and the top is read from VQ17. `knob` is removed from V078, V093 and V094. Feet beside a stem do not matter; feet alone are undecided. |
| 8 | Accepted | Each claim has a `rule` row with ALL or ANY and the members needed: one for "some" claims, two thirds for group claims, reported per object. The VQ2 and VQ9 rows of V129 are deleted. All codes are in the key. |
| 9 | Accepted | New sheet item VQ21 (width of the top). A socket under a third or a spike counts for V078. V078 is added to O-V15, O-V18 and O-V44. The claim stays *Insufficient evidence (no usable profile)* until the profile passes withheld candlesticks. |
| 10 | Accepted | The VQ9 row of V092 is dropped. In Q-05 both outlines running on lifts the row no higher than *Still plausible*. "A few others" is stated as not tested. |
| 11 | Accepted | New neutral items VQ22 and VQ23 replace the choice between neck and lid. VQ14 is recorded and not scored. VQ16 `none` is undecided for V072. VQ15 is marked as recorded before in both profiles. |
| 12 | Accepted | Every row has a `recorded_before` tag with its source. Sheet rows are flagged per item by the clerk's coding of the notes. Most X rows turn out to be recorded before, since the claim rows already state how the body ends. |
| 13 | Accepted | The marker half of the rival is *Insufficient evidence (needs the text)* in O-V19 to O-V43 (not O-V32). The two-vessel rival moves from V010 to V128. Overlap counts as standing free in all V rows and is dropped from the rival of O-V32. |
| 14 | Partly | The 37 catches are rebalanced: 10 wholly inside, 3 partly inside, 7 outside, 3 left, 4 right, 5 B, 5 C. Catches on the sheet itself need pictures of historical objects, which this file cannot hold (rows are cut from MS 408 scans by number). They are stated as a requirement for the control packets. |
| 15 | Partly | Readers record whole or cut off. The script sets apart the two strips and the X19 box. An addition counts only after it shows container evidence on the sheet. Census views now tile each whole scan in 21 panel views. No repeat question is added: the three strips are already the placement claims L053 to L055 in `place1.tsv`. |
| 16 | Accepted | X views are joined with the recorded box of the plant, and O-X04 and O-X06 reach down to y 3761. O-X05 has the view 2962,0,5379,2400 and a second mark B. |
| 17 | Accepted | The sheet says to answer for the body nearest the centre. New item VQ25 records whether the others differ. It is asked of every row, so it does not show which rows hold groups. |
| 18 | Partly | New row C-01 lists the upright objects without marks, for census readers. Each O-C row has its own narrower view, and no reader gets more than two. New item VQ24 asks for a door, window, battlement or roof. The outline boxes wait for the blind cropper. No matching trial is written, so the likeness to the plant-page vessels is stated as not tested. |
| 19 | Accepted | A cover with a line under it counts for the claim. A plain oval or no oval is undecided. The pedestal needs a drawn feature of a support (new part b). The note on missing coordinates is corrected. |
| 20 | Accepted | Q-11 to Q-18 are kept as exploratory rows with an open question, and say so in the comment. No answer changes V123. Q-08 and Q-11 go to different readers. |
| 21 | Accepted | Q-08 is split into three parts with options that do not overlap. A single flat oval is undecided. It is counted once with VQ2. |
| 22 | Accepted | S-03 has the view 0,0,2841,2500. A further tube at the left weakens "fed by one tube". The verdict covers the count only. Tub against pool is *Insufficient evidence (same picture)*. |
| 23 | Accepted | S-04 and S-06 score regular rows only after a check on withheld rocks and canopies. New S-24 asks for blue. S-09 is support only. New S-22, S-23 and S-25 ask the same of scan 136. |
| 24 | Accepted | New stripe rows S-26, S-29, S-32 and S-34. Sinking into the coloured area is undecided. The smaller band and the upper band of scan 150 get their own rows (S-27 to S-32). |
| 25 | Accepted | Every claim with several questions has a `rule` tag in the comment. S-01 and S-02 say "round-topped shapes". S-18 separates bands from no bands. V257 is exploratory and has the new row S-35 on a line round both panels. |
| 26 | Accepted | New rows Q-23 (scan 152, point 1170,1160) and Q-24 (scan 140, two points). Scan 144 is stated as not located. Without withheld examples of both readings the status is *Not tested*. |
| 27 | Accepted | X19: plain faces without a seam are undecided, and the row is marked as recorded before. X09: VQ11 is dropped. |
| 28 | Accepted | VQ12 is headed "Where the outline goes" and VQ2 "Upper end". The instruction says that every item is asked of every drawing and often does not apply. |
| 29 | Accepted | S-16 and S-17 no longer give the number of lines. Mixed answers are undecided. |
| 30 | Accepted | The verdict of V095 covers only gear with a spout or a tube. Fermentation, grinding and gear without either are *Not tested*. |
| 31 | Rejected | Greying a neighbour is an image edit that the columns and `tools/ask.py` cannot express, and VQ1 and VQ8 need the neighbours visible. The uneven margins come from clipping at the page edge. |
| 32 | Accepted | Each row has a `readers` tag. Census readers see no other row. Q rows go to readers who have not done the sheet for that object. The letters are gone from the L rows. |
| 33 | Partly | The options of each closed question are in a seeded order of their own, with "cannot tell" last. Shuffling per reader and storing the order would need a change to `tools/ask.py`, which lies outside this file. |
| 34 | Accepted | No change needed in the file: `tools/ask.py` already builds packets from scan, view, marks, question and options under neutral numbers. A check now confirms that no question or option names a V, X or F number or a claimed function. |

**Check.** A script confirmed that all 239 rows are complete, that every view and mark lies inside its scan and every mark inside its view, that the 45 vessel boxes equal `canisters.tsv` and the 22 look-alike boxes equal the refs of their claims, and that all 105 tier A claims of the range occur. 94 have a question or sheet row and 11 have a stated reason only (V071, V075, V081, V109, V110, V113, V114, V117, V119, V120, V121). The 37 catch answers were recomputed from the coordinates. Two layout views (L-05, L-11) are wider than 3,900 px and will be reduced to under 0.4 by `tools/ask.py`.
