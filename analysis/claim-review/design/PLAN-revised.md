# Test plan · MS 408 claim review (illustrations and readable sources) · final

Revised 21 December 2026 by the planner after four refutation reviews; it replaces `design/PLAN-draft.md`. No MS 408 photograph, crop or packet view was opened. I read text records that describe the drawings (register rows, corrections, recorded counts), so the diagram predictions are not naive; only the readers' observations are fresh.

Review root: `./analysis/claim-review/`. New files go under `design/`, `packets/`, `readers/`, `results/`, `gallery/` and `tools/` of that root. No existing file is edited, new scripts get new names, and nothing is written under `/tmp`.

**What the review can change for reading.**
- Only *Supported* plant names, same-plant pairs and placements may be used as anchors for text tests.
- The control rates of section 3 say how much weight an anchor carries. Each Supported name is printed with the expected number of false Supported names in its group.
- Most plant names will probably end as *Still plausible*, which leaves us no closer to reading. The report says so row by row.
- Most use claims for diagrams and baths will end as "two uses predict the same picture" or "needs the text". These also leave us no closer; they mark what only the text can settle.

## Coverage of the goal file

| Goal section | Status here |
|---|---|
| 1 Existing research | Covered by the merged register (1,442 rows) and the corrections file |
| 2 Plants as anchors | Drawing side covered (sections 1–4). Source record per surviving name in section 15. Cross-reference to the writing deferred |
| 3 Repeated identifications | Picture side covered (section 5). Text comparison deferred |
| 4 Historical vocabulary | Partly: name rows (section 10) and the source sheets (section 15). Full vocabulary deferred |
| 5 Expected content of a page | Partly: topic order and stated properties per surviving name (section 15). Predictions about MS 408 text are written from those sheets in the text stage |
| 6 Property matrix | Source side only, with yes / explicit opposite / not stated (section 15). Search in the writing deferred |
| 7 Plant parts and labels | Covered: classes of the 238 small drawings (section 6) and physical belonging of ink runs (section 8). Reading of labels deferred |
| 8 Vessels | Covered for construction, function and position (section 7). Inscriptions deferred |
| 9 Recipes and formulas | Source side only: recipe-list tests (section 10). Formulas deferred |
| 10 Numbers | Only the diagram counts (section 9). Rest deferred |
| 11 Reproductive medicine, baths, astrology | Picture side covered (section 9). Vocabulary deferred |
| 12–15, 17, 20 | Out of scope: they need the writing, which stays uninterpreted |
| 16 Independent agents | The method of this review |
| 18 Evidence register | Partly: a scripted register page in `gallery/` (section 16) |
| 19 Reporting | Section 16 |

## 0. Common rules

**Roles.** Each is a separate agent with a fresh context, and no agent holds two roles.

| Role | Sees | Never sees |
|---|---|---|
| Clerk | Project text records | Any image |
| Profile writer, use writer | Plant names or use names, text sources, the examples released to writers | MS 408, the withheld control examples, which name is claimed |
| Decoy maker, pair-decoy maker | Control pictures and the catalogue | MS 408 |
| Masker, cropper of medieval pictures, design judge, guess checker | Medieval pictures | MS 408, the purpose |
| Label reader, pool approver | Medieval page images, written catalogue fields | MS 408 |
| Recall prober | A list of folio numbers, no image | Everything else |
| Describer, object reader, census reader, placement reader, counter, line-up reader, matcher, tile reader, blind cropper | Only the packet handed over | Names, claims, PLANTS.md, the register, other readers |
| Challenger | Everything | — |
| Coordinator | Everything, after the lock | — |

**Scope.**
- Tier A rows get every test of their type.
- Tier B rows get only what the same answers yield at no extra reader cost, plus the items named below.
- Tier C rows are listed as *Not tested*.
- H011 and H003 occur in both P1 and P4 and are merged, giving 87 tier A drawing claims.
- **Not tested is a sixth status and is not a verdict.** A row with no question, sample item and verdict cell gets *Not tested* with its reason. It never defaults to *Still plausible*.
- `tools/coverage.py` (new) reads `design/coverage.tsv` and refuses the lock unless every tier A id maps to a named question, a sample item and a verdict cell, or to a Not tested reason.

**Reader rules, all image stages.**
- A reader opens only files in its packet directory. `tools/look.py pic` and the catalogue are off limits to readers.
- Every packet has a manifest with sha256 sums.
- A script audits each transcript for files opened. Any outside file voids that reader's answers, and a reserve reader replaces it.
- Readers 1 and 2 get differently composed batches (two seeds).
- Writing in MS 408 is treated as ink marks with a position and never read. The sign dictionary of AGENTS.md is deliberately not handed out.
- Each item ends with a sealed field: "Did a plant name, a manuscript or a published identification come to mind? Write it here."

**Answer conventions.** Every closed question also offers `part not drawn`, `cut off or hidden (edge, fold, paint, stain, hole)` and `drawn but unclear`. Each answer carries a flag, `clear` or `doubtful`. A both-reader result needs two `clear` answers.

**Lock.** Fixed and checksummed in `design/LOCK.sha256` before any MS 408 view is handed to a reader:
- the register with its merged rows, the row types of sections 5 and 10, and `design/coverage.tsv`;
- questionnaires, glossary, equivalence table, profiles with their final N and T status, the question order, decoy claims;
- approved picture pools, line-up compositions and seeds, the list of recall-flagged rows;
- control lists with the writer/withheld split, look-alike rules, the order rule, the rule for MS 408 decoys, and the verdict rules of this plan.

Anything decided later is **exploratory**. A test whose outcome is already in `history/recorded-counts.tsv` or another project record is exploratory however it is run.

**Departures from PROTOCOL.md.**
1. Line-up readers are fresh agents, not the describers. Each answers a fixed short form, the same for every item, and `tools/gate.py` (new) hashes it before the line-up path is revealed.
2. Fillers are two random names, one nearest the claimed name and one nearest the rival, not four random.
3. Each option shows two pictures from two book families (one picture in the one-picture stratum).
4. Predictions are written per name as a profile, and a script picks the per-drawing prediction.
5. Supported, Weakened and Ruled out for plants need the control licences of section 3. "Necessary" needs confirmation on labelled medieval pictures.
6. No third reader. Disagreement about what is there gives *Insufficient evidence*.
7. Rival names outside the 71 working names get a picture pool by the same written-field rule (`tools/pool_rivals.py`, new).
8. Controls carry decoy claims, and MS 408 drawings carry script-made decoy claims.
9. The status *Not tested* is added.

**Defects in the existing material, settled before the lock.**
- `design/controls.tsv`: C11 is keyed Teasel but labelled CALAMENTA NIGRA. C19 and C36 carry the same label, Camedreos, keyed to Germander and to Speedwell. C12, C17, C24 and C27 rest on labels the N register calls shared or uncertain. C20 was an error case in the earlier calibration. 25 of the 36 have an empty taxon field.
- `packets/controls/masked/` lacks C09, C11, C15, C29 and C32.
- `tools/pool.py` admits pictures by genus or by label pattern alone. Run today, it gives 11 fresh "Pansy" pictures of which only cotton-132-02 (Viola lutea) is a pansy. All three "Wood anemone" pictures are A. coronaria or A. hortensis. The "Speedwell" pool is mostly Camedreos with Teucrium taxa. The orchid pool holds m873-147-03, catalogued as castor.
- `history/pool.txt` and `history/fresh-pictures.txt` disagree for daisy, self-heal, butterbur and bittercress.
- The label pattern `radix|root|semen|seed|folia|cortex|lignum|gumm` matches six catalogue labels, none of them a usable part control.
- `tools/order_power.py` fixes 60 names and p ≤ .01. After the family exclusion of section 11, 37–44 of the assigned large drawings remain by my count (a reviewer counted 33–39).
- `design/strict-pool.tsv` is a reviewer's unverified list. It may be used only as the starting list for pool approval.

## 1. Generic questionnaire for a plant drawing (GQ)

**Who.** Two describers per item.

**Sample for stage A (after the lock).**
- All 134 large and 238 small MS 408 drawings.
- The 48 masked plant controls of section 3.
- 30 part controls: a cropper who sees no MS 408 cuts roots, single leaves, bulbs or flower heads with a clean margin from labelled medieval pictures not used elsewhere, chosen by seed 20261221.
- Any prepared-material controls (cut, tied or bundled drugs) that label readers find in the Tacuinum and shop scenes on disk.

Large drawings and controls are mixed 10 to a batch (about 23 batches). Small drawings go 15 to a batch (16 batches).

**They see.** `packets/drawings/<id>.jpg`, for small drawings also `packets/context/<id>.jpg`, and the masked control crops under neutral numbers. Names, claims, folio labels beyond the ID, and which items have claims are kept from them.

**Glossary, given to readers and profile writers alike.** The questions describe what the eye sees.
- A *terminal body* is each separate body at the end of a stalk. A composite head counts as one body.
- A *blade* is each separate flat green unit, whether a botanist would call it a leaf or a leaflet.
- A *ring of blades* is three or more blades from one level of an axis.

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
| G11 | Blade insertion on the axis | opposite pairs / single, alternating / rings of 3 or more / pairs below and single above / attachment unclear / no stem leaves |
| G12 | Leaf attachment | distinct stalk / stalkless, narrowed base / stalkless, blade clasps or surrounds the stem / stalk meets the middle of the blade / mixed |
| G13 | Blade division | undivided / lobed less than halfway / cut more than halfway, parts joined / separate blades from one point (3, 4, 5, 6–7, more) / separate blades in two rows on an unbranched side axis (1–3, 4–7, 8+ pairs; end blade yes or no) / repeatedly divided into fine segments / two forms on one plant |
| G13a | Where blades form a ring: does the axis continue beyond the ring? | yes, with further rings or flowers / no, the ring ends the axis / no ring |
| G14 | Outline of a blade | thread-like / long and narrow (over 4 to 1) / oval or lance / round or kidney / heart with a notch at the stalk / arrow or spear with backward basal lobes / wedge or fan |
| G15 | Margin | smooth / fine regular teeth / coarse teeth / scalloped / spines at the tips |
| G16 | Veins drawn | none / midline only / parallel lengthwise lines / side veins from a midline / radiating from the stalk point |
| G17 | Leaves up the stem | same shape and size / same shape, smaller upward / different shapes below and above |
| G18 | Position of terminal bodies | one at the stem top / several, each ending its own branch / dense cluster at the top / along an upright axis above the leaves / in leaf angles along the stem / on leafless stalks from the base / hanging on one side of a curved axis / none drawn |
| G19 | Number of terminal bodies | 1 / 2–3 / 4–7 / 8–20 / more than 20 |
| G20 | Form of a terminal body, first kind | ring of separate rays or petals round a centre (3, 4, 5, 6, 7–12, more) / tube, bell or trumpet / closed ball or bud / brush or tuft of threads / irregular or two-lipped / dots or beads / cup with something projecting |
| G21 | Under the terminal body | nothing / cup with pointed teeth / scaled or tiled cup / collar of leaf-like parts / swollen ball |
| G22 | Form of a second kind of terminal body, if any | none / round and smooth / round with a crown, disc or teeth on top / long pod or horn / spiny or bristly ball / ribbed or segmented / bunch of small round bodies |
| G23 | Two kinds of terminal body on the same plant | both / one kind only / cannot be told apart |
| G24 | Climbing organs | none / thin coiled tendrils / the stem itself winds / hooks or clinging rootlets |
| G25 | Marks on blades | none / one dark mark per blade / several dots / coloured band or tip |
| G26 | Colours of root, leaf, flower and fruit; does paint overrun the outline? | colour words; yes / no |
| G27 | Non-plant attachments | none / animal / face or limbs / vessel-like object |
| G28 | Condition of each part | fully visible / cut by the edge / in a fold / under paint, stain or hole / faint |
| G29 | Note, at most 40 words, no plant names | free text |

G26 is recorded but used in no prediction.

**Scoring conventions fixed now.**
- G20 and G22 are pooled as "terminal-body form". A profile entry for flower form or for fruit form is met if any described kind of terminal body fits it.
- Equivalences: "separate blades in two rows" (G13) equals "opposite pairs on an unbranched side axis" (G11). "Separate blades from one point" (G13) equals "a ring of blades that ends its axis" (G11 with G13a). A profile entry may not discriminate across equivalent options.

**Extra questions for small drawings.**
- **S1 class:** complete plant / abbreviated plant (root and shoot joined, few leaves, no flower) / plant part (root, leaf, leafy shoot, flower or fruit, stem piece) / prepared material / uncertain object / vessel-like object.
- **S2 what the class rests on** (tick all): rootlets or root hairs / cut face showing rings, pith or a hollow / venation / attachment scar / binding / outline only / colour only.
- **S3 relation to the neighbour:** separate / touches / overlaps / joined by a continuous line.
- A flat cut face counts toward "prepared material" only where no shoot rises from it, or where a tie, a peel or a second cut face is also present.

**Special-feature block.** After a describer's GQ answers for an item are hashed by `gate.py`, six closed special-feature questions open for that item (section 2). Every item gets six, so the block does not show which items carry claims.

**Rule.** For each question the script records agree-clear, agree-doubtful, disagree or unseen. From agree-clear answers it computes the base rate of every option among large drawings, small drawings and controls.

**Pilot before the lock.** Four agents answer GQ on 12 extra labelled pictures (seed + 1, not among the controls). Any question with raw agreement under 70 % is reworded once or dropped. This is the only time question wording may change.

**Stage M before the lock.** Two describers answer the final GQ on the masked medieval picture deck: every approved pool picture that can enter a line-up or confirm a profile, about 360 pictures, 12 per agent. No MS 408 image is involved. Stage M supplies the pictorial profiles, the question order and the status checks of section 2.

**Saved.** `readers/A/…`, `readers/M/…`, batch manifests, `results/gq.tsv`, `results/gq-medieval.tsv`, `results/base-rates.tsv`.

## 2. Plant-specific predictions

**Profile writers.** Two per tier A name and one per tier B name, about 135 and 80 names. They get shuffled lists of 12 names with the taxonomic level of each, the glossary and the equivalence table. They may use botanical knowledge and local text sources. They see no image, folio, register, PLANTS.md or `voynich.tsv`, and are not told whether a name is claimed, rival, decoy or filler.

**The profile sheet.** For each GQ question the writer gives the options the plant allows and a status:
- **N, necessary.** True of every member of the named group at every stage at which the part exists.
- **T, typical.** True of most members or stages.
- **–.** No prediction.

Opposite against alternate insertion (G11), stem number (G4) and symmetrical branching (G8) may be at most T at this step. Each N or T entry carries a one-line basis. A writer may add at most two **special features** that GQ does not capture, each as a neutral closed question in plain shape words with the options `yes, clearly` / `something like it` / `nothing of the kind` / `part not drawn`.

**Pictorial check of every profile (from stage M).**
- An entry keeps status **N** only if both writers gave N and no approved picture of that name clearly shows another option, with agree-clear answers from at least three independent families. Otherwise it becomes T. The same test may raise G4, G8 or G11 from T to N.
- **Historical names with no agreed modern plant** (lunaria, bistorta, dragontea) get a pictorial profile only, built from the approved labelled pictures not cited in PLANTS.md. An option found in every family may be T, or N with three families. The verdict is worded "fits the pictures labelled bistorta". Where the labelled pictures disagree among themselves, the row is *Insufficient evidence* for that reason.
- **Question reliability.** For each question, reliability = (share of same-name picture pairs from different families giving the same option) − (the same share for different-name pairs). Questions are ordered by reliability, highest first. A question with reliability of 0.10 or less cannot be a primary prediction and cannot rule out.

**What counts as new.** A clerk codes every project statement about a drawing to GQ questions or special features, from the register (`evidence_used`, `conflicts`, `rivals`), the PLANTS.md entry, the `features`, `detail` and `caution` columns of `voynich.tsv`, both atlas tables and the notes in `refs`. A question is **used** for that drawing if any record states or implies its value. Everything else is **new**. A second clerk recodes 20 %; under 85 % agreement the whole set is recoded by two clerks.

**From profile to locked prediction.** `tools/predict.py` (new) runs after stage A.
1. It reads only G1, G2 and G28 of the target drawing, to learn which parts both describers marked present and visible. It reads no other answer of the target.
2. A question **discriminates** claim X from rival R if:
   - both writers give X the same status and their option sets overlap;
   - R's allowed set, the union of both writers, shares no option with that overlap, also after applying the equivalence table;
   - in stage M most pictures of X fall inside X's set and most pictures of R fall outside it. If R has fewer than two approved pictures the row is flagged "rival not pictured".
3. The **primary prediction** is the first discriminating new question, N before T, in reliability order, that concerns a part marked present. One reserve question is fixed for each presence pattern.
4. X's set must have a base rate of 50 % or less among MS 408 drawings of that size. If not, the script takes the next question.
5. If none exists, the row is exploratory for this test.

**Dry run before the lock.** `predict.py` runs on the profiles alone for every presence pattern and reports how many tier A rows have a usable question. If over half have none, the report states at the gate that *Supported* is out of reach for those rows.

**Special features.** Each MS 408 drawing with a claim gets the special features of its claimed and rival names, filled to six with seeded features of other names. Unclaimed drawings get six seeded ones. Every special feature is thus also asked on at least eight drawings where it is a decoy, which gives its false-yes rate.

**Outcomes per claim.**
- **P1, primary prediction:** both describers inside X's set, clear (*succeeded*); both outside (*failed*); otherwise *mixed*, *unseen* or *none available*.
- **P2, replication of cited features:** share of the cited features that both describers confirm. Two thirds or more is *replicated*; one third or less is *not replicated*.
- **P3, necessary feature:** any question where X has confirmed status N and both describers clearly answer outside X's set.
- **Transplant test:** each claim's primary prediction is also scored on a seed-chosen other drawing of the same size.

**Saved.** `design/profiles/<writer>/<name>.json`, `design/profiles-final.tsv`, `design/question-order.tsv`, `design/used.tsv`, `results/predictions.tsv`, `results/transplant.tsv`.

## 3. Controls: true claims, decoy claims and what a pass is worth

**Control sets.**
- **C01–C36, two-picture controls.** The existing list after the key audit.
- **C37–C48, one-picture controls.** Twelve more labelled drawings by `controls.py` logic with seed 20261222, allowing a second control for a name from another family. Their line-ups show one picture per option, as the line-ups of one-family names must.
- **O01–O12, organ controls.** Twelve of the 30 part crops, chosen by seed among those whose name has fresh pictures in two other families. Their options are cropped to the same organ by the medieval cropper.

**Key audit (label readers).** Two label readers read each control's caption on the unmasked page. A control stays only if both read a label whose name row (section 10) is Supported for the keyed plant at the stated rank. Dropped controls are replaced with the next seed. Minimum 30 two-picture and 10 one-picture controls. With fewer than 24 two-picture controls the control stage has failed. The five missing masks are made.

**Independence of the control's own pictures.** A true control must not win because its option picture descends from the same model.
- The options exclude the control's own family and every book that `history/order-control.txt` links to the control's book at p ≤ .01 (today marciana with well626 and rome, m873 with jac and rome).
- Two design judges see each control beside each picture of its true name and answer: same design / possibly / independent. A picture either judge calls "same design" is replaced by seed from another family. If none is left, the control is excluded from the rates.

**Decoy makers.** Each control gets two decoy claims from two different makers; each maker takes three controls. A maker sees the masked control, the true name and the 71 working names, and may open at most two catalogue pictures per candidate name. These are logged and become "cited" for that control. The task mirrors what the project did:
1. Find the best-looking *wrong* working name, excluding the true genus and any name that shares the label.
2. Write a PLANTS.md-style entry for it with cited features, and name the second-best wrong name as its rival.
3. Maker 1 also writes the same kind of entry for the true name, with the decoy as rival.

If both makers pick the same name, maker 2's second choice becomes the second decoy. Organ controls get one decoy.

**Used features on controls.** A clerk codes the entries to GQ. A script then marks further questions as used, in reliability order, until the control's count of used questions equals the median count among tier A MS 408 drawings of that size.

**Claims per control.** True claim against decoy 1; decoy 1 against its rival; decoy 2 against its rival. The true plant is absent from both decoy line-ups. Three reader pairs rotate so that no reader sees a control twice. Control items are mixed with MS 408 items.

**Licences.** The unit is the control drawing. *Pass* means meeting the mechanical Supported criteria of section 12; *fail* means meeting a Weakened criterion. L(k, n) and U(k, n) are the one-sided 90 % Clopper–Pearson lower and upper limits.
- T = controls whose true claim passes. D = controls where **either** decoy passes.
- **Supported is licensed** if T ≥ 8 and L(T, n) / U(D, n) ≥ 2.
- If only the smoothed point ratio (T + 0.5) / (D + 0.5) is 2 or more, a pass is *Still plausible (passed; weak evidence)*, with the numbers stated.
- Otherwise the method cannot tell a true name from a well-chosen wrong one. No plant row is *Supported*, and the report says so in its first paragraph.
- **Weakened is licensed** if L(fails of decoy 1, n) / U(fails of true claims, n) ≥ 2. Otherwise a fail is *Still plausible (failed; true names fail about as often)*.

| Controls in the stratum | True passes needed with 0, 1, 2, 3 controls showing a decoy pass |
|---|---|
| 36 | 8, 12, 15, 17 |
| 30 | 8, 11, 14, 17 |
| 12 (one-picture or organ stratum) | 8, 10, 12, not possible |

Each stratum licenses only its own rows: two-picture line-ups, one-picture line-ups, organ claims.

**Ruling out on a drawn feature.** A question may rule a name out only if at least five true controls carried a confirmed N entry on it with clear answers and none was contradicted. Otherwise a P3 on that question stops at *Weakened*.

**MS 408 decoy claims (after stage A).** Controls differ in style from MS 408, so the error rate is also measured on MS 408 itself.
- A script draws 40 drawings by seed from those with a real line-up.
- For each it picks the working name, of another genus than the claim and its recorded rivals, whose profile agrees with the stage A answers on the most **used** questions of that drawing. This mirrors a name chosen for its look.
- The decoy's rival is its nearest-profile working name. It gets P1 on a new question, P3 and its own line-up with other readers; the project's name and rivals are absent.
- With R passes among N real claims and M among the 40 decoys, Supported stays licensed only if (R + 0.5) / (N + 1) is at least twice (M + 0.5) / 41. A point ratio is used because real claims are a mixture of right and wrong names.
- If transplanted primary predictions pass more than half as often as real ones, P1 counts for no row.

**Printed with every Supported name:** the stratum's T, D and n, U(D, n) × the number of MS 408 claims tested in that stratum (the expected number of false Supported names), and the MS 408 decoy count.

**Saved.** `design/decoys.tsv`, makers' entries and picture logs, `design/design-judgments.tsv`, `results/control-rates.tsv`, `results/ms408-decoys.tsv`.

## 4. Picture line-ups

**Pools.** Each working name and rival gets a pool defined at the rank and form the claim states (pansy type, ribwort type, wood-anemone type, tuberous orchid). `tools/pools2.py` (new) proposes entries from written fields. Two pool approvers accept or reject each entry from label, common name, taxon and register note:
- An entry whose taxon or common name states a plant outside the claimed rank is rejected (sweet violet for pansy, Teucrium for speedwell, castor for orchid, Poterium spinosum and Pimpinella for burnet, scammony for bindweed, fleawort and P. coronopus for ribwort).
- A bare label with no taxon is admitted only if its name row is Supported for that plant. A label ruled collective supplies no picture.
- One picture never serves two options. The approved pools and their counts are published in `design/pools.tsv`.
- m873-178-04 (UIRGA PASTORIS I(D EST) BITBAT) is withheld from the teasel pool unless both label readers and both approvers accept it.

**Sample.** The 87 tier A drawings, three claims for each of the 48 plant controls, two for each organ control, and the 40 MS 408 decoys. Tier B plant rows get no line-up.

**Options.** Six plants, lettered in a per-reader random order:
- the claimed name and its register rival;
- two fillers drawn at random from the other working names;
- one filler whose profile is nearest the claimed name's and one nearest the rival's (fewest differing GQ entries, other genus).

For F237 round birthwort takes one random-filler slot as a reviewer-proposed rival, flagged, if its pool holds a picture.

**Pictures.** Two per option from two independent families, chosen by script with seed 20261221. Excluded: every picture cited in PLANTS.md or logged by a decoy maker for that item; for a control, its own family and linked books; for an MS 408 drawing, any book named in an S or K claim about it. Vienna, Naples and M.652 count as one family; so do the Old English and Pseudo-Apuleius books, and Florence, Pavia and Bologna. All six options show the same number of pictures.

**When pictures are short.**
- Claimed name with approved pictures in one family only: a one-picture line-up, licensed only by the one-picture stratum.
- Claimed name with no approved picture: no line-up, and the row cannot rise above *Still plausible*. Today this applies to masterwort, bogbean, twinflower, baneberry, columbine, moss, artichoke, cypress, daisy, self-heal, butterbur and bittercress. Pool approval will probably add pansy, wood anemone or speedwell to one of these two groups.
- Rival with no picture: a third random filler takes its place and the row is flagged.
- Organ claims (F071 bulb, F213 rootstock, F220 leaf, and any other the clerk flags from the claim wording) use options cropped to the same organ and the organ stratum.

**Captions are masked.** Maskers propose boxes over all writing on the deck pictures, a script fills them as `tools/mask_controls.py` does, and two QC agents check for legible names. Where a mask would hide part of the plant the writing stays, and the item is flagged `caption-visible` and analysed separately.

**Drawing-free check before the lock.** Guess checkers see only the six option sheets of each composed line-up and name the option they think is under test. If the claimed name is picked in more than 25 % of line-ups (chance is 17 %), the random fillers are redrawn once with seed + 1. If the rate stays above 25 %, the two near fillers are replaced by random ones, as the protocol had it. The final rate is reported beside the control rates. MS 408 decoy line-ups get the same check when they are composed.

**Recall probe before the lock.** Three recall probers, with no image, are asked for each folio of a claimed large drawing: "Which plants have been proposed for this drawing? Up to three, or none recalled." A row is **recall-flagged** if any prober names the claimed plant or its rival at genus level, or if a reader later writes that name in a sealed field.

**Sequence per item.**
1. View the drawing and answer the short form LF: G1, G2, G7, G11, G13, G18 and terminal-body form, plus the sealed field.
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

Also reported: first-place rates of random and near fillers, and the share of LQ3 = yes.

**Recall-flagged rows.** A flagged row that otherwise meets Supported gets a part-crop repeat. A blind cropper cuts two views by a fixed rule: the terminal bodies with a 10 % margin; a stretch of stem with at least two leaves, without flowers or root. Two fresh readers rank the same six options from the crops. The row is Supported only if the claimed name is again first for both and no sealed field names it. Otherwise it is *Still plausible (possible recall)*. A recall-flagged rival cannot weaken a row through "rival above" alone. Pass rates are printed separately for flagged and unflagged rows.

**Saved.** `design/pools.tsv`, `design/lineups.tsv`, `design/guess-check.tsv`, `design/recall.tsv`, `packets/lineups/<item>/`, `readers/B/…`.

## 5. Repeats, counterparts and shared models

**Relation claimed.** Before the lock a clerk records for each R and K pair the relation the register states: same organ, same species or plant, same genus, or same family or group. Genus and group rows include the five poppies, H002 with H037, H043 with H112 and F198 with F205.

**Who.** Two matchers, eight trials per agent, all views in greyscale from `packets/grey/`. No matcher sees the same target twice.

**Sample (about 255 trials).**
- About 45 tier A pairs from R1, with sets split into pairs.
- Six further K pairs inside MS 408 (K009, K014, K015, K019, K022, K039).
- About 13 tier A links to an outside picture (S and K rows), 8 vessel-parallel trials and the castle trial of section 9.
- 20 foils: targets with no recorded counterpart and six look-alikes.
- Runner-up trials: for up to 20 targets the highest-graded recorded partner that the project did not adopt is offered among look-alikes, with the adopted partner absent. A clerk extracts these from the register and its sources by that fixed rule.
- Control trials, below.

**A trial.** One target and six lettered options plus "none": the claimed counterpart, the recorded rival counterpart where one is named, and look-alikes.

**Look-alikes.** A clerk lists the features that led to each grouping. A script picks the drawings of the same size class that agree with the target on the most of those features in stage A and have no recorded link to it. For outside pictures the look-alikes come from the same book by seed.

**Controls, all from labelled books.**

| Class | Number | Purpose |
|---|---|---|
| Model pairs: the same entry in Florence and Pavia, Vienna and Naples, or M.873 and Wellcome 626 | 30 | Hit rate for a shared model; sets T |
| Same plant, unrelated book, partner present | 30 | Hit rate hR; false rate for T |
| Different plants by the same hand: neighbouring entries of one readable book, by script | 30 | False rate for T on pairs inside one book |
| Same genus, different species, in unrelated books | 12 | Hit rate for genus and group rows |
| Partner absent ("none" is correct) | 20 | False-match rate |
| Searched decoy pairs: a pair-decoy maker finds, for a labelled target, the best-looking drawing of a *different* labelled plant, following the project's search instructions | 24 | False-match rate for a partner that was picked for its look |

**Questions.**
- **MQ1.** "Which lettered drawing, if any, goes with the target?" For the chosen one: same plant or plant part / close relative, clearly not the same plant / alike only in habit. Or: none of these / target too incomplete to judge.
- **MQ2.** "List up to four shared interior details: line junctions, counts of parts, internal marks, order of parts along an axis. Not colour and not the overall outline." Each with its place.
- **MQ3.** One detail that differs.
- **MQ4.** "Do the two agree in arbitrary particulars that a second drawing from nature would not repeat?" yes / no / cannot tell. List them.

**The feature not used for the grouping (no reader cost).** From stage A, take the GQ questions outside the grouping list that both describers answered clearly on the first drawing and whose answer has a base rate of 25 % or less in the second drawing's size class. The second drawing must give the same answers more often than each of the five look-alikes, with at least two matches. With fewer than two usable questions the test is exploratory. Searched decoy pairs get the same test.

**Rules.**
- **Hit** for a same-plant or same-organ row: both matchers choose the counterpart as "same plant or plant part", with two interior details each. For a genus or group row "close relative" also counts, and neither drawing's own P row for that group may be Weakened or Ruled out.
- **False-match rate f** is the larger of two rates: accepted searched decoy pairs, and matches made on foils and partner-absent trials. The runner-up rate is reported beside it. If runner-up pairs are accepted at half the rate of adopted pairs or more, no R row is Supported.
- **Licence for R rows:** at least 8 hits among the same-plant controls and L(hR) / U(f) ≥ 2, with the limits of section 3. Genus rows use the same-genus controls for the hit rate.
- **Threshold T for shared-model claims (K and S).** T is the smallest number of MQ4 particulars reached by 80 % of the first 15 model pairs. It stands only if at least 11 of the other 15 model pairs reach it, at most 1 of the 30 same-plant pairs does, and, for pairs inside one book or inside MS 408, at most 1 of the 30 same-hand pairs does.
- If no such T exists, a shared model cannot be told from the same plant or from one draughtsman's habits. Every model claim is then *Insufficient evidence (no threshold)*.
- **Convention check.** For a K row that reaches T, each listed particular is put as a closed question to two readers on 20 seed-chosen drawings of the same size with no recorded link. A particular found on more than two of them is struck. The row keeps its result only if T is still reached.
- Ruled out applies only at the claimed rank. A species difference does not refute a genus or group row.

**Saved.** `design/pairs.tsv` with relation and grouping features, `design/lookalikes.tsv`, `readers/Q/…`, `results/pairs.tsv`.

## 6. The 238 small drawings

**Classes.** As in S1: complete plant, abbreviated plant, plant part, prepared material, uncertain object, vessel-like object.

**Three passes by three pairs of readers.**
- **C1.** Colour, whole drawing: the two describers of stage A.
- **C2.** Greyscale, whole drawing: two fresh readers answer S1 and S2.
- **C3.** Greyscale tiles: two other fresh readers. `tools/tiles.py` (new) cuts the drawing's box into nine tiles, shows them shuffled with gaps and keeps each tile's row for the script. Question: "Which structures occur in these fragments?" Tick: fine strands tapering to points / parallel veins / branching veins from a midline / radial units round a centre / stem with attached blades / flat face with rings, pith or a hollow / hatching or stippling only / binding or tie / none recognisable.

**Rule.** A class is *stable* if both C1 readers and both C2 readers give it, S2 is not "outline only" or "colour only" for both C2 readers, and the tile condition holds for both C3 readers:

| Class | Tile condition |
|---|---|
| Complete plant | Strands in a bottom-row tile, and veins, radial units or stem with blades in a tile of another row |
| Abbreviated plant | Strands in a bottom-row tile and stem with blades above, no radial units |
| Root | Strands |
| Leaf, leafy shoot | Veins or stem with blades, no strands |
| Flower or fruit | Radial units |
| Prepared material | Cut face without a shoot, or binding |
| Stem piece, uncertain object, vessel-like object | Tiles not applicable; C1 and C2 decide |

If the readers agree but the tile condition fails, the class is *outline-dependent*. Otherwise it is *unstable*.

**Control pass, fixed now.** The 48 plant controls, the 30 part crops and the prepared-material controls go through all three passes. The rule carries verdicts only if it calls at least 80 % of whole-plant controls complete or abbreviated, at least 80 % of part crops a part, and at most 10 % of whole plants with a flat crown prepared. If fewer than five prepared-material controls exist, that class is reported without a verdict.

**Saved.** `packets/tiles/`, `readers/C/…`, `results/small-classes.tsv`.

## 7. Vessels, look-alikes and built structures

**Who.** Two object readers, 12 objects per agent. Two census readers.

**Sample, under neutral numbers.**
- The 45 V objects and the 22 X look-alikes.
- The six central objects of the foldout (V135) and about 15 bath and foldout structures (V244–V253, V257).
- Historical controls of known kind, from local files only (next table).
- 10 plant roots or bulbs cut from control drawings, as non-containers.

Every proposed function and the V and X numbering are kept from the readers.

**Census.** Two census readers get the twelve whole vessel panels with no numbering and mark every freestanding made object with coordinates. A script compares the lists with V01–V45 and the X rows, and the coordinator checks every difference.

**Control classes.** A clerk lists the examples on disk in `design/object-controls.tsv` and splits each class by seed into examples released to the function writers and examples withheld as controls.

| Class | Examples on disk named in the project's notes |
|---|---|
| Albarello | Paterna (Cleveland 1945.28), Manises c. 1400–1420 (Cleveland 1953.287), Tuscan c. 1450 (Cleveland 1954.258), Deruta 1501, the Syrian jar of 1400–1425 |
| Turned wooden box | Krems limewood jar (MAK H 1723-1), Mary Rose canister 80A1537, boxes in shop pictures |
| Covered cup | Met crystal cup, the two Witz panels |
| Church vessel | Turku and Tuulos ciboria. Herrieden is not used; its use is undocumented |
| Distillation and furnace gear | Brunschwig, Science History Institute MS 2 f. 41r, Morgan M.873 f. 90r |
| Shop jars in pictures | Sloane 1977 f. 49v, the Hortus sanitatis woodcut, Cgm 243, Salzburg M II 180, Casanatense 459 oil vessels |
| Solid turned or decorative objects | The Mamluk and the 15th-century German candlestick (Met), balusters, finials, column drums, table feet and border ornaments found by label readers. At least 12 are needed |
| Bath structures | Morgan G.74 ff. 3r, 10r, 11r, Valencia ff. 26r, 32r, Fontana f. 23r, LJS 463 view 121 |

A class with fewer than three withheld examples cannot give *Supported* or *Weakened*, and the gap is recorded.

| No. | Question | Options |
|---|---|---|
| VQ1 | Relation to plants | stands free / joined to a plant by a continuous line / overlapped without joining |
| VQ2 | Top | open mouth with inner wall or far rim visible / lid drawn lifted or tilted / closed top continuous with the body / separate lid with seam or overhang / ends in knob, finial or spike only |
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
| VQ13 | Wall of the main body | straight / pinched at the middle / bulging |
| VQ14 | Neck and shoulder below the rim | none / neck only / neck and angular shoulder |
| VQ15 | Foot against body width | narrower, set inside / equal / wider than the body / no foot |
| VQ16 | Lid | none / sits inside the rim / overhangs the body / tied cover (cloth or skin) |
| VQ17 | Finial | none / plain knob / cross / figure / flag or spike |
| VQ18 | Hinge, clasp or lock | present / absent |
| VQ19 | For structures: what fills the area between two edges | wavy lines or blue wash, as liquid / plain / solid hatching / cannot tell. Also: feet or capitals on arches, staves or hoops, a rim with an opening, rays or shafts (tick) |

**Container evidence.** An object counts as showing container evidence only through an open mouth with far rim or inner wall, a lifted lid, or VQ9 other than "not shown". A lid seam alone does not count.

**Predictions per function.** One writer and one checker, who see the released examples but no MS 408 and no withheld control, give each function a profile over VQ. The entries below are the required minimum. Material cannot be read from a drawing, so every verdict concerns the drawn profile only.

| Claim | Must show (N) | Rival it must exclude |
|---|---|---|
| Container, not solid ornament or row marker (V01–V45) | Container evidence; VQ1 free | Solid: no mouth, lifted lid or interior |
| Plant part, not vessel (X rows except X19) | VQ1 joined, VQ12 positive, no container evidence | Vessel: free-standing with container evidence |
| X19 is a container (V065) | Container evidence or a lid seam with overhang on a free object | Solid block: plain faces, VQ12 cut face |
| Albarello profile (V070) | Pinched or straight wall, neck with shoulder, foot set inside or equal, no overhanging lid | Turned box: overhanging lid, foot equal or wider, knob |
| Turned wooden box (V072) | The reverse | Albarello profile |
| Stacked separate boxes (V074) | A full seam and overhang at each tier | One vessel: continuous outline across tiers |
| Covered cup (V094) | Stem with spreading foot and separate lid | Jar: no stem |
| Church vessel (V093) | Covered-cup profile with a cross finial, hinge or clasp | Secular cup. Without a cross, hinge or clasp the two predict the same picture |
| Distillation or furnace gear (V095, that part only) | Spout or beak, or a tube to a second vessel | Covered cup: no VQ7 or VQ8 feature |
| Candlestick (V078) | No container evidence; socket or spike at the top | Container |
| Glass, transparent (V09 row) | VQ9 things inside seen through the wall | Two objects, one behind the other |
| Lower drum a second receptacle (V129) | Container evidence on the lower drum itself | Pedestal: none |
| Foldout centre objects are containers (V135) | Container evidence | Towers or columns: none |
| Bath structures (V244, V245, V248, V249, V251–V253) | The feature the claim names, asked through VQ19 and VQ2–VQ8 | The rival's feature, from the bath control pictures |

**Rules.**
- **Container verdicts** carry weight only if at least 80 % of withheld container controls and at most 15 % of solid controls show container evidence to both readers. With fewer than 12 solid controls on disk, V01–V45 are capped at *Still plausible*.
- A **function profile** may carry a verdict only if it assigns the right class to at least 70 % of that class's withheld controls and to at most 15 % of the others.
- **X19.** If both readers find container evidence, V065 is Supported and the count row is affected as below.
- **Count "exactly 45" (V001).** Supported only if the census lists agree with V01–V45, no V row is Weakened, Ruled out or Insufficient, and X19 is not Supported. It is Ruled out if both census readers and the coordinator find a freestanding container outside V01–V45, or a V row is Ruled out. X19 Supported alone gives Weakened.
- **Dating check, a record check.** Two label readers check two dated sources for the earliest example of microscopes (V075), tower-shaped spice boxes (V081) and theriac display jars (V071). Where the earliest example is later than the parchment date, the row is *Weakened (anachronism, conditional on the drawings being as old as the parchment)*. It is not Ruled out, because this review does not test the date of the drawings.
- Fermentation and grinding (the rest of V095), V246, V247, V250 and V257 are tested only if the clerk finds withheld examples of both the claimed reading and its rival. Otherwise they are *Not tested (no readable example on disk)*.
- Claims about contents, effect, or "one vessel, one recipe" (V109, V110, V113, V114, V117, V119, V120, V121, V123, V192) are *Insufficient evidence (needs the text)*.
- V111, "a vessel stands where an entry begins", is tested as layout in section 8. V124 and V125 are decided by VQ2 and VQ9. V218 and V219 are passage checks (section 10).

**Historical parallels.** The eight "V.. matches object .." rows get one matching trial each in the format of section 5. They say little about function and are the first thing to cut.

**Saved.** `packets/objects/`, `design/functions.json`, `design/object-controls.tsv`, `readers/V/…`, `results/objects.tsv`, `results/census.tsv`.

## 8. Placement claims, F203 and F204 first

**Who.** Two placement readers per block, with the coordinator reading every row of block 1 personally.

**Blocks.**
- **Block 1:** the eleven tier A rows on f102r1 (scan 180).
- **Blocks 2–8:** writing inside the other vessels; edge strips repeated on a second scan (V31, V36, V44, F114, H129); pages with two plants (f27r, f40v, f42r, f43v, f87v, f52r); drawings continuing across a fold (f101v, F185); F036, F227, F229 and F230, F205 and F206; zodiac captions and stars; bath connections (f78v to f81r, f76v to f83r, f84r, f75v).
- **Block 9, short runs beside drawings.** `tools/layout.py` (new) applies the three layout rules below to every short run on the vessel pages, using only the box columns of `analysis/shelf-study/results/placements.tsv`, `analysis/shelf-study/vessels.tsv` and `analysis/vessel-comparison/canisters.tsv`. Readers answer PQ1 for every run where the rules disagree and for all runs beside the 26 assigned small drawings. The result per run is published, so that no later label test uses a neighbour's or a vessel's caption.
- **Block 10, margin stars (D137).** On up to 12 starred faces by seed, readers mark each margin star and answer: level with the first line of a block of writing / level with a later line / between blocks. A block's first line is the line after a short last line or a vertical gap. A clerk checks whether this alignment is already recorded; if it is, the test is exploratory.

**They see.** A panel view and enlargements. Objects carry letters and ink runs carry numbers on an overlay built by script from coordinates already in the project's tables. Nobody places a box by eye. Readers get no names, no proposed owner and none of the tables' transcription columns.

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

**Belonging by layout.** Three written rules: the nearest vessel; the same horizontal band, down to the next vessel; the same panel.
- If all three agree, the row is *Still plausible (all layout rules agree)*.
- It becomes *Supported* only with a physical link (PQ2 or PQ3) or enclosure (PQ1).
- If the rules disagree, the row stays *Still plausible* with the disagreement stated.
- Only the physical claims can be *Ruled out*.

**Saved.** `packets/place/<block>/` with overlay coordinates and their source rows, `results/layout-rules.tsv`, `readers/L/…`, `results/placement.tsv`.

## 9. Diagrams and baths

**Who.** Two counters per diagram, three or four diagrams per agent.

**Sample.** The 12 zodiac wheels; f57v, f67r1, f67r2, f67v, f68r1–3, f68v1–3, f69r, f69v, f70r; the foldout in four regions, f85r2, f86v3 and f66r; the 19 bathing faces; and the withheld control diagrams. Every proposed use and every recorded count is kept from the counters.

**Count form DQ.**
- **Wheels.** Rings; sectors; figures per ring; stars; figures with no star; separate short ink runs per ring and per figure place (0, 1, 2, more; counted, not read); what stands at the centre (animal or figure / writing only / nothing); start marks or radial rules; colour sequence from a stated start.
- **Per figure.** Clothed or nude; container (tub or none); facing; sex marks (breasts, beard, none drawn). Abdomen grade only if the calibration below passes.
- **Bath pages.** Pools; figures per pool; inlets and outlets per pool; descents and the heads under each; any seat or bench with an opening; any heat or smoke strokes under a seat; any wrapping cloth or funnel; any cut, lancet or stream at an ankle.
- **Per bathing figure.** Waterline (ankle, knee, hip, waist, chest, not in water); posture; hand action (none, into liquid, on a tube mouth, holding an object, and where the object points).

**Counts are position lists.** For every count the reader lists each item with its ring and clock position to the half hour, or its sector and order. The script totals the lists and compares places, so two readers who both recall "30" do not thereby agree. Every total is a low–high range that includes hidden or damaged positions.

**Count rows** (D005–D008, D064, D065, D076, D081, D202 and the tier B counts) are decided by the two ranges and a coordinator recount. A count row may be Supported or Ruled out even though the number was recorded before; the report marks it as a re-observation.

**Use rows: what was known beforehand.** A clerk marks every use prediction "recorded before" or "new" against `history/recorded-counts.tsv`, the register's `conflicts` column and the reports cited there. The figure totals of all twelve wheels, the star totals of f67r1, f68r1–3 and f68v2, and the heads and descents of f75v, f78v and f84r are recorded.
- A recorded outcome cannot make a use *Supported*.
- A use that itself requires a number or an arrangement can still be *Weakened* by the fresh recount.
- A use may be Supported only on an attribute with no recorded value, and only with the controls below.

**Use controls.** A clerk lists every readable example on disk by use in `design/use-controls.tsv` and splits each use by seed into examples released to the use writers and examples withheld. A use profile carries a verdict only if it accepts at least two withheld examples of that use and rejects the withheld examples of its registered rival. A use without such examples is capped at *Still plausible* and reported as counts only.

**Abdomen calibration before the lock.** Two blind readers grade the abdomen of figures of known state from local files: Wellcome MS 49, Valencia ff. 4r and 6r, Pal. lat. 1726, the Reg. lat. 1283 figures. If the grade does not separate pregnant from other women there, D016, D167 and D168 are *Insufficient evidence (a rounded belly does not mark pregnancy in the readable pictures)* and no MS 408 abdomen is graded.

**Use rows fixed now.**

| Rows | Treatment |
|---|---|
| D009 thirty degrees, D010 thirty schematic days | The same picture. Both *Insufficient evidence (two uses predict the same picture)*. The thirty itself is the count rows |
| D011 days of the actual calendar month | Requires 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 from March. The fresh recount decides; a re-observation |
| D014 gestation table column | From Ghent MS 5 ff. 214v–215r and Díaz-Fajardo: two entries or two parallel series per place, and headings by position above or below the horizon, not a sign emblem. One run per place fails the layout: *Weakened*, the excuse being an abridged column. Positive control the Ghent gestation table, negative control the ascension table on ff. 142v–143r of the same book |
| D015, D160, D161, D017, D018 | *Insufficient evidence (needs the text)*. A verdict per sign is a written word in LJS 449 and predicts no picture. Clothing and tub patterns are reported under the tier B rows only |
| D016, D167, D168 | Only if the calibration passes: grade rising round the ring from the start mark, formed on scan 130 and tested on 131–134; grade ordered along a row, formed on f75v and tested on f78v, f81v, f84r |
| D066 lunar days, D067 star list, D077, D078 | Counts are re-observations. The use writers look in withheld lunaries and star lists for a visible feature that separates the two. If none, *Insufficient evidence (same picture)*. No transfer to other star panels |
| D094 28 mansions | The count of 28 is the count row. Against "another list of 28" the same search for a separating feature; f68r3 is not required to show 28 divisions |
| S070 f68r3 copies a 28-mansion diagram | The claim itself requires 28 stations on f68r3. Recount, a re-observation, plus one model trial (section 5) |
| D047, D048 signs or months | The same picture: *Insufficient evidence* |
| D001 zodiac order, D002 Scorpio | Readers describe each central picture by closed questions (animal kind, legs, claws, tail, held object). A script compares the sequence with the zodiac and with a labours-of-the-months cycle from withheld examples |
| D069, D082, D099, D102, D107, D115, D119, D131, D133, D136 | Each gets one or two closed questions written from released examples of the claimed reading and of its rival. With no withheld examples of both, *Not tested (no readable example on disk)* |
| D116, D165 nine circles | Exploratory. The star-field arrangement is already recorded as not matching the proposed openings |
| D121, D122, D148, D159, D178, D147, D189, D190 | *Insufficient evidence (needs the text)*, or *Not tested* where no visible feature separates the readings |
| D145 henbane and nightshade pair | No higher than the weaker of the P rows for F203 and F204 and the placement rows. "One recipe" needs the text |
| D154 bathing or handling liquid, against "not water" | The only bath use with a picture verdict: VQ19 and waterlines, with the bath control pictures against withheld diagrams of connected vessels |
| D152 ordinary bathing, D157 medicinal baths, D153, D156, D158 | Shared medicinal bathing at a named bath (De balneis: Valencia f. 4r, f. 32r, Morgan G.74) looks like ordinary shared bathing. *Insufficient evidence (same picture)* unless the use writers find a feature that separates the withheld De balneis scenes from withheld ordinary bath pictures |
| D155 action on the liquid | Hand action from DQ, both readers |
| D162 bath, then bleeding at the ankle | Requires a bleeding at the inner ankle after a bath scene. Its absence is recorded, so the test is exploratory. Absent for both counters and the coordinator: *Weakened* |
| D163 sitting bath and fumigation | Requires a seat or bench with an opening, a heat or smoke source below it, and wrapping or a funnel, each a closed question. Waist-deep water counts for neither side |
| D164 objects held toward the genitals | The observation is counted from DQ. The inference about subject matter needs the text |
| D173, D174 body diagram | Profile from Montpellier H 277, Wellcome MS 49 and labelled anatomical figures, split into released and withheld: an outline or torso, or organs in anatomical order. Figures inside an enclosure are allowed |
| S083–S085 castle | One matching trial: the castle crop against six views of fortified places, among them the Riva and Sirmione views in `analysis/foldout-castle/originals/`. There is no control class, so the rows are capped at *Still plausible* |
| S065 crossbow archer | Label readers tally Sagittarius figures in the zodiac cycles on disk by origin. Capped at *Still plausible* |
| S026, S034 | The order test (section 11) |
| S037, S041, S042, S044, S054, S061, S064 | Tradition-level: *Insufficient evidence*, or *Not tested* with the reason. Their single pictures go through the model trials |

**Saved.** `design/uses.json`, `design/use-controls.tsv`, `design/recorded-before.tsv`, `readers/D/…`, `results/diagrams.tsv` with both position lists per count.

## 10. Historical passages and names

**Which rows are rechecked on the page image.**
1. Every tier A row of N1.
2. Every passage that a tier A row names as its distinguishing observation: the V38 pair (Trotula 65–66, Populeon, On Wounds 4), Trotula 142 and 157, cpp 10a 135, Ghent MS 5 ff. 214v–215r and 142v–143r, Reg. lat. 1283, and the two menses-direction rows.
3. Every label that keys a control or supplies a line-up picture and that the catalogue marks with "?" or the records call disputed.
4. All control captions, and the dated sources of section 7.

Other tier B passages are taken from the record and marked "not rechecked".

**How.** Two label readers work independently. Each sees the page image with the heading, the entry before and the lines after, and transcribes without the catalogue reading. A reading counts when the two agree on the name word. Printed editions are checked on the edition page, with the manuscript page added where it is on disk. Local path, URL, date and sha256 are recorded for each page.

**Name rows are finished before the lock**, because they need no MS 408 image and they decide the pools.

**Each N row gets a type and a rank before any witness is read.**

| Type | Examples | Supported | Counts against |
|---|---|---|---|
| One name, one plant at the stated rank (species, genus or named group) | verbena, filipendula, asarum | At least three independent witnesses give that plant at that rank and none differs | Two independent confirmed witnesses differ at that rank: *Ruled out* for "points to one plant" |
| Species within one genus | pentafilon as P. reptans against P. erecta; pinpinella as one burnet; persicaria | Three witnesses whose source states the species | Witnesses that state only the genus count for neither side |
| Collective name, or a name that covers several plants | nenufar, orchis, iusquiamus, palma christi; tier B trifolium, lingua canis | Two independent confirmed witnesses give different plants within the claimed set | Three witnesses give one plant and none differs: *Weakened* |
| What one label or picture shows | Auslasser ff. 124r, 130r, 170r, 197r, 200r, 202r, 275r; Cotton ff. 23r and 41v; M.652 f. 31r; Marciana cardo ortulano; the Carrara vines | Caption agreed by both label readers, and the stage M answers on the masked picture fit the claimed plant's profile and not the rival's | The reverse: *Weakened*. A row that rests on one modern catalogue is capped at *Still plausible* |
| "No source held" | lunaria tercia; tier B Cynara, Astrantia | A catalogue search by the clerk and a check of candidate labels by both label readers find none | A confirmed label is found: *Ruled out* |

**Witnesses.**
- A witness is an identification by a named modern editor or a period description. A genus filled in from `names/keys.tsv` is never a witness.
- Witnesses count once per book family and once per modern identifier. Editors who repeat one another count once.
- Ranks are compared through one accepted-name table, written by the clerk before the lock, so that Tamus and Dioscorea, Polygonum, Persicaria and Bistorta, Orchis, Anacamptis and Dactylorhiza, Poterium and Sanguisorba, and Tormentilla and Potentilla do not count as differences.
- The label clerk searches each tier A name for a second sense in the synonym lists on disk. A second sense that is found becomes a recorded rival. Knotgrass for virga pastoris and round birthwort for malum terre were proposed by a reviewer from general knowledge; they are entered as flagged rivals, with the note "source not on disk" unless the clerk finds one.

**Commonness of a use or property.**
- The property list comes from the tier A rows: brings on menses; stops menses; aids conception; prevents conception; expels a fetus or eases birth; cools pain or swelling; sleep; eyes; wounds; womb.
- Sources must have one entry per plant and full text: the Old English Herbarium in Cockayne (`analysis/reproductive-tests/05-recipes/originals/leechdomswortcun01cock_djvu.txt`), one complete Macer edition and one printed Circa instans. The last two are downloaded before the lock with path, URL, author, date and checksum.
- Image-only manuscripts (cpp 10a 159, Casanatense 459, Wellcome 626) add a seeded sample of 60 entries each. Books of one family count once.
- For each source, each entry is recorded as stating the property, stating its opposite, or not stating it.
- The rate is reported with its 90 % interval. A property is **specific** if the upper end is 10 % or less in two sources, **common** if the lower end is 20 % or more in two. Anything between is no evidence either way. An unstated property is never "no".
- LJS 236 (arranged by complaint) and Green's Trotula (`derived/green.txt`) serve the opposite question: of the plants listed under one complaint, how many are working names, against other complaint chapters of the same length.

**Recipe-list claims** (Trotula 142 for S057 and D212; the V38 pair).
- The claimed recipe is compared with 10,000 random recipes of the same length, whose ingredients are drawn from the same book in proportion to how often each occurs there.
- The statistic is the number of ingredients among working names whose P verdict is not Weakened or Ruled out. The claim counts only at one-sided p ≤ .05.
- For the pair, the count of recipes in the full-text sources that contain both plants is reported by purpose.

**Saved.** `design/n-types.tsv`, `design/accepted-names.tsv`, `results/labels.tsv`, `results/names.tsv`, `results/passages.tsv`, `results/commonness/<source>.tsv`.

## 11. Shared sources and picture order

**Rule, fixed now.**
- **Statistic.** That of `tools/order_control.py`: neighbour pairs at distance 1.
- **Sequences for MS 408.** Two: the 134 large drawings in present folio order, and the two leaves of each bifolium as neighbours.
- **Books.** One representative per family: the book with the most mapped entries, written to `design/order-books.tsv` before the lock.
- **Names.** The primary set is the names not Weakened or Ruled out. A name whose cited comparison comes from the tested family is excluded. The secondary set is all 71 names.

**Calibration on labelled books, 20,000 shuffles, before MS 408.**
- Known relatives: m873 with well626, nap with m652, jac with m652, jac with nap, florence with pavia. Pairs inside one family are not counted either way. Every other pair is presumed unrelated.
- The threshold is one-sided p ≤ .0025. If a presumed-unrelated pair reaches it, the threshold becomes half the smallest p among those pairs. Marciana with Wellcome 626 lies near .002–.003 and may trigger this. No pair is reclassified after its p is seen.
- All five known relatives must pass the final threshold. If one does not, the order test has failed its controls and every order row is *Insufficient evidence*.
- A detection must also survive removal of the single longest matching run.

**Power, per family, in `tools/order_power2.py` (new).**
- It uses the actual number of names left for that family after the exclusion, the share of them whose genus occurs in the representative book, the final threshold and both sequences.
- The share of wrong names is not taken from verdict counts. With r the pass rate of real MS 408 claims and tT and tD the control rates of section 3, the share of right names is at least (L(r) − U(tD)) / (U(tT) − U(tD)), floored at 0. Power is computed at one minus that.
- If the share cannot be estimated, or power is under 80 %, a non-detection is *Insufficient evidence*. Given the earlier runs this is the expected outcome for most families.

**Reading the result.**
- **Detection:** *Supported* for "shares entry order with family F". It does not show that pictures were copied; that is the model test of section 5.
- **No detection with power of 80 % or more:** *Weakened*.
- **Never *Ruled out*:** a lost or rearranged source cannot be excluded.

**Single drawings.** Links to a named source picture go through the model trials and threshold T of section 5. Where a claim cites several related books, the family supplies one picture by seed and counts as one witness. The provenance rows (parchment date, ownership) are record checks and are *Not tested* here.

**Saved.** `tools/order_ms408.py`, `tools/order_power2.py`, `design/order-books.tsv`, `results/order.tsv` with every p value, `results/order-power.txt`.

## 12. Verdict rules

**Step 1, blocking conditions, checked before anything else.**

| Condition | Outcome for the test or row |
|---|---|
| No test assigned | *Not tested*, with the reason |
| The needed part is missing or hidden, or readers disagree on an observation | *Insufficient evidence* for that test; other tests on the row still count |
| The claim and its rival predict the same picture | *Insufficient evidence (same picture)* for both rows |
| The claim needs the text | *Insufficient evidence (needs the text)* |
| No threshold T | Shared-model claims: *Insufficient evidence (no threshold)* |
| No control class, a failed control class, or a licence not reached | That test can give neither Supported nor Weakened; the row is capped at *Still plausible*, with the reason |
| The test is exploratory | It cannot give Supported |
| Recall flag without a passed part-crop repeat | Capped at *Still plausible (possible recall)* |

**Step 2, in this order:** Ruled out, Weakened, Supported, then Still plausible for everything left.

| Type | Supported | Weakened | Ruled out |
|---|---|---|---|
| **P** plant name | P1 succeeded; claimed first of six for both readers; no P3; P2 not "not replicated"; licence of its stratum; MS 408 decoy and transplant limits met; survives the challenger | P1 failed for both, or the rival is above for both, or P2 not replicated, or a P3 with an excuse left; and the Weakened licence | P3 on a question allowed to rule out, seen by both describers and the coordinator; paint, cropping, damage, growth stage and rough drawing each rejected in writing |
| **R** same plant or group | Hit at the claimed rank; the non-grouping feature passes; R licence; runner-up limit met | Both pick "none", another option or the recorded rival while judging the target complete | Both and the coordinator see a clearly drawn difference that cannot occur within the claimed rank, with excuses rejected |
| **K**, **S** shared model | R criteria; both list at least T particulars; the convention check passes | Not matched | Never |
| **S** entry order | Detection under section 11 | No detection with power ≥ 80 % | Never |
| **V** container or plant part | Both give the positive evidence of section 7; control rule met | Both give the rival's evidence | Both and the coordinator trace the outline into a plant (or, for X rows other than X19, find a free object with container evidence) |
| **V** function | All N entries met for both; one entry excludes the rival; the profile passes its withheld controls | An N entry fails with an excuse left; the rival's profile fits better for both; or an anachronism | An N entry is contradicted on every member of the claimed group, for both and the coordinator |
| **V** count of 45 | Section 7 | Section 7 | Section 7 |
| **L** physical placement | Both and the coordinator agree on PQ1–PQ5; catch items passed | Both give the rival's answer but something is hidden | Both and the coordinator see the contrary (another sheet, outside the outline, joined to the other stem) |
| **L** belonging by layout | Physical link or enclosure | — | Never |
| **D** count | Both ranges contain the claimed value and exclude the rival's | Ranges contain both | Both ranges and the coordinator's recount exclude the claimed value |
| **D** use | A new attribute present on the forming diagrams; the held-out prediction passes; the profile passes its withheld controls | The held-out prediction fails for both, or a number or arrangement the use requires is absent | Only where the use requires a count or a named order that both and the coordinator find absent, and the requirement comes from the claim itself |
| **N** name | By type, section 10 | By type | By type |

**When readers disagree.**
- On an *observation*: *Insufficient evidence* for the test that needed it.
- On a *judgment* (ranking or match choice): "mixed", which gives *Still plausible*.
- No third reader is added. The coordinator's own look may be reported but cannot turn a disagreement into Supported or Ruled out.

**Other fixed points.**
- **Tier B plant rows** use P1–P3 only and cannot be Supported.
- **"A dark globe in a pointed cup is sufficient for deadly nightshade."** That special feature is asked in stage M on the approved pictures labelled solatrum, strignum, morella and uva lupina, on herb Paris, on Physalis and alkekengi, and on a seeded sample of 20 other deck pictures whose stage M answers give round fruits or dark heads, mixed with the Atropa pictures. The yes-rate is reported per group. One "yes, clearly" from both readers on a securely labelled other plant rules sufficiency out. Without one, the rate is reported and the sign is not called sufficient.
- **"A medieval author gave both drawings the same name"** stays untestable and is never inferred from P or R.
- The five-poppy set row takes the lowest verdict among its pair rows.

## 13. Adversarial check and what the coordinator must see

**Challengers.**
- P, R, K, S and D-use rows: one challenger per provisional Supported or Ruled out row.
- Container, placement and count rows: one challenger per scan, covering every Supported and Ruled out row on it.
- Every Ruled out row gets a second, independent challenger.

A challenger sees the row, all answers, the packets, the transcripts' file audit and the project records.

**Against Supported, the challenger checks:**
- whether a reader could have known the name (sealed fields, files opened, the recall list);
- whether the "new" feature was in fact recorded anywhere in the project, by full-text search;
- the base rate, the false-yes rate, the transplant result and the MS 408 decoy result;
- whether a plant outside the line-up meets the same prediction. It may propose up to two; a script builds one further line-up with them and one reserve reader ranks it.

**Against Ruled out, the challenger checks:**
- each excuse in turn (paint over the outline, cropping, damage, show-through, growth stage, rough drawing, the wrong part taken for the right one) on the full page view and the neighbouring pages;
- whether "necessary" holds for the whole claimed group and in the labelled pictures.

**Rule.** An objection that the coordinator cannot answer from saved evidence moves the verdict one step (Supported to Still plausible, Ruled out to Weakened). Objection and answer are saved in `results/challenges/<row>.md`.

**The coordinator personally**, for every Supported and Ruled out row, working scan by scan from a prepared list of closed questions:
- opens the drawing at original pixels around the deciding part;
- answers the same closed question and records it before opening the readers' answers;
- views the six option sheets, or the matching sheet, or the overlay;
- reads the file audit and the challenger's report.

For all rows on F203, F204 and V38 the coordinator does this whatever the verdict.

## 14. Order of work, agents, and what to cut

| Step | Work | Agents |
|---|---|---|
| 0 | New scripts, tested on medieval pictures only | 4 |
| 1 | Clerks: used features, grouping features, relation ranks, N types, accepted names, overlay coordinates, coverage table, recorded-before marks, control inventories and splits, runner-ups | 20 |
| 2 | Label readers and pool approvers: key audit, name rows, passages, pools, dated sources | 30 |
| 3 | GQ pilot | 4 |
| 4 | Maskers, medieval croppers and QC: picture deck, missing masks, part and organ crops, object controls | 20 |
| 5 | Stage M: GQ on the medieval deck | 60 |
| 6 | Profile writers | 31 |
| 7 | Decoy makers: plant controls (32), organ controls (4), searched decoy pairs (6) | 42 |
| 8 | Function and use writers and checkers | 8 |
| 9 | Design judges (8), guess checkers (18), recall probers (3), abdomen calibration (4) | 33 |
| — | **Lock.** `coverage.py` and the dry run of `predict.py` must pass. Nothing above opens MS 408. | — |
| 10 | Stage A descriptions with special-feature blocks | 78 |
| 11 | Objects (24) and census (6) | 30 |
| 12 | Placement, block 1 first | 30 |
| 13 | Diagram and bath counts, with control diagrams | 40 |
| — | Scripts: base rates, primary predictions, look-alikes, transplant, MS 408 decoys | — |
| 14 | Small drawings: grey wholes (27) and tiles (21) | 48 |
| 15a | Line-ups wave 1: all control line-ups and about 31 MS 408 drawings | 80 |
| 16 | Matching trials | 64 |
| — | **Gate:** control rates and licences computed | — |
| 15b | Line-ups wave 2: the remaining MS 408 drawings and the 40 MS 408 decoys, with their guess check | 38 |
| 15c | Part-crop repeats for recall-flagged rows | 8 |
| 17 | Order test (2) and commonness tables (10) | 12 |
| 18 | Source sheets (section 15) | 12 |
| 19 | Challengers (90), convention checks (6), file audit (3), report and register page (4) | 103 |
| | **Total** | **795** |
| | Reserve for voided readers | 65 |

At most 14 agents run at once; the limit per run is 1,000. Steps 1–4 and 6 run together. Step 5 follows 3 and 4. Steps 7–9 follow 2, 5 and 6. Steps 10–13 run together after the lock. Steps 14, 15a and 16 run together.

The wave 1 drawings are the repeated identifications listed in the goal file, knapweed and the borage pair, plus pansy, castor, herb Paris and water lily.

**If a stage fails.**
- **Pilot:** a question under 70 % agreement is dropped, not repaired a second time.
- **Fewer than 24 usable two-picture controls:** line-ups run for the record, but no plant row is Supported or Weakened by them.
- **No Supported licence, not even the weak one, at the gate:** wave 2 and the MS 408 decoys are not run. Plant verdicts rest on P1–P3, capped at *Still plausible*, and the report opens with that failure.
- **No threshold T:** model claims are *Insufficient evidence*; nothing is rerun.
- **Order calibration fails:** every order row is *Insufficient evidence*.
- **A reader's audit fails:** replace it from the reserve. If the reserve is spent, the item is *Insufficient evidence*.

**Cut first, in this order, when agents run short:**
1. The eight vessel-parallel trials and the castle trial.
2. Tier B profiles.
3. Organ controls and organ line-ups. The organ claims are then capped at *Still plausible*.
4. Tiles for small drawings that have no claim.
5. Block 10 (margin stars) and the closed questions for single emblems in section 9. Those rows become *Not tested*.
6. Commonness tables for properties tied to no tier A row.
7. Source sheets for names that are only *Still plausible*.

**Never cut:** the controls and decoys, stage M, the MS 408 decoys, the lock and its coverage check, the file audit, block 1 of placement, the challengers and the coordinator's personal viewing.

## 15. Source sheets for the surviving names

This step needs only readable sources. It records, before anyone looks at the writing, what a page about each surviving plant could be expected to say.

- **Names covered.** Every working name not Weakened or Ruled out, Supported names first.
- **Sources.** The full-text sources of section 10, the passages already transcribed in the project, and `analysis/qualities/evidence.csv` as the starting table for hot, cold, dry and moist.
- **Per name and source entry, with a page reference:** names and spelling variants; kinds distinguished (greater and lesser, male and female, colours); parts used; preparations; the complaints and qualities of the goal's lists as stated / explicit opposite / not stated; dangers; the order of topics in the entry.
- **Rule.** A cell is filled only from a passage on disk. Related books count once.
- **Agents.** Twelve, two of whom recheck a 15 % sample.

**Saved.** `results/source-sheets/<name>.tsv`. No prediction about MS 408 text is written here.

## 16. Report and register page

- The report opens with the control result: the licences, the MS 408 decoy count, the guess-check rate and any stage that failed.
- Every row is listed with its verdict or *Not tested*, the test that decided it, and what the result changes for reading. Rows that leave us no closer are said to do so.
- Every Supported plant name carries its stratum's numbers and the expected number of false Supported names.
- Pass rates are printed separately for recall-flagged and unflagged rows, for one-picture and two-picture line-ups, and for caption-visible items.
- A script builds `gallery/index.html`: one entry per row, linking its packet views (ordinary Yale colour scans only), both readers' answers, the control and challenger files and the local source page with its original URL. It shows no sign runs, so the MS 408 Forms font is not involved.
- Earlier overclaims in the register are corrected explicitly, row by row, and disagreements between readers are kept.

## Objections and decisions

I1–I18 are the inference review, B1–B13 botany, H1–H14 history and C1–C10 coverage, in the order given.

| No. | Objection | Decision | Why |
|---|---|---|---|
| I1 | The order test's rule for Weakened is circular | Accepted | The primary set is by definition 100 % unweakened. The wrong-name share now comes from the control mixture, and power uses the real number of names (section 11) |
| I2 | The special-feature form before the line-up points at the claim | Accepted | Special features moved to stage A as a six-question block on every item. Line-up readers answer one fixed form |
| I3 | Near fillers put the claimed plant at the centre of the set | Accepted | One near filler each for claim and rival, and a drawing-free guess check with a fallback to random fillers |
| I4 | Supported could be licensed on 2 true passes against 0 | Accepted | Licence needs 8 true passes and a ratio of 90 % limits of 2. Two decoys per control; expected false Supported printed. I count by drawing, a control failing if either decoy passes |
| I5 | True controls can win through copied pictures | Accepted, modified | `order-control.txt` confirms the links. I exclude linked books and add design judges. Merging whole families would join tractatus, Dioscorides and Marciana and leave too few options |
| I6 | Controls have more pictures and fewer used features than MS 408 rows | Accepted | `pool.txt` confirms nine one-family names. Twelve one-picture controls form their own stratum; used features are padded to the MS 408 median; the dry run reports rows without P1 |
| I7 | No negative control on MS 408 has a decision role | Accepted | Forty script-made MS 408 decoys, chosen on used questions so that P1 stays a fresh test, and a limit on the transplant rate |
| I8 | Readers may recall published identifications | Accepted | Text-only recall probe, part-crop repeat, a cap, and separate pass rates |
| I9 | "Necessary" is botanical and unchecked against medieval drawing | Accepted | Stage M: N needs three families of labelled pictures without a contrary case. A question may rule out only after five uncontradicted true controls |
| I10 | Foils never contain a partner chosen for its look | Accepted, modified | 24 searched decoy pairs on labelled books. Runner-up trials as far as the records supply them, up to 20, since the register names fewer than 20 |
| I11 | T and hR / f rest on eight pairs each | Accepted | 30 pairs per class, "none" trials separate, T set on half the model pairs and verified, limits in place of raw ratios |
| I12 | Container verdicts are never tested against solid objects | Accepted | Twelve or more solid controls, an 80 % and 15 % rule, a lid seam alone no longer counts, and a cap if solids are not on disk. Two candlesticks are on disk |
| I13 | The count of 45 passes by default; X19 is wired backwards | Accepted | The register confirms V065 claims a container. X19 has its own rule, and two census readers mark all made objects on unnumbered panels |
| I14 | Function and use profiles describe their own controls | Accepted | Examples are split into released and withheld before the profiles are written; two withheld examples per use and the rival's rejected |
| I15 | The held-out diagrams are already recorded | Accepted, modified | `recorded-counts.tsv` confirms it. Recorded outcomes cannot support a use. Counts are position lists by ring and clock position; pixel points are not reliable from agents |
| I16 | No complete plant can be stable; C2 readers see tiles first | Accepted | Tile conditions per class, tiles and grey wholes read by different readers, pass thresholds fixed now, 30 part crops |
| I17 | One N rule for claims of different kinds; key-filled genera as witnesses | Accepted | Five N types, and witnesses limited to named editors and period descriptions. 25 of 36 controls do have an empty taxon |
| I18 | The recipe test favours long recipes; the cut-offs are arbitrary | Accepted | Length- and frequency-matched permutation test; rates with intervals and a no-evidence middle |
| B1 | Necessary and discriminating features are not checked against labelled pictures | Accepted | As I9. A feature discriminates only if the labelled pictures of claim and rival also differ |
| B2 | The N rule fails for species, collective and renamed plants | Accepted | As I17, with a rank per row, reversed scoring for collective names and one accepted-name table |
| B3 | The primary prediction ignores which parts are drawn | Accepted | The script reads G1, G2 and G28 only and picks a question about a part that is present, with a pre-lock dry run |
| B4 | Habit and leaf pairing are the features most bent by convention | Accepted | Question order comes from measured reliability in stage M. G4, G8 and G11 start at T |
| B5 | The questionnaire forces botanical decisions on rough drawings | Accepted, modified | Glossary, equivalence table and G13a added. G20 and G22 are pooled in scoring but kept apart as observations |
| B6 | Pools are too broad or wrong | Accepted, modified | Running `pool.py` confirms pansy, wood anemone, speedwell and the orchid pool. Pools are set at the claimed rank and approved entry by entry. One-family names get a one-picture line-up under its own stratum, as I6 asks, in place of an outright cap |
| B7 | Controls are standard copied plants and whole plants only | Accepted, modified | Independence is judged per picture pair. Classing whole books as drawn from observation rests on no file. Twelve organ controls with cropped options are added |
| B8 | R rows are tested as "same plant" although many claim a genus or group | Accepted | Relation recorded per pair, MQ1 graded, same-genus controls, and Ruled out only at the claimed rank |
| B9 | T ignores one draughtsman's habits | Accepted | Thirty same-hand, different-plant control pairs, and a convention check on 20 unlinked drawings |
| B10 | The small-drawing rule lacks classes and miscounts flat crowns | Accepted | "Abbreviated plant" added; a cut face needs no shoot or a second sign; false "prepared" rate measured |
| B11 | Lunaria, bistorta and dragontea were left without a test | Accepted | Pictorial profiles from the labelled pictures, with the verdict worded as a fit to those pictures |
| B12 | The nightshade sign was tested only against husked fruits | Accepted | The feature is asked on nightshade-name pictures, herb Paris, Physalis and a seeded sample, with rates per group |
| B13 | Knotgrass for virga pastoris; round birthwort for malum terre | Accepted in part | The second-sense search and the hold on m873-178-04 are adopted. The two plants enter as flagged rivals, because the reviewer cites no source on disk |
| H1 | Shared medicinal bathing is the standard picture and was given to the rival | Accepted | The project's Valencia notes confirm it. D152 against D157 is "same picture" unless a separating feature is found. Only D154 has a picture verdict |
| H2 | The cpp 10a 135 prediction does not follow from the source | Accepted | D162 and D163 are split, with necessary items taken from the procedure. Waist-deep water counts for neither |
| H3 | The gestation marks fit any 30-place wheel | Accepted | The Ghent notes do record paired columns and the ascension table. Necessary features now come from the tables; D015 needs the text |
| H4 | The zodiac and star tests are not held out, and two transfers do not follow | Accepted | Recounts decide count rows only. Both transfers are dropped. D066 and D094 face their registered rivals |
| H5 | No source shows a bloodletting verdict as clothing or tubs | Accepted | D017, D018 and D161 need the text |
| H6 | Period womb pictures contain figures; the nine-circle result is recorded | Accepted | Body-diagram profile from H 277 and Wellcome 49 with figures allowed. The nine-circle test is exploratory |
| H7 | Belly grade means nothing without known cases | Accepted | Pre-lock calibration on figures of known state. If it fails, three rows are Insufficient and no abdomen is graded |
| H8 | The use gate was pooled over six to eight controls | Accepted | A rule per use, as I14 |
| H9 | The albarello profile and its controls were mixed with turned boxes | Accepted | The wood notes confirm the Krems jar is turned limewood. VQ13–VQ16 added and two classes formed from examples on disk |
| H10 | Covered cup and church vessel are registered rivals | Accepted | VQ17 and VQ18 added and the class split. Without a cross, hinge or clasp it is "same picture". Tuulos replaces Herrieden |
| H11 | Three functions are settled by date | Accepted in part | A dating check is added, but it gives Weakened, not Ruled out. This review does not test when the drawings were made, and the parchment date is an untested tier B row |
| H12 | About 30 tier A rows had no test | Accepted | The register confirms the rows. Bath-structure packet, D137 block, fixed treatments per row, and *Not tested* for the rest |
| H13 | LJS 236 is not organised by plant | Accepted | Its headings in `shelf-study/evidence.tsv` run by complaint. It now serves only the complaint-chapter question |
| C1 | Untested tier A rows would default to Still plausible | Accepted | *Not tested* status and a coverage script that blocks the lock |
| C2 | Held-out diagram counts are in the records | Accepted | As I15 and H4, with a clerk's recorded-before table |
| C3 | The precedence order and the "no T" outcome contradicted themselves | Accepted | Blocking conditions are checked first. "No T" is Insufficient evidence everywhere |
| C4 | Power would be computed for a different test | Accepted | My recount leaves 37–44 names per family, the reviewer's 33–39. Either way it is far below 60. Power is per family, a representative book is fixed, and there is a rule for an unrelated pair near the threshold |
| C5 | The commonness sources cannot be tabulated | Accepted | Cockayne's text and Green's Trotula are on disk. Two printed editions are downloaded before the lock; manuscripts are sampled with intervals |
| C6 | The plan did not state its coverage of the goal or produce anything for the text stage | Accepted | Coverage table at the top, source sheets in section 15, a register page in section 16. The sheets record sources only; predictions about the writing stay in the text stage |
| C7 | Caption rows of small drawings were in no block | Accepted | Block 9 applies the layout rules to every short run and asks PQ1 where they disagree and beside all 26 assigned small drawings |
| C8 | Fifty challengers cannot cover the Supported rows; the total was wrong | Accepted | Challenges are batched by scan for observation rows, with 90 challengers. The total is 795 agents plus a reserve of 65 |
| C9 | The twelve part controls do not exist | Accepted | The pattern matches six labels, none usable. Part controls are now 30 crops made by a cropper who sees no MS 408 |
| C10 | The N rule fits only "one name, one plant" | Accepted | As I17 and B2. Single-label rows are tested on the caption and the masked picture |