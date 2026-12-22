# Test plan · MS 408 claim review (illustrations and readable sources)

Drafted 21 December 2026 by the planner. No MS 408 photograph, crop or packet view was opened. I did read text records that describe the drawings (register rows, corrections, recorded counts), so the diagram predictions in section 9 are not naive; only the readers' recounts are fresh.

Review root: `./analysis/claim-review/`. New files go under `design/`, `packets/`, `readers/`, `results/` and `tools/` of that root. No existing file is edited: new scripts get new names, and nothing is written under `/tmp`.

**What the review can change for reading.**
- Only *Supported* plant names, *Supported* same-plant pairs and *Supported* placements may be used as anchors for text tests.
- The control rates in section 3 say how much weight such an anchor carries.
- Most plant names will probably end as *Still plausible*, which leaves us no closer to reading. The report must say so row by row.

## 0. Common rules

**Roles.** Each is a separate agent with a fresh context, and no agent holds two roles.

| Role | Sees | Never sees |
|---|---|---|
| Clerk | Project text records | Any image |
| Profile writer | Plant names only | Images, folios, records, which name is claimed |
| Decoy maker | Control pictures and the catalogue | MS 408 |
| Masker | Medieval pictures | MS 408, the purpose |
| Label reader | Medieval page images | MS 408 |
| Describer, object reader, placement reader, counter, line-up reader, matcher | Only the packet handed over | Names, claims, PLANTS.md, the register, other readers |
| Challenger | Everything | — |
| Coordinator | Everything, after the lock | — |

**Scope.**
- Tier A rows get every test of their type.
- Tier B rows get only what the same answers yield at no extra reader cost, plus the items named below.
- Tier C rows are listed as "not tested".
- H011 and H003 occur in both P1 and P4 and are merged.

**Reader rules, all image stages.**
- A reader opens only files in its packet directory. `tools/look.py pic` and the catalogue are off limits to readers.
- Every packet has a manifest with sha256 sums.
- A script audits each transcript for files opened. Any outside file voids that reader's answers, and a reserve reader replaces it.
- Readers 1 and 2 get differently composed batches (two seeds).
- Writing in MS 408 is treated as ink marks with a position and never read.
- Each item ends with a sealed field: "Did a plant name, a manuscript or a published identification come to mind? Write it here." Sealed fields are used only to flag items.
- The sign dictionary of AGENTS.md is deliberately not handed out, since no reader reads signs.

**Answer conventions.** Every closed question also offers `part not drawn`, `cut off or hidden (edge, fold, paint, stain, hole)` and `drawn but unclear`. Each answer carries a flag, `clear` or `doubtful`. A both-reader result needs two `clear` answers.

**Lock.** The following are fixed and checksummed in `design/LOCK.sha256` before any MS 408 view is handed to a reader:
- the register with its merged rows;
- questionnaires, profiles and decoy claims;
- line-up compositions and seeds;
- look-alike rules, the order rule and the verdict rules of this plan.

Anything decided later is marked **exploratory**.

**Departures from PROTOCOL.md.**
1. **Line-up readers are fresh agents, not the describers.** Describers work in batches of 10–15 drawings and cannot also carry line-ups, and a reader's own description would anchor its ranking. The order safeguard stays: each line-up reader answers the feature questions first, and `tools/gate.py` (new) hashes those answers before it reveals the line-up path.
2. **Fillers are two random and two nearest-profile names, not four random.** Random fillers make "first of six" nearly free. The random pair keeps the protocol's filler statistic.
3. **Each option shows two pictures from two book families.** This is within "up to three". It allows equal counts for all six options and halves the masking.
4. **Predictions are written per name as a profile, and a script picks the per-drawing prediction.** The writer is then blind even to the drawing's description.
5. **Supported and Ruled out need the control rates of section 3 as well.** This tightens the protocol.
6. **No third reader.** Disagreement about what is there gives *Insufficient evidence*, as the protocol says.
7. **Rival names outside the 71 working names get a picture pool by the same written-field rule** (`tools/pool_rivals.py`, new).

**Defects found in the existing material, to settle before the lock.**
- `design/controls.tsv`:
  - C11 is keyed Teasel but labelled CALAMENTA NIGRA.
  - C19 and C36 carry the same label, Camedreos, keyed to Germander and to Speedwell.
  - C12, C17, C24 and C27 rest on labels the N register calls shared or uncertain.
  - C27 (Auslasser f. 283r) has also been discussed beside f1v.
  - C20 was a known error case in the earlier calibration.
- `packets/controls/masked/` lacks C09, C11, C15, C29 and C32.
- `tools/pool.py` admits a picture on a label pattern alone. That puts Teucrium pictures in the Speedwell pool (`cam[ae]dr`), castor in the orchid pool (`palma christi`) and Pimpinella in the burnet pool. The new line-up script admits a pattern-only match only if the taxon field is empty or agrees, and never shows one picture under two options.
- `history/pool.txt` and `history/fresh-pictures.txt` disagree for daisy, self-heal, butterbur and bittercress (0 against 9, 3, 3 and 18).
- `tools/order_power.py` was run at p ≤ .01. The rule in section 11 uses a stricter threshold, so power must be recomputed.

## 1. Generic questionnaire for a plant drawing (GQ)

**Who.** Two describers per drawing.

**Sample.**
- All 134 large and 238 small MS 408 drawings.
- The 36 masked controls.
- 12 "part" controls: catalogue entries whose label matches `radix|root|semen|seed|folia|cortex|lignum|gumm`, drawn with seed 20261221.

Large drawings and controls are mixed 10 to a batch (19 batches). Small drawings go 15 to a batch (16 batches).

**They see.** `packets/drawings/<id>.jpg`, for small drawings also `packets/context/<id>.jpg`, and the masked control crops under neutral numbers.

**Kept from them.** Names, claims, folio labels beyond the ID, and which items have claims.

| No. | Question | Options |
|---|---|---|
| G1 | Parts drawn (one answer per part: root or underground part, stem, leaves, flowers, fruits or seed heads) | present / absent / cut off or hidden |
| G2 | What the drawing shows | whole plant, underground and above-ground parts joined / above-ground parts only / underground part only / one detached organ / several separate pieces / not a plant |
| G3 | Underground part | one tapering main root / several equal thick roots from one point / tuft of fine roots only / horizontal body with roots below / one rounded body / several rounded or finger-like swellings / body forked into 2–5 limbs |
| G4 | Stems rising from the crown | 1 / 2 / 3–5 / more than 5 / leaves only, no stem |
| G5 | Junction of root and stem | continuous, no mark / drawn line, ring or collar / abrupt shoulder or platform / flat cut surface from which shoots rise / scales or leaf bases |
| G6 | Runners | none / runner ending in a second plantlet / horizontal extension without plantlet |
| G7 | Main stem | unbranched to the top / branches only in the upper third / branches from the lower half / forks once into 2–3 equal arms / no stem, all leaves basal / winding or trailing |
| G8 | Branch arrangement | opposite pairs / single, alternating sides / several from one level / repeated equal forking / irregular / no branches |
| G9 | Stem surface | plain / hairs or bristles / thorns / rings or swollen joints |
| G10 | Where leaves sit | only at the base / only along the stem / base and stem / only at the top under the flowers |
| G11 | Leaf insertion on the stem | opposite pairs / single, alternating / whorls of 3 or more / pairs below and single above / leaves present, attachment unclear / no stem leaves |
| G12 | Leaf attachment | distinct stalk / stalkless, narrowed base / stalkless, blade clasps or surrounds the stem / stalk meets the middle of the blade / mixed |
| G13 | Blade division | undivided / lobed less than halfway / cut more than halfway, parts joined / separate leaflets from one point (3, 4, 5, 6–7, more) / separate leaflets in two rows (1–3, 4–7, 8+ pairs; end leaflet yes or no) / repeatedly divided into fine segments / two forms on one plant |
| G14 | Outline of blade or leaflet | thread-like / long and narrow (over 4 to 1) / oval or lance / round or kidney / heart with a notch at the stalk / arrow or spear with backward basal lobes / wedge or fan |
| G15 | Margin | smooth / fine regular teeth / coarse teeth / scalloped / spines at the tips |
| G16 | Veins drawn | none / midline only / parallel lengthwise lines / side veins from a midline / radiating from the stalk point |
| G17 | Leaves up the stem | same shape and size / same shape, smaller upward / different shapes below and above |
| G18 | Position of flower or fruit bodies | one at the stem top / several, each ending its own branch / dense cluster at the top / along an upright axis above the leaves / in leaf angles along the stem / on leafless stalks from the base / hanging on one side of a curved axis / none drawn |
| G19 | Number of flower or fruit bodies | 1 / 2–3 / 4–7 / 8–20 / more than 20 |
| G20 | Form of one flower | ring of separate rays or petals round a centre (3, 4, 5, 6, 7–12, more) / tube, bell or trumpet / closed ball or bud / brush or tuft of threads / irregular or two-lipped / dots or beads / cup with something projecting |
| G21 | Under the flower | nothing / cup with pointed teeth / scaled or tiled cup / collar of leaf-like parts / swollen ball |
| G22 | Fruit-like bodies distinct from flowers | none / round and smooth / round with a crown, disc or teeth on top / long pod or horn / spiny or bristly ball / ribbed or segmented / bunch of small round bodies |
| G23 | Flowers and fruits on the same plant | both / one kind only / cannot be told apart |
| G24 | Climbing organs | none / thin coiled tendrils / the stem itself winds / hooks or clinging rootlets |
| G25 | Marks on blades | none / one dark mark per blade / several dots / coloured band or tip |
| G26 | Colours of root, leaf, flower and fruit; does paint overrun the outline? | colour words; yes / no |
| G27 | Non-plant attachments | none / animal / face or limbs / vessel-like object |
| G28 | Condition of each part | fully visible / cut by the edge / in a fold / under paint, stain or hole / faint |
| G29 | Note, at most 40 words, no plant names | free text |

G26 is recorded but used in no prediction.

**Extra questions for small drawings.**
- **S1 class:** complete plant / plant part (root, leaf, leafy shoot, flower or fruit, stem piece) / prepared material (piece with flat cut faces, tied or grouped bundle, peeled or split piece, shaped block or lump) / uncertain object / vessel-like object.
- **S2 what the class rests on** (tick all): rootlets or root hairs / cut face showing rings, pith or a hollow / venation / attachment scar / binding / outline only / colour only.
- **S3 relation to the neighbour:** separate / touches / overlaps / joined by a continuous line.

**Rule.** For each question the script records agree-clear, agree-doubtful, disagree or unseen. From agree-clear answers it computes the base rate of every option among large drawings, small drawings and controls. Base rates are needed in sections 2 and 5.

**Saved.** `readers/A/<agent>/<id>.json`, the batch manifests, `results/gq.tsv` and `results/base-rates.tsv`.

**Pilot before the lock.** Four agents answer GQ on 12 extra labelled pictures (seed + 1, not among the controls). Any question with raw agreement under 70 % is reworded once or dropped. This is the only time question wording may change.

## 2. Plant-specific predictions

**Who and what they see.** Two profile writers per tier A name and one per tier B name. They get shuffled lists of 12 plant names with the taxonomic level of each ("genus Papaver, species open"). They may use botanical knowledge and the local text sources of section 10.

**Kept from them.** Every image, the folio, the register, PLANTS.md, `voynich.tsv`, and whether a name is claimed, rival, decoy or filler. The rival's prediction is therefore written exactly as the claim's is.

**Sample.** About 135 tier A names (71 working names and their rivals) and about 80 tier B names.

**The profile sheet.** For each GQ question the writer gives the set of options the plant allows and one status:
- **N, necessary.** True of every member of the named group at every stage at which the part exists, so a drawing that clearly shows another option shows another plant.
- **T, typical.** True of most members or stages, but can be absent in a variety, a stage or an abridged drawing.
- **–.** No prediction.

Each N or T entry carries a one-line basis.

The writer may add at most two **special features** that GQ does not capture. Each is written as a neutral closed question with no plant name, plain shape words, and the options `yes, clearly` / `something like it` / `nothing of the kind` / `part not drawn`.

*Wording example only, not a locked prediction:* "Do the round bodies end in a flat disc with lines radiating from its centre?"

For a historical name with no agreed modern plant (lunaria, bistorta, dragontea) the writer returns "no botanical profile". The claim then has no prediction and cannot be *Supported*.

**What counts as new.** A clerk codes every project statement about a drawing to GQ questions or special features. Sources are the register (`evidence_used`, `conflicts`, `rivals`), the PLANTS.md entry, the `features`, `detail` and `caution` columns of `voynich.tsv`, both atlas tables and the notes listed in `refs`. A question is **used** for that drawing if any record states or implies its value, for or against. Everything else is **new**. A second clerk recodes 20 % of the drawings; if agreement on used or new is under 85 %, the whole set is recoded by two clerks.

**From profile to locked prediction.** `tools/predict.py` (new) runs after the lock and after stage A.
1. A question **discriminates** claim X from rival R on drawing d if all of these hold:
   - both writers give X the same status (N or T);
   - their option sets for X overlap, and the intersection is used;
   - R's allowed set, taken as the union of both writers, shares no option with it.
2. The **primary prediction** is the first discriminating new question in a fixed order: N before T, then habit and branching (G7, G8, G4), leaf insertion and division (G11, G13, G10, G12), flower and fruit structure (G18, G20–G22), other leaf questions, and roots last. Roots are last because the project's calibration found roots the weakest part.
3. The question must have a base rate of 50 % or less for X's set among MS 408 drawings of that size. If not, the script takes the next one.
4. The script never reads the target drawing's own answers when choosing.
5. If there is no such question, the row is marked exploratory for this test.

**Neutral questions and decoys.**
- GQ questions are neutral by construction. Every drawing gets all of them from readers who know no name.
- Special features go to the line-up readers of section 4. Each form holds the special features of the claimed and rival names plus an equal number drawn by seed from other names' special features for the same plant part.
- The reader cannot tell which are targets. Each special feature thus also gets answers on drawings where it is a decoy, which gives its false-yes rate.

**Outcomes per claim.**
- **P1, primary prediction:** both readers inside X's set, clear (*succeeded*); both outside (*failed*); otherwise *mixed*, *unseen* or *none available*.
- **P2, replication of cited features:** share of the cited features, as coded by the clerk, that both blind readers confirm. Two thirds or more is *replicated*; one third or less is *not replicated*.
- **P3, necessary feature:** any question, used or new, where X has status N from both writers and both readers clearly answer outside X's set.
- **Transplant test (no reader cost):** each claim's primary prediction is also scored on a seed-chosen other drawing of the same size. The pass rate of transplanted claims is reported beside the real one.

**Saved.** `design/profiles/<writer>/<name>.json`, `design/used.tsv`, `results/predictions.tsv` with the script version, and `results/transplant.tsv`.

## 3. Controls: true claims and decoy claims

**Key audit first (label readers, section 10).** Two label readers read each control's caption on the unmasked page.
- A control stays only if both read a label that the N evidence ties to the true name's genus or group.
- C11, C12, C17, C19, C24, C27 and C36 are expected to be decided here.
- Dropped controls are replaced from `tools/controls.py` logic with the next seed, before any reader sees them.
- **Target 36 controls, minimum 30.** Under 24 the control stage has failed (section 14).
- The five missing masks are made, or the crop is confirmed free of writing.

**Decoy makers.** Twelve agents take three controls each. Each sees the masked control, the true name and the 71 working names. It may open at most two catalogue pictures per candidate name; these are logged and become "cited" for that control. Its task is to do what the project did:

1. Find the best-looking *wrong* working name, excluding the true genus and any name the N register says shares the label.
2. Write a PLANTS.md-style entry for it with cited features.
3. Name the second-best wrong name as its rival.
4. Write the same kind of entry for the true name, with the decoy as its rival.

A clerk codes both entries to GQ, so used features exist for controls exactly as for MS 408.

**Claims per control.**
- **True claim:** true name against the decoy.
- **Decoy claim:** decoy against the second decoy, with the true plant absent from the line-up, as it would be if an MS 408 name were wrong.

Both go through the profiles, P1–P3 and the line-ups, mixed with MS 408 items. Each line-up reader sees a given control once: reader pair 1 gets the true line-up for odd controls and the decoy line-up for even ones, and pair 2 the reverse.

**From control rates to weight.** With n controls, *pass* means meeting the mechanical Supported criteria of section 12, and *fail* means meeting a Weakened criterion.
- tT = (true passes + 0.5) / (n + 1) and tD = (decoy passes + 0.5) / (n + 1).
- fT and fD are the same for fails.

| Control result | Consequence for MS 408 plant rows |
|---|---|
| tT / tD ≥ 5 and tD ≤ 0.10 | A pass may be called *Supported* |
| tT / tD between 2 and 5 | A pass is *Still plausible (passed; weak evidence)*, with the ratio stated |
| tT / tD < 2 | The method cannot tell a true name from a well-chosen wrong one. No plant row is *Supported*, and the report says so in its first paragraph |
| fD / fT ≥ 3 | A fail may be called *Weakened* |
| fD / fT < 3 | A fail is *Still plausible (failed; true names fail about as often)* |
| More than 1 true control with a P3 contradiction | No plant name is *Ruled out* on a drawn feature; such rows stop at *Weakened* |

With 30 controls, 0 decoy passes gives tD = 0.016 and 2 give 0.08, while 4 fail the 0.10 limit.

The report states plainly that control drawings differ in style from MS 408, so these rates transfer imperfectly. It also gives the two rates measured on MS 408 itself: how often a random filler is ranked first, and the transplant pass rate.

**Saved.** `design/decoys.tsv`, the decoy makers' entries and picture logs, and `results/control-rates.tsv`.

## 4. Picture line-ups

**Who.** Two line-up readers per item, five items per agent.

**Sample.**
- The 86 assigned drawings plus H081 f41v.
- Both claims of every control.
- Tier B plant rows get no line-up.

It runs in two waves (section 14).

**Options.** Six plants, lettered by a per-reader random order:
- the claimed name;
- its register rival;
- two fillers drawn at random from the other working names;
- two fillers whose profiles are nearest the claimed name's (smallest number of differing GQ entries), other genus.

Fillers need fresh pictures in at least two families.

**Pictures.** Two per option from two different book families, chosen by script from written catalogue fields with seed 20261221. They exclude:
- every picture cited in PLANTS.md or logged by a decoy maker for that item;
- for a control, its own family;
- for an MS 408 drawing, any book named in an S or K claim about that drawing.

Vienna, Naples and M.652 count as one family. So do the Old English and Pseudo-Apuleius books, and Florence, Pavia and Bologna. All six options show the same number of pictures, which is the smallest number available among them.

**When a name has no picture.**
- If the claimed name has none, the line-up is not run and the row cannot rise above *Still plausible*. Today this applies to masterwort, bogbean, twinflower, baneberry, columbine, moss, artichoke, cypress and, under `pool.py`, daisy, self-heal, butterbur and bittercress.
- If only the rival has none, a third random filler takes its place and the row is flagged.
- Two label readers may add pictures for the four disputed pools from written fields before the lock.

**Captions are masked.** Maskers propose boxes over all writing on the roughly 250 selected pictures, a script fills them as `tools/mask_controls.py` does, and two QC agents check for legible names. Where a mask would hide part of the plant the writing stays, and the item is flagged `caption-visible` and analysed separately.

**How the claim stays hidden.**
- Pictures carry neutral file names (`L0137/C2.jpg`).
- Picture counts are equal across options.
- Every option is a name the project uses.
- Readers never see the register.
- Nothing distinguishes a true line-up from a decoy line-up.

**Sequence per item.**
1. View the drawing and answer the special-feature form of section 2.
2. Run `gate.py`.
3. View six option sheets.

**Questions.**
- **LQ1.** "Rank the six lettered plants from the one this drawing most probably shows (1) to the least (6). No ties."
- **LQ2.** Grade each option: 3 fits in several separate parts / 2 fits and nothing contradicts / 1 only general habit / 0 a clearly drawn part contradicts.
- **LQ3.** "None of the six is acceptable": yes / no.
- **LQ4.** For ranks 1 and 2, which parts decided: habit / leaf insertion / leaf shape / flower or fruit / root / other.

**Scoring (P4).**
- *Claimed first:* rank 1, grade 2 or more and LQ3 = no, from both readers.
- *Rival above:* both readers rank the rival above the claimed name.
- *Mixed:* anything else.

Also reported are the first-place rates of random fillers and of near fillers, and the share of LQ3 = yes.

**Saved.** `packets/lineups/<item>/` with its manifest and seed, `design/lineups.tsv` (locked), and `readers/B/<agent>/<item>.json`.

## 5. Repeats, counterparts and shared models

**Who.** Two matchers, eight trials per agent, all views in greyscale from `packets/grey/`.

**Sample (about 108 trials).**
- About 45 tier A pairs from R1. Sets such as the five poppies and the three f100r–f101v plants are split into pairs.
- About 6 further K1 pairs inside MS 408 (F237–F201, f65r–f57r, f90r1–f3v, f78r–f84v, f78v–f81r, V22–V36).
- About 13 tier A links to an outside picture (S1 and K1).
- 20 foils.
- 24 control trials.

**A trial.** One target and six lettered options plus "none". The options are:
- the claimed counterpart;
- the recorded rival counterpart, where the register names one;
- look-alikes to fill the six.

**Look-alikes.** A clerk lists the features that led to the grouping. The look-alikes are the drawings of the same size class that agree with the target on the most of those grouping features in the stage A answers and have no recorded link to it. A script picks them. For outside pictures the look-alikes come from the same book by seed.

**Foils.** A foil is a target with no recorded counterpart and six look-alikes. Foils measure how often a reader "finds" a match that nobody claimed.

**Controls.**
- 12 *model* pairs: the same entry in Florence and Pavia, Vienna and Naples, or M.873 and Wellcome 626.
- 12 *same plant, unrelated book* pairs with the same confirmed name in two families.
- In a third of each the true partner is replaced, so the correct answer is "none".

**Questions.**
- **MQ1.** "Which lettered drawing, if any, shows the same plant or plant part as the target?" A–F / none of these / target too incomplete to judge.
- **MQ2.** "List up to four shared interior details: line junctions, counts of parts, internal marks, order of parts along an axis. Not colour and not the overall outline." Each with its place.
- **MQ3.** One detail that differs.
- **MQ4.** "Do the two agree in arbitrary particulars that a second drawing from nature would not repeat?" yes / no / cannot tell. List them.

**The feature not used for the grouping (no reader cost).** From stage A:
1. Take the GQ questions outside the grouping list that both describers answered clearly on the first drawing.
2. Keep those whose answer has a base rate of 25 % or less in the second drawing's size class.
3. The prediction is that the second drawing gives the same answer.
4. The second drawing's count of matches is compared with the five look-alikes' counts.

It *passes* if the second drawing has the highest count, with ties failing, and at least two matches. With fewer than two usable questions the row is exploratory.

Named pairs also get the claimed name's profile entries outside the grouping list scored on the second drawing.

**Rule.**
- Let hR be the hit rate on same-plant controls, hK the hit rate on model controls and f the false-match rate on foils and "none" controls.
- A match counts for R claims only if hR / f ≥ 5.
- For K and S model claims, the number of MQ4 particulars must reach T. T is the smallest count that 80 % of model controls reach and at most 10 % of same-plant controls reach.
- If no such T exists, a shared model cannot be told from the same plant. Every model claim then stops at *Still plausible*.

**Saved.** `design/pairs.tsv` with the grouping features, `design/lookalikes.tsv`, `readers/M/…` and `results/pairs.tsv`.

## 6. The 238 small drawings

**Classes.** As in S1: complete plant, part, prepared material, uncertain object, vessel-like object.

**Three passes.**
- **C1.** Colour, whole drawing, two describers, inside stage A.
- **C2.** Greyscale, whole drawing, two fresh readers.
- **C3.** Greyscale tiles, the same two readers, shown *before* C2 behind the gate.

For C3, `tools/tiles.py` (new) cuts the drawing's box into nine tiles and shows them shuffled with gaps. That removes colour and silhouette and leaves interior structure.

- **C3 question.** "Which structures occur in these fragments?" Tick: fine strands tapering to points / parallel veins / branching veins from a midline / radial units round a centre / flat face with rings, pith or a hollow / hatching or stippling only / binding or tie / none recognisable.
- **C2 questions.** S1 and S2 again.

**Rule.** A class is *stable* if all three hold:
- both C1 readers and both C2 readers give it;
- C3 from both readers contains a structure that the fixed table links to that class: strands to root, veins to leaf, radial units to flower or fruit, cut face or binding to prepared material;
- S2 is not "outline only" or "colour only" for both C2 readers.

If the first holds but C3 is silent, the class is *outline-dependent*. Otherwise it is *unstable*.

The 36 whole-plant controls and 12 part controls give the false "part" and false "whole" rates.

**Agents.** 24 drawings per agent, 20 agents.

**Saved.** `packets/tiles/`, `readers/C/…` and `results/small-classes.tsv`.

## 7. Vessels and look-alikes

**Who.** Two object readers, 12 objects per agent.

**Sample.**
- The 45 V objects and the 22 X look-alikes.
- About 30 historical control objects of known function.
- 10 plant roots or bulbs cut from the control drawings, as non-containers.

**Kept from them.** Every proposed function and the V and X numbering (neutral numbers are used).

**Historical controls.** At least three per class, from local files only:
- pharmacy jars (the Deruta jars, the Krems and Doha pieces, the shop scenes in Sloane 1977 f. 49v, the Hortus sanitatis woodcut, Cgm 243 and Salzburg M II 180);
- covered cups (the Met crystal cup, the Witz panels);
- church vessels (Turku, Herrieden);
- distillation and furnace gear (Brunschwig, Othmer MS 2 f. 41r, Morgan M.873 f. 90r);
- the incense burner;
- the Casanatense 459 oil vessels.

A class with fewer than three controls on disk (probably candlestick and spice tower) cannot give *Supported*, and the gap is recorded.

| No. | Question | Options |
|---|---|---|
| VQ1 | Relation to plants | stands free / joined to a plant by a continuous line / overlapped without joining |
| VQ2 | Top | open mouth with inner wall or far rim visible / closed top continuous with the body / separate lid with seam or overhang / ends in knob, finial or spike only |
| VQ3 | Emerging from the top | nothing / plant stalks or leaves / flame or smoke strokes / other |
| VQ4 | Body | one cylinder / stacked tiers narrowing upward (count) / one swelling on a stem / several swellings on one axis (count) / irregular organic outline / box with corners |
| VQ5 | Base | flat on a line / low base ring / separate feet (3, 4, other) / stem with spreading foot / root-like strands / none |
| VQ6 | Horizontal bands | 0 / 1–2 / 3–5 / more; plain lines / decorated / hoops over vertical staves |
| VQ7 | Appendages | none / handles (1, 2) / spout or beak / pierced openings / cords or straps |
| VQ8 | Connection to another object | none / tube / shared support / touches a plant |
| VQ9 | Interior | not shown / inner wall / surface or level of contents / things inside |
| VQ10 | Ink marks like writing inside the outline | none / on the body / on the top surface / on more than one part (number of separate lines) |
| VQ11 | Symmetry | symmetric as if turned / asymmetric |
| VQ12 | Evidence of being a plant part (tick) | outline continues into a plant / rootlets on the object / cut face / none |

**Predictions per function.** One writer and one checker, who see period sources but no MS 408, give each function a profile over VQ with N and T entries. The writers finalise it; the discriminating entries below are the required minimum.

| Proposed function | Must show (N) | Rival it must exclude |
|---|---|---|
| Container, not solid ornament or row marker | VQ2 open mouth or separate lid, or VQ9 other than "not shown"; VQ1 free | Ornament: no mouth, seam or interior on any member |
| Plant part, not vessel (X rows) | VQ1 joined, VQ12 positive, no VQ2 or VQ9 container evidence | Vessel: free-standing with mouth or lid |
| Albarello-type jar | one cylinder, flat base or base ring, no stem, no finial lid | Turned wooden box: lid seam and knob. Stave tub: VQ6 hoops over staves |
| Stacked separate boxes | a full seam and overhang at each tier | One vessel: continuous outline across tiers |
| Covered cup or church vessel | stem with spreading foot and separate lid with finial | Jar: no stem |
| Distillation or furnace gear | spout or beak, or a tube to a second vessel | Covered cup: no VQ7 or VQ8 feature |
| Candlestick | no cavity, socket or spike at the top | Container |
| Glass (transparent) | VQ9 things inside seen through the wall | Two objects, one behind the other |
| Lower drum a second receptacle | VQ2 or VQ9 evidence on the lower drum itself | Pedestal: none |

**Rule.**
- A function profile may carry a verdict only if it assigns the right class to at least 70 % of that class's control objects and to at most 15 % of the others.
- The count claim "exactly 45" stands if no V row and no X row is *Weakened* or *Ruled out*.
- Claims about contents, effect, or "one vessel, one recipe" cannot be tested without the text. They get *Insufficient evidence (needs the text)*.
- "A vessel stands where an entry begins" is tested as layout in section 8.

**Historical parallels.** The eight "V.. matches object .." rows get one matching trial each in section 5's format: the object, the claimed vessel, the named rival vessel, four vessels of the same outline class and "none". They say little about function and are the first thing to cut.

**Saved.** `packets/objects/`, `design/functions.json`, `readers/V/…` and `results/objects.tsv`.

## 8. Placement claims, F203 and F204 first

**Who.** Two placement readers per block, with the coordinator reading every row personally.

**Blocks.**
- **Block 1:** the eleven tier A rows on f102r1 (scan 180).
- **Blocks 2–8:**
  - writing inside the other vessels;
  - edge strips repeated on a second scan (V31, V36, V44, F114, H129);
  - pages with two plants (f27r, f40v, f42r, f43v, f87v, f52r);
  - drawings continuing across a fold (f101v, F185);
  - F036, F227, F229 and F230, F205 and F206;
  - zodiac captions and stars;
  - bath connections (f78v to f81r, f76v to f83r, f84r, f75v).

**They see.** A panel view and enlargements. Objects carry letters and ink runs carry numbers on an overlay, built by script from coordinates already in the project's placement tables. Nobody places a box by eye. Readers get no names and no proposed owner.

**Questions.**
- **PQ1, for each numbered ink run.** wholly inside the closed outline of object __ / crosses the outline of __ / outside every outline, nearest object __ / on another surface (beyond a sheet edge or through a hole) / cannot tell.
- **PQ2, for each marked part.** "Follow this line from the marked point. Which lettered stem or root does it join?" letter / ends free / hidden.
- **PQ3.** "Do drawings A and B share any continuous drawn line?" yes, at __ / no / they overlap without joining / cannot tell.
- **PQ4.** "Is there a sheet edge, fold or hole between mark m and drawing D?" edge / fold / hole / none / cannot tell.
- **PQ5, second view from the neighbouring scan.** "Which of these five crops shows the same ink as crop m?" 1–5 / none. One crop is the claimed source and four come from the same scan by seed.
- **PQ6.** Which vessel's vertical extent the drawing overlaps; same panel as the vessel or across the fold; distance order of the vessels.

**Catch items.** Each block holds four runs whose answer is fixed by construction: mid-paragraph lines, and the same region cut twice from one scan for PQ5. A reader under 3 of 4 is replaced.

**F203 and F204 specifically.**

| Claim | Decided by |
|---|---|
| The trace below F204 lies on f103r | PQ4 and PQ5 against the f103r scan |
| The run once given to F203 lies on V38 | PQ1 |
| One line of writing inside V38 | PQ1, with the count of separate lines |
| Hanging blades belong to F204, dark discs to F203 | PQ2 |
| The two drawings share no stem or root | PQ3 |
| F203 and F204 belong to V38, not V41 | PQ6 only |

**Belonging by layout.** Three written rules are applied to every vessel page: the nearest vessel; the same horizontal band, down to the next vessel; the same panel.
- If all three agree, the row is *Still plausible (all layout rules agree)*.
- It becomes *Supported* only when there is a physical link (PQ2 or PQ3) or enclosure (PQ1).
- If the rules disagree, the row stays *Still plausible* with the disagreement stated.
- Only the physical claims can be *Ruled out*.

**Saved.** `packets/place/<block>/` with overlay coordinates and their source rows, `readers/L/…`, and `results/placement.tsv` including the coordinator's own answers.

## 9. Diagrams and baths

**Who.** Two counters per diagram, with three or four diagrams per agent.

**Sample.**
- The 12 zodiac wheels.
- f57v, f67r1, f67r2, f67v, f68r1–3, f68v1–3, f69r, f69v, f70r.
- The foldout in four regions, f85r2, f86v3 and f66r.
- The 19 bathing faces.
- Six to eight readable control diagrams of known use: a Reg. lat. 1283 degree wheel, the Getty mansion wheel, the Ghent gestation table, a Cpg 644 lunary, a bloodletting zodiac and two De balneis scenes.

**Kept from them.** Every proposed use and every recorded count.

**Count form DQ.**
- **Wheels.** Rings; sectors; figures per ring; stars; figures with no star; separate short ink runs per ring (counted, not read); start marks or radial rules; the colour sequence from a stated start.
- **Per figure.** Clothed or nude; abdomen flat, rounded or markedly protruding; container (tub or none); facing.
- **Bath pages.** Pools; figures per pool; inlets and outlets per pool; descents and the heads under each.
- **Per bathing figure.** Waterline (ankle, knee, hip, waist, chest, not in water); posture (standing, seated, reclining, bending); hand action (none, into liquid, on a tube mouth, holding an object).

Every count is a low–high range that includes hidden or damaged positions.

**Predictions.** Written by use-profile writers who see no MS 408 view. The table is the required minimum, and the writers may add more before the lock.

| Competing use | Visible arrangement it predicts and the others do not | Count taken | Tested on a diagram not used to form the rule |
|---|---|---|---|
| Thirty degrees, or thirty schematic days | Exactly 30 figure places for every sign; split signs 15 + 15 | Figures per wheel | Rule formed on scans 128–130; tested on 127 and 131–134 |
| Days of the actual calendar month | Counts follow the month lengths from March: 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 | Same | All ten signs |
| Number of stars in the constellation | Counts differ widely from sign to sign | Same | All ten signs |
| Gestation table column | An entry at every place (ink runs = figures), a marked start in every ring, one reading direction | Runs, start marks, facing | Formed on 127–132; tested on f73r and f73v |
| Progress of a pregnancy | Abdomen grade rises steadily round the ring from the start mark | Grade by position | Formed on scan 130; tested on 131–134 |
| Advice or bloodletting verdict by sign | Wheels fall into classes by a repeated attribute (clothing, tub, crown) that recurs in a regular sign pattern | Attributes per wheel | Pattern on the first five signs predicts the last five |
| Lunar days (29 and 59 on f68r1, f68r2) | Totals of 29, 30 or 59 on other star panels | Stars per panel and sector | f68r3 opposite sectors, f68v2, f67r1, f67v1, foldout oval |
| 28 lunar mansions | 28 stations | Sectors, radial runs | f69v fits by count; f68r3 must then show 28 divisions |
| Twelve months with long and short marked by colour (f67r2) | 7 long and 5 short, or strict alternation for the church lunar year | Colour sequence | None; one diagram, exploratory |
| One stream per person | Descents equal the heads beneath them | Descents, heads | Formed on f75v; tested on f84r and f78v |
| Medicinal sitting bath and fumigation (cpp 10a 135) | Seated figures with water at the waist in single or small tubs, and a figure over an opening or pipe; bleeding at the ankle on some page | Waterline, posture, action | Formed on f77v, f78r, f81r, f84r; tested on f79r–f80v and f82r–f83v |
| Ordinary shared bathing | Standing figures at mixed depths in shared pools, with no hand action | Same | Same held-out pages |
| Body diagram (tubes as organs) | The same tube layout on each page, paired left and right, no figures inside the "organs" | Inlets, outlets, figures inside tubes | Formed on f77v; tested on f78r and f83v |
| Series of bodily states in a row | Abdomen grade ordered along the row | Grade by position | Formed on f75v; tested on f78v, f81v, f84r |
| Rounded belly means pregnant | Grades differ among figures, and differ from the zodiac figures | Grade distribution | Bath pages against zodiac pages |
| Nine circles as conception | The seven "chambers" share a mark that the two "openings" lack | Circles with star fields and which they are; tube mouths | None; one diagram, exploratory |

**Limits stated in advance.**
- Degrees and schematic days predict the same picture. Neither can beat the other without the text.
- The project's own Valencia check found that a fertility bath cannot be told from another bath by the picture alone. Reproductive use therefore cannot rise above *Still plausible* here; it can only be weakened.

**Rule.**
- A use profile carries verdicts only if it names the right use for at least five of the control diagrams from counts alone.
- A count claim is decided by the two ranges and a coordinator recount.

**Saved.** `design/uses.json`, `readers/D/…` and `results/diagrams.tsv` with both ranges per count.

## 10. Historical passages and names

**Which rows are rechecked on the page image.**
1. Every tier A row of N1.
2. Every passage that a tier A row names as its distinguishing observation:
   - the V38 pair (Trotula 65–66, Populeon, On Wounds 4);
   - Trotula 142 and 157;
   - cpp 10a 135;
   - Ghent MS 5 ff. 214v–215r;
   - Reg. lat. 1283;
   - the two menses-direction rows.
3. Every label the catalogue marks with "?", or that corrections or sources record as disputed, whenever it keys a control or supplies a line-up picture. Examples are camedreos, palma christi, auricula muris, the Auslasser glosses and consolida.
4. All 36 control captions.

Other tier B passages are taken from the record and marked "not rechecked".

**How.**
- Two label readers work independently.
- Each sees the page image with the heading, the entry before and the lines after, and transcribes without being given the catalogue reading.
- A reading counts when the two agree on the name word.
- Printed editions such as Green's Trotula are checked on the edition page, and the manuscript page is added where it is on disk.
- The local path, URL, date and sha256 are recorded for each page.

**Verdicts for N.** Independent witnesses are counted once per book family and once per modern identifier.
- **Supported:** at least three independent witnesses give one genus and none differs.
- **Ruled out** (for "points to one plant"): at least two independent witnesses with confirmed label readings give different genera.
- **Still plausible:** one or two witnesses agree.
- **Insufficient evidence:** no confirmed label.

A name ruled collective removes its pattern-only pictures from every pool before the lock.

**Commonness of a use or property.** Ten agents build the tables; two of them recheck a 15 % sample.
- Fix the property list from the tier A rows: brings on menses; stops menses; aids conception; prevents conception; expels a fetus or eases birth; cools pain or swelling; sleep; eyes; wounds; womb.
- Take four readable sources from different families that are organised by simple. Candidates are Macer (cpp 10a 159), LJS 236, the Old English Herbarium edition and a Circa instans witness (Casanatense 459 or Wellcome 626).
- For each, record for *every* plant entry in the source, not only the working names, whether it states each property.
- A property is **common** if 20 % or more of all entries state it in at least two sources, and **specific** if 5 % or less do.
- An association counts as evidence only if the property is specific. An unstated property is "no evidence", never "no".

**Recipe-list claims** (Trotula 142, the V38 pair):
- For every recipe in the same book with five or more plant ingredients, count how many are among working names whose P verdict is not *Weakened* or *Ruled out*.
- The claimed recipe must lie in the top 5 %.
- For the pair, count how many recipes anywhere in the four sources contain both plants, by purpose.

**Saved.** `results/labels.tsv`, `results/passages.tsv` and `results/commonness/<source>.tsv` with page references.

## 11. Shared sources and picture order

**Rule, fixed now.**
- **Statistic.** That of `tools/order_control.py`: neighbour pairs at distance 1.
- **Sequences for MS 408.** Exactly two: the 134 large drawings in present folio order, and the two leaves of each bifolium as neighbours.
- **Books.** Every catalogue book with at least 40 mapped entries, one result per family.
- **Names.** The primary set is the names not *Weakened* or *Ruled out* in this review. Any name whose cited comparison comes from the tested family is excluded, because naming neighbours from neighbouring pictures would create the order. The secondary set is all 71 names as they stand.
- **Detection.** One-sided permutation p ≤ 0.0025 with 10,000 shuffles (about 20 tests), which must survive removal of the single longest matching run.

**Controls before MS 408.** The known relatives must be recovered at this threshold and no unrelated family pair may be: M.873 with Wellcome 626, the three Dioscorides books, and Florence with Pavia. `tools/order_power.py` logic is rerun at the new threshold in a new script, on labelled books only.

**Reading the result.**
- **Detection:** *Supported* for "shares entry order with family F". It does not show that pictures were copied; that is the model test of section 5.
- **No detection:** *Weakened* only if at least 75 % of the names tested came through this review without being *Weakened* or *Ruled out*, **and** the recomputed power for that family is at least 80 %. Otherwise *Insufficient evidence*.
- **Never *Ruled out*:** a lost or rearranged source cannot be excluded.

**Single drawings.** Links to a named source picture go through the matching trials and the threshold T of section 5.
- Where a claim cites several related books (Pavia with Bologna; Wellcome 336 with 626; Vienna with Naples), the family supplies one picture by seed and counts as one witness.
- Tradition-level claims with no specific picture or count get *Insufficient evidence*. Examples are the alchemical herbals, De balneis, German zodiac cycles and Italian origin.
- The provenance rows (parchment date, ownership) are record checks and are not tested here.

**Saved.** `tools/order_ms408.py` (new), `results/order.tsv` with every p value, `results/order-power.txt`.

## 12. Verdict table

*Still plausible* is everything not covered by another cell.

| Type | Supported | Weakened | Ruled out | Insufficient evidence |
|---|---|---|---|---|
| **P** plant name | P1 succeeded; claimed first of six for both readers; no P3; P2 not "not replicated"; control ratio ≥ 5 with tD ≤ 0.10; survives the challenger | P1 failed for both, or the rival is above for both, or P2 not replicated, or P3 with an excuse left; and fD / fT ≥ 3 | P3 seen by both readers and the coordinator; paint, cropping, damage, growth stage and rough drawing each rejected in writing; at most one true control contradicted | No test gave a both-reader result: part missing or hidden, or readers disagree on what is drawn |
| **R** same plant | Both pick the counterpart with two interior details each; the non-grouping feature passes; hR / f ≥ 5 | Both pick "none", another option or the recorded rival while judging the target complete | Both and the coordinator see a clearly drawn difference in a part that cannot vary within one plant, with excuses rejected | Either reader finds the target too incomplete, or fewer than two comparable parts |
| **K** and **S** shared model | R criteria, and both readers list at least T particulars | Not matched | Never | No T exists, or the picture is missing |
| **S** entry order | Detection under the section 11 rule | No detection, names mostly sound, power ≥ 80 % | Never | Any other non-detection |
| **V** container or plant part | Both readers give the positive evidence of section 7 | Both give the rival's evidence | Both and the coordinator trace the outline into a plant (or, for X rows, find a free object with mouth or lid) | Top or base hidden |
| **V** function | All N entries met for both; one entry excludes the rival; the profile passes its control objects | An N entry fails with an excuse left, or the rival's profile fits better for both | An N entry is contradicted on every member of the claimed group, for both and the coordinator | Fewer than three control objects, or the claim needs the text |
| **L** physical placement | Both and the coordinator agree on PQ1–PQ5; catch items passed | Both give the rival's answer but something is hidden | Both and the coordinator see the contrary (another sheet, outside the outline, joined to the other stem) | Readers disagree, or the junction is hidden |
| **L** belonging by layout | Physical link or enclosure | — | Never | Layout rules cannot be applied |
| **D** count | Both ranges contain the claimed value and exclude the rival's | Ranges overlap both | Both ranges and the coordinator's recount exclude the claimed value | Ranges differ by more than the hidden positions allow |
| **D** use | Arrangement present on the forming diagrams; held-out prediction passes; profile passes the control diagrams | Held-out prediction fails for both | Only where the use requires a count or a named order that both and the coordinator find absent | Two uses predict the same picture, or there is no held-out diagram |
| **N** name | Three independent witnesses, one genus | — | Two independent confirmed witnesses give different genera | No confirmed label |

**When readers disagree.**
- On an *observation* (what is drawn, where a line goes, a count beyond the hidden range): the result is *Insufficient evidence* for the test that needed it. Other tests on the row still count.
- On a *judgment* (ranking or match choice): the result is "mixed", which gives *Still plausible*.
- No third reader is added.
- The coordinator's own look may be reported but cannot turn a disagreement into *Supported* or *Ruled out*.

**Order of precedence.** Ruled out, then Weakened, then Supported, then Insufficient evidence, then Still plausible.

**Tier B plant rows** use P1–P3 only and cannot be *Supported*.

**Other fixed points.**
- "A dark globe in a pointed cup is sufficient for deadly nightshade": that special feature is asked on up to ten catalogue pictures labelled as other husked fruits (`alkekengi|halicacab|physalis`). The claim is *Ruled out* if both readers answer "yes, clearly" on one whose label both label readers confirm.
- "A medieval author gave both drawings the same name" stays untestable and is never inferred from P or R.

## 13. Adversarial check and what the coordinator must see

**Challengers.** Every provisional *Supported* and *Ruled out* gets one challenger. Every *Ruled out* gets a second, independent one. A challenger sees the row, all answers, the packets, the transcripts' file audit and the project records.

**Against Supported, the challenger checks:**
- whether a reader could have known the name (sealed fields, files opened);
- whether the "new" feature was in fact recorded anywhere in the project (a full-text search, not only the clerk's coding);
- the base rate, the false-yes rate and the transplant result for that prediction;
- whether a plant outside the line-up meets the same prediction. It may propose up to two; a script builds one further line-up with them and one reserve reader ranks it.

**Against Ruled out, the challenger checks:**
- each excuse in turn — paint over the outline, cropping, damage, show-through, growth stage, rough drawing, the wrong part taken for the right one — on the full page view and the neighbouring pages;
- whether the profile's "necessary" status holds for the whole claimed group.

**Rule.** An objection that the coordinator cannot answer from saved evidence moves the verdict one step (Supported to Still plausible, Ruled out to Weakened). The objection and the answer are both saved in `results/challenges/<row>.md`.

**The coordinator personally, for every Supported and Ruled out row:**
- opens the drawing at original pixels around the deciding part;
- answers the same closed question and records it before opening the readers' answers;
- views the six option sheets, or the matching sheet, or the overlay;
- reads the file audit and the challenger's report.

For all rows on F203, F204 and V38 the coordinator does this whatever the verdict.

## 14. Order of work, agents, and what to cut

| Step | Work | Agents |
|---|---|---|
| 0 | New scripts (gate, pools, line-ups, tiles, look-alikes, predictions, order), tested on medieval pictures only | 3 |
| 1 | Clerks: used features, grouping features, overlay coordinates | 14 |
| 2 | Label readers: control key audit, names, passages | 20 |
| 3 | Profile writers (two per tier A name, one per tier B name) | 31 |
| 4 | Decoy makers | 12 |
| 5 | Function and use predictions (writer and checker) | 6 |
| 6 | Masking and QC of line-up pictures and missing control masks | 12 |
| 7 | Pilot of GQ on extra labelled pictures | 4 |
| — | **Lock.** Nothing above opens MS 408. | — |
| 8 | Stage A descriptions: 19 large and control batches, 16 small batches, two readers | 70 |
| 9 | Objects | 18 |
| 10 | Placement, block 1 first | 16 |
| 11 | Diagram and bath counts, with control diagrams | 32 |
| — | Scripts: base rates, primary predictions, look-alikes, transplant test | — |
| 12 | Small drawings in grey and tiles | 20 |
| 13a | Line-ups wave 1: all control line-ups plus about 31 MS 408 drawings | 42 |
| 14 | Matching trials | 28 |
| — | **Gate:** control rates computed | — |
| 13b | Line-ups wave 2: the remaining 55 or so, only if tT / tD ≥ 2 | 22 |
| 15 | Order test (2) and commonness tables (10) | 12 |
| 16 | Challengers (up to 50), file audit (2), report (3) | 55 |
| | **Total, with 33 in reserve for voided readers** | **417** |

The wave 1 drawings are the repeated identifications listed in the goal file plus pansy, castor, herb Paris and water lily.

At most 14 agents run at once. Steps 1–7 run together; steps 8–11 run together after the lock; steps 12, 13a and 14 run together.

**If a stage fails.**
- **Pilot:** a question under 70 % agreement is dropped, not repaired a second time.
- **Fewer than 24 usable controls after replacement:** line-ups run for the record, but no plant row is *Supported* or *Weakened* by them.
- **Control ratio under 2 at the gate:** wave 2 is not run (22 agents saved). Plant verdicts rest on P1–P3 alone, capped at *Still plausible*, and the report opens with that failure.
- **No threshold T:** model claims stop at *Still plausible*; nothing is rerun.
- **A reader's audit fails:** replace it from the reserve. If the reserve is spent, the item is *Insufficient evidence*.

**Cut first, in this order, when agents run short:**
1. The eight vessel-parallel trials.
2. Tier B profiles.
3. Tiles for small drawings that have no claim.
4. Abdomen and waterline grading beyond the pages named in section 9.
5. Commonness tables for properties tied to no tier A row.

**Never cut:** the controls and decoys, the lock, the file audit, block 1 of placement, the challengers and the coordinator's personal viewing.