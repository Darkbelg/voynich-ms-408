# Coordinator's amendments to the revised plan

Written 21 December 2026, 22:20 UTC, before any MS 408 photograph, crop or packet view was opened by the coordinator or by any reader of this review. `PLAN-revised.md` stands except where this file says otherwise. Where the two differ, this file wins.

## The task

The text in force is `GOAL-as-set-2059.md`, the goal as it stood when this session's `/goal` was issued. `VOYNICH-TRANSLATION-GOAL.md` was replaced at 21:30:57 by a different text about translating the writing. No agent session seen on this machine made that change. The plan's coverage table refers to the later text, so the section numbers there are wrong for this review. The review stays with the illustrations and the readable sources. The writing in MS 408 is not interpreted.

## A1. Every labelled picture is a control

The revised plan rests on 48 controls and 88 agent-made decoys. Such small numbers cannot settle a pass rate, and each control has its own agent-made history. Instead:

- The deck in `deck.tsv` holds 465 labelled medieval pictures of 138 plants, 114 of them with pictures in two or more unrelated book families. Writing is hidden. Two independent readers describe each picture on the coded sheet `GQ.md` under a neutral number.
- Each deck picture is then treated as an unknown. Its own book family is removed and all plants are ranked by how well their remaining pictures fit its description. This gives several hundred trials with a known answer, and it needs no MS 408 image.
- The same readers' sheet, instructions and effort are used for MS 408, so the rates carry over as far as the drawing style allows.

## A2. The new-feature test (replaces P1 and the transplant test)

One predicted feature per plant is a weak test. All questions not yet used in the project's record of that drawing are scored together.

- For drawing *d*, plant *k* and a set of questions *Q*, the score is the sum over *Q* of w × log(share of *k*'s pictures giving the observed answer ÷ share of all deck pictures giving it). Shares are smoothed towards the deck average. Answers of both readers count half each. An answer marked `h` or `x` contributes nothing.
- w is the question's reliability in the deck: how much more often two pictures of one plant from unrelated families agree than pictures of different plants. Questions with no reliability get weight 0.
- **Simulated history.** For a labelled picture, a random set of questions the size of MS 408's median used set is called "used". The *true* claim is the right name. The *searched wrong* claim is the best-fitting wrong name on the used questions, which copies how a name is picked for its look. Both are then scored on the unused questions only.
- The pass rule is chosen on one half of the deck and its pass rates are measured on the other half. The rule and both rates are fixed in the lock.
- For MS 408 the used questions come from the clerks' coding of the project record. Pictures cited in PLANTS.md for the claim are left out of the reference pictures.
- The same script makes a searched wrong claim for every MS 408 drawing. This replaces the 40 decoys and the transplant test.

## A3. Line-ups

- Kept, with the changes of `PLAN-revised.md` section 4, for the names that have fresh pictures. Forty labelled drawings go through as controls, each once with its true name and once with a searched wrong name chosen by an agent from pictures. Different readers see the two.
- The short form before the line-up is dropped, because the describers' sheets already hold a blind description made by other readers.
- *Supported* still needs the new-feature test and the line-up to succeed for both readers, no contradicted necessary feature, and rates that make a pass worth something. The licence rule of section 3 is applied to the measured rates.

## A4. Ruling out by a drawn feature

As in the revised plan: two profile writers must call the feature necessary, no securely labelled picture of the plant may show another option, pictures from at least three families must have been described, and both blind readers and the coordinator must see the contrary on the drawing.

## A5. Reductions

- No separate pilot. The two readings of 465 pictures measure the agreement on every question. A question with less than 60 % agreement is dropped from scoring at the lock.
- Small drawings: colour whole view by two describers, then grey shuffled tiles by two other readers. The separate grey whole view is dropped, since the tiles already remove both colour and silhouette.
- Matching trials: the control classes of section 5 are kept at 20 to 30 pairs each, ten trials per agent.
- Source sheets (section 15) belong to the later goal text and are dropped. The commonness tables of section 10 stay.
- Tier B plant rows get what the descriptions give without further readers.

## A6. Things that stay fixed

The lock before any MS 408 view, two independent readers for every observation, neutral numbers, the file audit of transcripts, the blocking conditions of section 12, *Not tested* as a status of its own, block 1 of placement (F203, F204, V38), and reviewers who try to overturn every *Supported* and *Ruled out* verdict.

# Part B. Rules fixed after the measurements on labelled pictures

Written 21 December 2026, 22:51 UTC. Still no MS 408 photograph, crop or packet view opened. All numbers below come from labelled medieval pictures only.

## B1. What the controls showed

| Measurement | Result |
|---|---|
| Pictures described twice | 436 of 465 (29 unusable), 138 plants |
| Agreement of two readers on a coded question | 81–100 %. The readers are two runs of the same model, so shared habits of seeing are not excluded |
| File audit | no reader opened another reader's answers or the key |
| Right plant ranked first of about 136 on the coded sheet | 24 % (chance: under 1 %). In the first ten: 59 % |
| Stated chance against real hit rate | in step (stated 0.28, right 0.22; stated 0.50, right 0.59; stated 0.69, right 0.69) |
| A name searched for its look, tested on features nobody used | no useful test. PLANTS.md and the notes already describe a median of 21 of 30 coded features per assigned drawing. A2 is therefore dropped |
| Line-up of six: right plant present | both readers prefer it to all others and to "none" in 37 % |
| Line-up: best-looking wrong plant, right plant absent | the same in 5 % |
| Both readers give a panel 80 points or more | right in 24 of 26 |
| "Copied from one model", both readers | 10 of 35 known copies, 0 of 64 trials without a copy |
| Labelled pictures that contradict a feature two writers call necessary for the plant | 64 of 268 (24 %) |

## B2. Plant names (type P), from pictures

Two measurements for each claim: the coded fit (`tools/ms_fit.py`) and a line-up (`tools/lineups_ms.py`: the claimed plant and the five others that fit the coded sheet best, two new readers). The rule is in `tools/verdict_rule.py`:

- **Supported**: both readers give the claimed panel at least 70 points and prefer it to every other panel and to "none", and the name is in the best tenth of the coded fit, and no usable necessary feature is contradicted. In the controls 18 % of right names and 2 % of best-looking wrong names reach this. With about 75 claims one or two false ones must be expected, and the report says so.
- **Weakened**: both readers give at most 5 points and the name ranks so low on the coded sheet that only a tenth of right names rank as low. This hits 9 % of right names. Or: a usable necessary feature is contradicted for both describers and an excuse is left. Or: both readers prefer one other plant with at least 70 points each.
- **Ruled out**: a feature marked "may rule out" in `design/necessary.tsv` (called necessary by both writers, no contradiction in labelled pictures from three or more families) is contradicted for both describers and for the coordinator at original size, and paint, cropping, damage, growth stage and rough drawing are each considered and rejected in writing. A second reviewer tries to overturn it.
- **Insufficient evidence**: no labelled picture of the plant on disk outside those the project already used, or fewer than eight questions answered on the drawing.
- **Still plausible**: everything else. It means "not excluded, and no better supported than a good-looking wrong name would be".

Names with a single book family behind them can be Weakened or Still plausible, and are never Supported.

## B3. All 71 names together

`tools/share.py` compares the ranks of the claimed names with the ranks of right names and of searched wrong names in the deck, and gives the range of shares of right names that would produce them. This is one statement about the set. It does not single out any name.

## B4. Repeats (R) and shared models (K, S with two pictures)

Single-picture line-ups in the same form: the target, the claimed counterpart, the recorded rival where one exists, and the pictures that agree best on the coded sheet.
- **Supported**, same plant: both readers prefer the counterpart to all others and to "none" with at least 50 points each (0 of 32 trials without the plant, 4 of 32 with it). **Weakened**: both give it at most 5 points and both prefer another panel. A miss alone means little: half of the true pairs get at most 5 points.
- **Supported**, one model: both readers name the counterpart as copied from the same model (10 of 35 true, 0 of 64 false) and give shared particulars. A miss does not weaken the claim, because two in three known copies are missed. It is then *Insufficient evidence*, unless both give it at most 5 points as a plant (20 % of known copies), which is *Weakened*.
- **Ruled out** only by a clearly drawn difference that cannot occur within the claimed rank, as in the plan.

## B5. Small drawings

Reader 1 sees the colour view, reader 2 the grey view, both with the whole drawing on its page. Shuffled tiles are dropped: the coded sheet records structure and not outline, and the second reader has no colour. A drawing whose class (`show`) or root and leaf codes differ between the two views is marked "depends on colour or reader".

## B6. Rounded bellies

Only 2 figures of women known to be pregnant and 10 known not to be could be found on disk. That is too few to calibrate. D016, D167 and D168 are *Insufficient evidence*. The belly outlines are recorded without a verdict.

## B7. Names (N) and passages

Two independent workers judged 42 name rows and agree on 38. Where they differ the less definite verdict stands (*Still plausible* before *Weakened*, *Weakened* before *Ruled out*, *Still plausible* before *Supported*). Passage corrections found by both workers are checked by the coordinator on the page image.

## B8. Everything else

Objects, placement, counts, diagrams and baths follow sections 7 to 9 and 12 of the revised plan, with the question sheets in `design/questions/*-final.tsv` and `design/use-questions-*.tsv`. Two readers answer every question. A claim whose rival predicts the same picture is *Insufficient evidence (same picture)*. A claim about what the text says or intends is *Insufficient evidence (needs the text)*. A claim no question could be written for is *Not tested*, with the reason.

## B9. Recognition

A reader thought of the right plant for 203 of 403 scored deck pictures. There the right name ranks first in 36 %. Where no reader thought of it the figure is 10–12 %, still well above chance (under 1 %). Recognition may show that a picture is clear, or it may have coloured the codes. So every MS 408 drawing is compared with deck pictures of its own kind: those a reader recognised if a reader names the claimed plant, else those nobody recognised. The register shows which group was used.

# Part C. Corrections after the plant lock

Written 21 December 2026 while the count readers were at work.

## C1. A mistake in the placement packets, and its repair

I built the packets of the set place1 at 23:18:44 UTC while its writer was still revising the file, and I handed both placement sets out without the asking order that the writers had put in the comment column. Effects:
- 8 rows were read on an outdated view or with an outdated letter (L1132, L1133, L1160, L1164, L1166, L1172, L1173, L1182).
- 9 rows speak of a paired view that was not in the packet (L1016, L1023, L1167 to L1171, L1174, L1175).
- 27 rows of place2 were read by someone who also had a later-stage or same-scan row in the batch that could give the answer away.

These 44 rows were asked again of new readers with the right views and without such neighbours (set `again`, `design/questions/again-key.tsv`). The second reading replaces the first for these rows. The first answers stay in `readers/place/`.

The count sheet also changed after its packets were built, in the notes of its key only. No question, option or view differs. The checksums after all writers had finished are in `LOCK-questions-2.sha256`. No writer had access to a reader's answer.

In the object set the 21 census rows were mixed with other questions although the writer asked for separate readers. The other questions show no list of objects, so this is noted and not repeated.

## C2. How far a necessary feature can be trusted

`tools/exclusion_control.py` leaves out one labelled picture at a time and asks whether a feature that all other pictures support would wrongly exclude it. That happens for 15 of 157 pictures (10 %) and for 23 of 525 single tests (4 %). Leaf division fails in 2 of 86. Of names shown as good-looking wrong ones 21 % break such a feature, of random wrong names 51 %, and of the MS 408 names 10 of 50 (20 %).

So one broken feature is weak evidence. *Ruled out* for a plant name therefore also needs the two picture tests to be against it: at most 5 points from both readers in the line-up. This makes the rule stricter than the locked one and can only move a name from Ruled out to Weakened.

## C3. Pairs

"Both prefer another panel" in B4 is read strictly: the same other panel for both readers, above "none". The loose reading would weaken half of the true pairs of the controls.

## C4. Line-ups for the second group of plant names

The plan gave the tier B plant names no picture line-up and so no way to be Supported. The goal asks for one standard for all names. Before anyone read them, line-ups were built for every tier B name that has a labelled picture the project had not cited (`design/lineups-b.tsv`), in the same form and under the same verdict rule as the first group. Sneezewort (f53v) stays out, because the only yarrow pictures show another species.

## C5. Judges

Claims that no script decides go to two judges who work apart under `design/SETTLE.md` (locked in `LOCK-settle.*`). One starts from the claim, the other from the rival. Where they differ I look at the evidence and take the less definite verdict unless one of them has made a plain mistake of fact, which I then state.

## C6. How the parts of the poppies and the vervain join

The goal asks for the connection between parts to be compared. The coded sheet does not ask where a disc sits on a fruit. After my own look I wrote eight closed questions and mixed in three labelled poppies (`design/questions/parts-final.tsv`). Two new readers answered them and agree on all eleven.
- Labelled poppies R300, R405 and R282, and f44v, f90r1, F153 and F162: one cap, disc or crown, at the end opposite the stalk.
- f6r, on both bodies asked: a red-ringed opening at the end and a separate fringed patch on the side.
- f3r: in the ink one kind of part is repeated up the axis; the red has no outline of its own.

This step is exploratory, because I had looked first. It moves two names from Still plausible to Weakened: poppy for f6r (a second structure that no labelled poppy has) and vervain for f3r (4 points or fewer from both readers, a rank that 11 % of right names reach, and the red flower spikes that carried the name are not in the ink). By the locked rule alone both would have stayed Still plausible.
