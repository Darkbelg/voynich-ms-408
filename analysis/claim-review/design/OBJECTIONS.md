# Objections to the draft plan

Four independent reviewers tried to refute `PLAN-draft.md`. Their text is unedited.

## botany

The control logic is sound in outline, but the plan is not ready to lock. Four botanical faults would produce wrong verdicts whatever the drawings show.
(1) "Necessary" and discriminating features come from modern botany. Nobody checks them against how labelled medieval pictures of the same plant are actually drawn.
(2) The N rule works at genus level and in one direction only. It gets species claims and "this name is collective" claims wrong.
(3) The primary prediction is chosen from habit downward without asking whether the part is drawn. Bulb, rootstock and single-leaf claims (F071, F213, F220) therefore get no test, although their size class allows one.
(4) The line-up pools match on genus or on label pattern. "Pansy" would mostly be shown as sweet violet, "wood anemone" as Mediterranean anemones, and "speedwell" still as germander after the proposed fix.
One cheap change repairs most of this. Before the lock, have readers answer the generic questionnaire on the 250 or so labelled line-up pictures, and use those answers to set feature status, question order and equivalences. No verdict of Ruled out or Weakened should rest on a drawn feature until that is done. I opened no MS 408 image. The points below come from the project's text records and scripts, plus general botany where I say so.

### botany 1 · fatal · 2 (profile status N and T), 3, 12 (P3, Ruled out)

"Necessary" is defined by the living plant, while the evidence is medieval pictures. Two writers using botanical knowledge will mark N for leaf insertion, blade division, petal number or root type. Labelled medieval pictures of the right plant often break these. The project's own records show it. Marciana's bistorta has several rootlets under a basal fan, and the Wellcome 336 bistorta leaves all spring from the root with no flowering shaft (H086 conflicts in history/groups/P2.tsv). Sloane 4016 f. 23v is labelled Calendula, yet both ranking readers put Hieracium first, 88 against 59.5. The only safeguard is one pooled count of P3 contradictions over 30 to 36 controls, one per name. It cannot show which feature or which plant failed.

**Consequence.** A correct name is Weakened or Ruled out because the artist regularised the plant. Alternatively, two control contradictions cancel every Ruled out in the review, including the well-founded ones. A P1 failure can also mean only that medieval artists do not draw that feature.

**Fix.** Before the lock, two readers answer GQ on all masked line-up and rival pictures (about 250). This opens no MS 408 image. Build a pictorial profile per name beside the botanical one. Allow N only if the botanical writers agree and no securely labelled picture of that plant, in at least three families, shows another option. Otherwise downgrade it to T. A feature may discriminate only if labelled pictures of claim and rival also differ on it. Replace the pooled "more than 1 control" switch with a contradiction rate per question.

### botany 2 · fatal · 10 and 12 (verdicts for N)

One rule (three witnesses agree on a genus means Supported, two different genera means Ruled out) is applied to N rows whose claims differ in rank and direction. Many rows claim that a name is collective, is not one species, or is missing: N008 snake names, N012 orchis, N015 nenufar, N020 consolida media, N028 iusquiamus, N040, N057 lingua canis, N069, N082, N097 trifolium, N098. Others turn on species within one genus: N034 pentafilon (Potentilla reptans against P. erecta) and N033 pinpinella (Sanguisorba officinalis against S. minor). Modern renaming also creates false differences: Polygonum, Persicaria and Bistorta; Tamus and Dioscorea; Orchis, Anacamptis and Dactylorhiza; Poterium and Sanguisorba; Tormentilla and Potentilla.

**Consequence.** N097 ("trifolium is collective") would be Ruled out by the very evidence that proves it. N034 would be Supported by witnesses agreeing on Potentilla, although its rival is also a Potentilla. "Satirion is one kind of plant, an orchid" could be Ruled out by Orchis against Anacamptis. A wrong "collective" result would also strip pictures from line-up pools.

**Fix.** Give every N row two locked fields: the rank claimed (species, genus, or a named group with its members) and the direction (one plant, several plants, no source held). Score at that rank through one accepted-name synonym table. For collective claims, swap Supported and Ruled out. Test "no label held" by a catalogue search plus a check of candidate labels. Count editors who repeat one another, or repeat the same key, as one witness.

### botany 3 · major · 2 (From profile to locked prediction, steps 2 and 4)

The script takes the first discriminating new question in the order habit, leaves, flowers, roots, and never consults what the target shows. Several tier A claims are about one organ: F071 a lily bulb, F213 a Solomon's seal rootstock, F220 one oak leaf. PLANTS.md says F071 has no flower, F213 no flowers, F220 no acorn and F143 no cones. For these the script will usually choose habit, leaf insertion or flower form. The best question for F071 (scales against a continuous coat) comes last.

**Consequence.** P1 is "unseen" for the claims that depend on a single organ, so they cannot reach Supported or fail, even when a usable question on the drawn organ exists. The stage tests nothing for much of the P3 group, and the result reads as Insufficient evidence when the cause is the selection order.

**Fix.** Lock a two-step rule. First read only G1, G2 and G28 from stage A (which parts are present and visible). Then take the first discriminating new question about a part both describers marked present. Never consult any other answer. Fix the primary and one reserve question for each presence pattern in advance. Before the lock, run predict.py on the profiles alone and report how many of the tier A rows have a usable question, so that an empty stage is found early.

### botany 4 · major · 2 (order: habit and branching G7, G8, G4 first, then insertion)

The order puts stem number, branch arrangement and leaf pairing first. In herbals these are the features most open to convention. Artists make plants symmetrical, turn alternate leaves into pairs, and cut a branching plant to one stem or spread it to fill the page. Roots go last because of the calibration, but that same calibration says there is "no basis here for precise new weights" and that layout failed on Sloane Calendula. Its good score for habit measured resemblance judged on the whole plant, not agreement on opposite against alternate leaves.

**Consequence.** The one prediction that can earn Supported or Weakened is often a question about page layout. True names fail when the artist drew alternate leaves as pairs. Wrong names with a common habit pass.

**Fix.** Set the question order from the GQ answers on labelled medieval pictures. Rank questions by how often two pictures of one plant from unrelated families agree, minus how often pictures of different plants agree. Lock that order. Treat opposite against alternate, stem number and symmetrical branching as T at most unless the data show otherwise.

### botany 5 · major · 1 (G11, G13, G18 to G22) and 2 (P1, P3)

The questionnaire asks readers for botanical decisions that a rough drawing does not settle, and profile writers will use the botanical meaning. (a) A compound leaf looks like a leafy shoot: polypody, burnet, liquorice, maidenhair and Solomon's seal can be G13 leaflet rows or G11 stem leaves. A palmate leaf looks like a whorl, which is exactly the H070 dispute between lupin and Galium. (b) A composite head is "one flower" to the eye and many to the botanist: daisy, elecampane, marigold, knapweed, thistle, teasel, Astrantia, Eryngium. (c) A poppy capsule, a bud and a closed flower are not reliably separable, and castor's spiny ball may be filed under G20 or G22. The plant's stage then changes which question holds the answer.

**Consequence.** Readers who saw the same lines land outside the profile's set. H070, H010, H089, H121, F162 or F231 can receive a P3 contradiction or a failed P1 because of terminology. With R's option set also mis-coded, the prediction may favour the rival.

**Fix.** Give readers and writers one glossary based on what the eye sees: "flower body" means each separate terminal body, and a composite head counts as one. Merge G20 and G22 into one question on terminal bodies, and score a match if either the flower or the fruit entry fits. Add a locked equivalence table (leaflet row = paired blades on an unbranched side axis; finger leaf = ring of blades at the end of an axis). Add the question "does the axis continue beyond the ring of blades?". A profile entry may not discriminate across equivalent options.

### botany 6 · major · 4 (options and pictures) and 0 (pool defects)

The plan repairs only pattern matches, and only if the taxon field disagrees. I ran tools/pool.py. (1) Genus matches are too broad. Of 11 fresh "Pansy" pictures, 5 are recorded as Viola odorata, 5 more carry a bare viola label, and only cotton-132-02 (V. lutea) is a pansy. All three "Wood anemone" pictures are A. coronaria or A. hortensis. "Plantain" for a ribwort claim includes fleawort and P. coronopus. "Bindweed" includes scammony. "Burnet" keeps three Poterium spinosum pictures. (2) The "empty or agrees" rule still admits four Camedreos pictures with no taxon to Speedwell, and m873-147-03 (catalogued "Castor oil tree", taxon empty) to the orchid pool. (3) Eight assigned names, including herb Paris, lunaria, campion, thistle and rupturewort, have fresh pictures in one family only, so two pictures from two families are impossible.

**Consequence.** f9v is compared with sweet violet, the plant recorded as the rival elsewhere, and a "pansy" win or loss means nothing. The same holds for f52r and for f26r and f45v (speedwell). Single-picture line-ups are then judged with a control rate earned on well-supplied names with two pictures.

**Fix.** Define each pool at the rank and form the claim states (pansy type, ribwort type, wood-anemone type), and reject on the common-name and label fields as well as the taxon. Print every pool, have two label readers approve each entry from written fields before the lock, and publish the resulting counts. If fewer than two valid pictures remain, run no scored line-up and cap the row at Still plausible. Report control rates separately for one-picture and two-picture line-ups.

### botany 7 · major · 3 and 4 (controls), 14 gate

The controls do not represent the claims they license. All 36 are requested from pools with at least three picture families, so they are the standard herbal plants with a copied picture tradition. A true control can win because its picture descends from the same model as the option, not because the plant can be recognised. The plan notes only that "style differs". The controls are also mostly whole plants, while the 26 tier A small drawings include a bulb, a rootstock and a single leaf. The 12 part controls enter GQ only and get no line-up and no claim.

**Consequence.** tT is inflated, the gate of tT / tD ≥ 5 opens, and MS 408 rows become Supported on a rate that measures copying between herbals. Part drawings inherit a rate never measured on parts. An oak leaf against five whole-plant pictures is a different task.

**Fix.** Split the controls before the lock. Stratum A holds books recorded as drawn more from observation or outside the main copying lines (Auslasser, Carrara, Belluno), with options only from unrelated traditions. Stratum B holds the copied traditions. Require the ratio in stratum A before Supported is allowed. Add at least 12 organ controls, with labelled plants cropped to root only or one leaf only, and run true and decoy line-ups on them. For organ claims, crop the options to the same organ. Report their rate separately.

### botany 8 · major · 5 and 12 (R rows)

MQ1 asks for "the same plant or plant part" and the verdict turns on differences "that cannot vary within one plant". Several tier A rows claim much less: five Papaver drawings of the same genus, H002 with H037 "not necessarily one species", H043 with H112 only "plants of the borage family", F198 with F205 only the orchid group. Corn poppy and opium poppy, or borage and Echium, differ clearly in leaf, capsule and flower.

**Consequence.** Careful readers answer "none" because the species differ, and a true genus or family claim becomes Weakened or even Ruled out. A round-tubered and a hand-rooted orchid would refute an orchid-group claim that allows both.

**Fix.** Record the relation claimed for each pair: same organ, same species, same genus, same family or group. Ask MQ1 as a graded answer (same plant, close relative, only alike in habit, unrelated). Score genus and family rows by whether both drawings independently fit the group's profile, not by matching. Add same-genus, different-species control pairs. Allow Ruled out only at the claimed rank.

### botany 9 · major · 5 (threshold T for K and S model claims)

T is set on pairs from different books: model pairs against "same plant, unrelated book" pairs. Most tier A K pairs lie inside MS 408 and may well come from one draughtsman or workshop. One hand repeats arbitrary particulars (root knots, collars, leaf edges, dotted heads) on different plants. The register's own rivals say so: "a common knot convention" for F080, "a shared convention for tapering roots" for F078 and F091.

**Consequence.** Habits of the hand exceed T, and F212 with f18v, F203 with f37v or f65r with f57r become Supported as copies of one pictorial model when they show only one artist's formula.

**Fix.** Add a third control class: different plants by the same hand within one readable book, chosen by script from neighbouring entries. For pairs inside MS 408, T must be reached by at most 10 % of these. Also count how often each listed particular occurs across all 372 drawings, and ignore those found on more than a few drawings with no recorded link.

### botany 10 · major · 6 (small drawings: class rule)

The stability rule needs a C3 structure that the fixed table links to the class. The table covers root, leaf, flower or fruit and prepared material only. Complete plant, stem piece, uncertain object and vessel-like object have no entry. S1 also has no option for the common herbal abbreviation of a full root with one or two token leaves. A flat cut crown with shoots is counted as a sign of preparation, although section 1 (G5) treats it as an ordinary way to draw a root and stem junction.

**Consequence.** No drawing can be a stable "complete plant". Abbreviated plants split readers between "complete" and "part" and are reported as unstable. Whole living plants with a flat crown can pass as "prepared material", which would wrongly suggest cut drugs beside the vessels.

**Fix.** Add the class "abbreviated plant: root and shoot joined, few leaves, no flower". Define complete plant in C3 as strands plus veins or radial units in different tiles. Give stem pieces and objects their own rows, or exempt them from C3. Count a cut face as preparation only where no shoot rises from it, or where a tie, peel or second cut face is present. Set the false rate for "prepared" on labelled whole plants with flat crowns.

### botany 11 · major · 2 ("no botanical profile") against 3 and 4

Lunaria, bistorta and dragontea get no profile because no modern plant is agreed, so these claims have no prediction. But H127, H086 and H053 claim exactly the herbal name, not a species. That is testable against labelled pictures. The pool lists fresh pictures for bistort in six families and dragon arum in four. The plan also uses both as controls (C33 Bistorta, C17 Dragontea), and those controls would have no profile either.

**Consequence.** Three tier A names are left untested by definition, and two controls cannot meet the pass criteria, which lowers tT artificially.

**Fix.** For historical-name claims, build a pictorial profile from the labelled pictures not cited in PLANTS.md, with the variation between them recorded. A feature found in all securely labelled families may be T or N for the name. State the verdict as "fits the pictures labelled bistorta". Where the labelled pictures disagree among themselves, as lunaria may, the result is Insufficient evidence for that stated reason.

### botany 12 · major · 12 ("A dark globe in a pointed cup is sufficient for deadly nightshade")

The only counterexamples searched are alkekengi, halicacabum and Physalis. In that plant the berry normally sits inside a closed inflated husk, so it is a poor case of a dark globe seated in an open pointed cup. Better rivals are missing: black nightshade, which is the recorded rival for f1v, and herb Paris, with one dark berry above pointed sepals. Both have labelled entries on disk. From general botany, dark-headed flowers in toothed cups would also serve.

**Consequence.** Readers answer "no" on the husks and the claim survives untested. f1v and F204 keep a diagnostic sign that has not met its real rivals.

**Fix.** Ask the special feature on pictures labelled solatrum, strignum, morella and uva lupina, on herb Paris, on Physalis and on a seeded sample of about 20 other entries with round fruits or dark flower heads, mixed with the confirmed Atropa pictures. Report the yes-rate in each group. One clear yes on a securely labelled other plant refutes sufficiency. Without one, report the rate and do not call the sign sufficient.

### botany 13 · minor · 10 (N rows with no rival; collective labels)

Some rows say "none recorded" where a rival should be tested. Virga pastoris is taken as teasel, but the Morgan caption reads "UIRGA PASTORIS I(D EST) BITBAT" and the register admits that no project source explains the gloss. From general knowledge, not from a project file, virga pastoris also renders an Arabic name for knotgrass, and bitbat resembles the Arabic batbat for that plant. In the cyclamen row, malum terre is also, in general herbal usage, a name for round birthwort, whose swollen tuber competes with cyclamen on F237.

**Consequence.** Pictures labelled Virga pastoris can enter the teasel comparison (H087) as secure although the caption may point elsewhere. F237 is tested against Arum only and not against the other classic round-tuber plant.

**Fix.** Add knotgrass (Polygonum aviculare) as the rival for virga pastoris and check the picture and caption at m873-178-04 before it supplies any teasel option. Add Aristolochia rotunda as a rival for the malum terre row and as a line-up option for F237. Have the label clerk search each tier A name for a second sense in the synonym lists on disk before the lock.

## history

The plan should not be locked as written. The plant tests are outside my lens and I did not judge them. The vessel and diagram sections need repair first, because several predictions do not come from the readable sources they cite. The worst case is the bath table: it treats the standard look of a medicinal bath book as evidence for ordinary bathing. The gestation row relies on marks that any captioned 30-place wheel would show, while the real tables have paired values and are entered by distance from the horizon. Most 'held-out' zodiac and star counts are already in the project's records, so they can confirm counts but not uses. On vessels, the albarello and wooden-box classes are mixed and the church vessel is merged with its own rival. About 30 tier A rows on bath structures, scenes and margin stars have no test at all. All of this can be fixed before the lock with sources already on disk. The honest outcome for most use claims will then be 'two uses predict the same picture' or 'needs the text'. I worked only from the project's text records and opened no MS 408 image and no page image of the historical sources.

### history 1 · fatal · 9, bath rows 'Medicinal sitting bath and fumigation' and 'Ordinary shared bathing'

The commonest readable medicinal use is missing: shared bathing at a named healing bath. The plan gives its appearance to the non-medical rival. In the project's own readable copy (Valencia BH 838, notes in analysis/medieval-reference/cases/baths/notes.md and analysis/rescan/readers/baths.md), f. 4r shows more than ten women, thigh to waist deep, crowded in one pool. It stands opposite a poem saying the bath makes the infertile conceive. F. 32r shows seven bathers in one pool under arches. Shared pools and mixed depths therefore do not separate ordinary from medicinal bathing. 'No hand action' does not either: the Morgan G.74 Bulla scene shows a person bent over a red vessel and another collecting water. Also, two De balneis scenes are control diagrams, yet no use profile in the table is their right answer.

**Consequence.** D157 (medicinal baths, tier A) would be Weakened and D152 (ordinary bathing, tier A) Supported because the pages look like the standard medicinal-bath book. D153 and D156 inherit the error. The De balneis controls would be scored 'ordinary'.

**Fix.** Add the use 'shared medicinal bath with a named virtue (De balneis)', and derive its profile from the 86 Valencia images, the Morgan G.74 pictures and LJS 463 view 121. State in advance that ordinary and medicinal shared bathing predict the same picture, so D152 against D157 is 'Insufficient evidence (two uses predict the same picture)' unless a feature separates those control scenes from readable ordinary baths. Only 'bathing or handling liquid' against 'not water' (D154) should carry a picture verdict.

### history 2 · major · 9, 'Medicinal sitting bath and fumigation (cpp 10a 135)'

The prediction does not follow from the source. View 10 has the woman sit up to the navel in a herb decoction, then sit wrapped in cloths on a perforated bench over charcoal. View 13 adds a pot and a funnel. No tub size is given. The claim register (D163) already records that navel-deep immersion recurs for a different procedure on view 11, so 'a waist-high pool settles nothing'. The plan instead looks for 'a figure over an opening or pipe'. It also merges two claims: D163 (sitz bath and fumigation) and D162 (bath on the fourth day, saphenous bleeding on the seventh).

**Consequence.** Any bather near plumbing counts as fumigation, a false pass for D163. A missing bleeding scene counts against D163 although it belongs only to D162. The absence of a bleeding scene is already recorded under D162, so that part is not a fresh test.

**Fix.** Split the row. D163 necessary items: a seat or bench with an opening, a heat or smoke source below it, and cloth wrapping or a funnel, each asked as a closed question. D162 necessary items: a bleeding at the inner ankle, placed after a bath scene. Waist-deep water counts for neither.

### history 3 · fatal · 9, 'Gestation table column'

The three predicted marks (a run at every place, a marked start, one reading direction) are not taken from the tables and do not separate this use from a degree or day list. The notes on Ghent MS 5 ff. 214v–215r describe blocks of 30 rows with paired columns, Mora occidentalis and Mora orientalis, so two values per position. The same book has 30 rows per sign for ascensions on ff. 142v–143r, and the notes conclude 'Thirty alone cannot distinguish the two uses'. Ibn al-Kammad's tables are entered by distance from the horizon, in two halves of six 30-degree columns, so the same zodiac position can need different entries (04-astronomy/timing/report.md). A wheel headed by a zodiac sign is not what the source predicts.

**Consequence.** D014 and possibly D015 could be Supported on marks that any captioned 30-place wheel would show. Or they could be Weakened for lacking start marks that no source requires. The deciding source evidence would go unused.

**Fix.** Take the necessary features from the Ghent and Díaz-Fajardo tables: two entries or two parallel series per place, and columns headed by position above or below the horizon, not by sign. Use the ascension table in the same Ghent book as the negative control. If only one run stands at each place, score D014 as failed on layout. State that D015 needs the text.

### history 4 · fatal · 9, zodiac and star-panel 'held-out' tests

Most held-out answers are already on record, and the plan's own text concedes the diagram predictions are 'not naive'. history/recorded-counts.tsv gives the figures for all twelve wheels (30, or 15+15, with Pisces 29). It also gives the stars on f67r1 (21), f68v2 (35), f67v1 and the foldout oval (24), the 59 and 1-2-3-4 pattern on f68r3, and the heads and descents on f75v and f84r. Claim D066 already lists 'f68v2 does not repeat a lunar total' as a conflict. PROTOCOL.md calls a test chosen after its result exploratory. Two of the transfers also do not follow from the use. A 29-star panel can count lunar days without other star panels doing so. A 28-place wheel on f69v can list the mansions whether or not f68r3 has 28 divisions.

**Consequence.** 'Thirty degrees or schematic days' meets the held-out condition for Supported with a result known today. The actual-calendar use, D066 (tier A) and possibly D094 fail tests whose outcome is also known, and the last two would be Weakened by unrelated diagrams.

**Fix.** Treat these recounts as verdicts on the COUNT rows only (D005–D008, D064, D065, D076). Mark every use test whose outcome is in recorded-counts.tsv as exploratory and cap it at Still plausible. Drop the transfer from f68r1 to other panels and from f69v to f68r3. Test D066 and D094 against their registered rivals (star list, another list of 28) using readable wheels and star lists. If no visible feature separates them there, record 'two uses predict the same picture'.

### history 5 · major · 9, 'Advice or bloodletting verdict by sign'

No source is cited for showing the verdict as clothing, tubs or crowns. In LJS 449 views 29–38 the verdict is a written word after each sign (mala, or a contracted 'indifferent'), as analysis/shelf-study/ratings/README.md describes. Clothing on the zodiac figures is a separate claim about seasons in the register, and the crowns are already recorded as three isolated cases on Cancer, Leo and Libra.

**Consequence.** If no regular attribute pattern appears, D017 and D018 (tier A) are Weakened for lacking something their source never had. A chance clothing pattern would count as support.

**Fix.** Record that a text-based verdict per sign predicts no distinctive picture. Give D017, D018 and D161 'Insufficient evidence (needs the text)'. Report the clothing and tub pattern only under the seasonal and status claims.

### history 6 · major · 9, 'Body diagram' and 'Nine circles as conception'

The body-diagram profile requires 'no figures inside the organs'. Readable obstetric pictures show the opposite. Montpellier H 277 ff. 162r–163r has 16 circles with extensions below, fourteen holding one figure and two holding pairs, beside a caption naming a midwife (analysis/rescan/readers/h277.md). Wellcome MS 49 f. 37v has enclosed fetal figures. Both books are cited in the plan's own S rows. For the nine circles, the predicted shared mark is already recorded as failing: the circles without star fields are upper left and middle right, while the claim makes the centre and the upper left the two openings.

**Consequence.** Figures inside tubes or pools would count against D173 and D174 although period womb pictures contain figures. The nine-circle row would be reported as a prediction when its answer is in D118 and D165.

**Fix.** Derive the body-diagram profile from H 277, Wellcome MS 49 and labelled anatomical figures. Necessary: an outline or torso, or organs in anatomical order. Figures inside an enclosure are allowed. Use H 277 and Wellcome 49 as control diagrams for this use. Mark the star-field test of the nine circles exploratory.

### history 7 · major · 9, 'Rounded belly means pregnant', 'Progress of a pregnancy', 'Series of bodily states'

A difference in belly grade between figures, or between bath and zodiac pages, does not show pregnancy without knowing how period artists drew women who were not pregnant. D167 already records rounded contours on Valencia f. 6r, whose poem concerns other complaints, and on Pal. lat. 1726 f. 44v. The project's illustration report concludes that a rounded belly cannot establish pregnancy.

**Consequence.** Uneven drawing by one or several hands would pass as support for D167, and even drawing would weaken it. Neither result bears on the claim.

**Fix.** Before the lock, have blind readers grade figures of known state from local files: Wellcome MS 49, Valencia ff. 4r and 6r, Pal. lat. 1726 and the Reg. lat. 1283 figures. If the grade does not separate pregnant from other women there, D016, D167 and D168 are capped at Insufficient evidence, and the abdomen grading of about 500 figures is dropped.

### history 8 · major · 9, rule 'names the right use for at least five of the control diagrams'

The gate is pooled over six to eight controls, about one per use. Several uses in the table have no control: lunar days counted by stars, long and short months by colour, ordered bodily states, body diagram, conception and one stream per person. A Ghent table is recognised by being a table, which says nothing about wheels.

**Consequence.** A profile never tried on any known example could give Supported or Weakened because other, easier uses passed. Section 7 rightly demands three controls per class; section 9 does not.

**Fix.** Apply the section 7 rule to each use. A use carries a verdict only if its profile accepts at least two readable examples of that use and rejects the examples of its registered rival. Uses without examples on disk are reported as counts only.

### history 9 · fatal · 7, albarello, turned box and the historical control classes

The jar profile is not that of an albarello and its controls are mixed. The project's ceramics notes describe a wide mouth, narrower neck, shoulder, pinched wall and a foot set inside the body width, usually closed with tied cloth or parchment. The plan's necessary entries are 'one cylinder, flat base or base ring', which also fit a wooden box, and VQ4 has no option for waist, neck, shoulder or inset foot. The control class 'pharmacy jars' includes the Krems jar, which is turned limewood with a lift-off lid, so it belongs to the rival class. The claim concerns stepped cylinders, but a reader who answers 'stacked tiers' breaks the necessary entry. The Deruta controls (1501), Krems (about 1500) and Brunschwig are also a century later than the parchment, while the Syrian (1400–1425) and Manises (c. 1400–1420) jars, on disk, are missing from the class.

**Consequence.** V070 (albarello) and V072 (turned wood), each the other's rival, cannot be separated. The class may fail its own controls, or V070 may be Weakened by the word 'tiers'. The recorded counter-evidence, a drawn base wider than the body, is never asked about.

**Fix.** Add questions on wall (straight, pinched, bulging), neck and shoulder, foot narrower than, equal to or wider than the body, and a lid that overhangs. Make two classes. Albarelli: Syrian 1400–1425, Manises c. 1400–1420, Paterna, Tuscan c. 1450. Turned wood: Krems, Mary Rose, and boxes in shop pictures. State that material cannot be read from a drawing, so only the profile can be judged.

### history 10 · major · 7, 'Covered cup or church vessel'

The two functions share one profile, but the register makes them rivals: V093 (ciborium, pyx or reliquary) has 'secular gift cup' as rival, and V094 (covered cup) has 'pharmacy display vessel'. The plan's only rival is a jar without a stem. The features the project's church-treasury notes use to separate them, a cross, hinge or fastening, are not asked. The Herrieden vessel is a church control, yet the treasury catalogue leaves its use undocumented (canister-parallels/liturgical/README.md).

**Consequence.** Both V093 and V094 could be Supported by the same answers, without either excluding its registered rival.

**Fix.** Add a question on the finial (cross / figure / plain knob / flag / none) and on hinges or clasps. Split the class. A church vessel needs a cross, hinge or other church sign; without one the pair is 'two functions predict the same picture'. Replace Herrieden as a church control with the Tuulos ciborium, which is on disk.

### history 11 · major · 7 and 12, claims settled by date

Three tier A function claims depend on when the object existed, and the plan has no date test and no profile for two of them. The register already records that Drebbel-type microscopes date from the mid 17th century (V075), that tower-shaped spice boxes are known only from the 16th century (V081), and that the theriac display pair compared is about 1580, with no secure match by 1550 (V071). The verdict table allows Ruled out only through a drawn feature.

**Consequence.** V075 would end as Insufficient evidence although dated instruments and the 1404–1438 parchment date settle it, and V071 and V081 would take reader time for no answer.

**Fix.** Add a dating rule. A function whose earliest dated example or document is later than the latest defensible date of the drawings is Ruled out if invention is documented (microscope). It is Weakened if only survivals are late (spice tower, theriac display jar). Check two dated sources per class on the page. Add a grinding and fermentation profile for V095 or mark it untested.

### history 12 · fatal · 7, 9 and 0, tier A rows with no test

Section 0 promises every tier A row the tests of its type, but section 7 samples only the 45 vessels and 22 look-alikes. No question or prediction covers V244–V253 (bath arches, tub, plant-like pipes, overhangs, streams, bucket, striped arches, fountain, sleeves, staved tub), V135 (six foldout centre objects) or V257 (garden). Section 9 has no prediction for D002, D047/D048 (signs or months), D069, D082 (Pleiades), D099 (T-O map), D102 (winds), D107, D115, D119, D121/D122, D131, D133 (urine flask), D136 (Four Winds), D164 or D178. D137 (a margin star starts an entry) is missing completely: f58r and f103r–f116r are not in the sample.

**Consequence.** About 30 tier A rows would get a verdict without a test or silently none, including all the pictures of bath structures and the star pages.

**Fix.** Add a bath-structure and scene set to the object readers, with closed questions such as wavy lines or blue between two edges, feet and capitals on arches, staves or hoops, a rim with an opening, and rays or shafts. Use readable controls already on disk: Morgan G.74 ff. 3r, 10r, 11r, Valencia ff. 26r, 32r, Fontana f. 23r, LJS 463 view 121. For D137 count stars against paragraph starts and short preceding lines, on the pages not used in the earlier count. Give each remaining diagram one predicted feature from a readable example, or list it as not tested.

### history 13 · major · 10, commonness of a use or property

LJS 236 is named as a source 'organised by simple', but it is the Thesaurus pauperum with other remedies, arranged by complaint. Its headings in shelf-study/evidence.tsv run from falling hair (view 4) and objects in the ear (view 23) to failure of intercourse (view 80), desire (view 82) and swollen breasts (view 84). It has no plant entries to count.

**Consequence.** 'For every plant entry in the source' cannot be done. If agents invent entries from recipes, a property shared by many herbs in the menses chapter will look specific, or common, by construction, and the evidence value of plant uses will be wrong.

**Fix.** Use sources that really have one entry per plant: Macer (cpp 10a 159), the Old English Herbarium edition, Casanatense 459 and Wellcome 626, after checking which of them share text and counting related books once. Keep LJS 236 and the Trotula for the opposite question: of the plants listed for one complaint, how many are among the working names compared with other complaint chapters of the same length.

## inference

The plan does not survive as written, but it is repairable without changing its architecture. Decoy claims, the gate and the file audit are the right skeleton. Three defects can produce wrong verdicts on their own. (1) The order-test rule for Weakened is a tautology. (2) The special-feature form shown just before the six options points at the claim. (3) The control licence for "Supported" can be granted on 2 true passes against 0 decoy passes. Beyond those, the main weakness is that most of the false-positive rates are measured on easier or differently selected material than the claims. This affects the plant controls, repeat foils, vessel controls and use controls. No negative control on MS 408 itself has any decision role, and several "held-out" diagram counts are already recorded in the project. I checked these points against pool.py, controls.py, order_power.py, order-control.txt, controls.tsv, recorded-counts.tsv, claims.tsv and the two earlier calibration READMEs. No MS 408 image was opened.

### inference 1 · fatal · 11 Shared sources and picture order

The condition for calling non-detection Weakened is circular. The primary set is defined as the names not Weakened or Ruled out. The rule then asks that at least 75 % of the names tested came through without being Weakened or Ruled out. That is always 100 % for the primary set. It is also about 100 % for all 71 names whenever the control ratio is too low to allow any Weakened verdict. Surviving is not the same as being right: the plan itself expects most names to end as Still plausible.

**Consequence.** The worse the plant tests discriminate, the more easily this gate opens. history/order-power.txt gives 62-98 % detection with 25 % of names wrong but 20-77 % with 50 % wrong (leaves in order, p <= .01). If half the names are wrong, the test usually misses a true source, yet S claims such as the eight-herbal and fifteen-book rows would be marked Weakened.

**Fix.** Replace the condition with an estimate of how many names are correct. Compute power at the wrong-name share implied by the control rates (the mixture of tT and tD that reproduces the observed MS 408 pass rate), using its pessimistic bound. Use the actual number of retained names, not the 60 fixed in order_power.py, and the new p threshold with enough shuffles. If that share cannot be estimated, every non-detection is Insufficient evidence. State this before the lock.

### inference 2 · fatal · 2 and 4 Special-feature form before the line-up

The line-up reader first answers a form made of the special features of the claimed and rival names plus an equal number taken from other names. The same reader then sees six options that include the claimed and rival plants but not the sources of the decoy features. Half the questions therefore describe exactly two of the six options. Example: a question about a disc with radiating lines, followed by one option sheet showing poppies.

**Consequence.** The form tells the reader which two options matter and primes the claimed plant's diagnostic part. First-place votes for the claim are inflated on true and wrong names alike. The hash gate does not help, because the leak is in the questions and not in the order. The false-yes rate would not reveal it.

**Fix.** Give the special-feature forms to separate readers who never see that drawing's line-up. If they must be combined, draw an equal number of special features from every one of the six options, so that no option stands out. Lock this in design/lineups.tsv.

### inference 3 · major · 4 Options and fillers

Two fillers are chosen as the nearest profiles to the claimed name, and the rival was recorded because it resembles the claimed plant. The claimed plant is therefore the centre of the set: the option most similar to the others. The report compares first-place rates but nothing corrects for this.

**Consequence.** A reader who picks the most typical option, or infers the target from the composition, ranks the claim first without evidence from the drawing. The same reader model does this consistently, so two readers agreeing adds nothing.

**Fix.** Take one near filler from the claimed name and one from the rival, and keep two random. Before the lock run a drawing-free check: fresh agents see only the six option sheets and guess which is the target. If the claimed name is picked above about 1 in 4, recompose the sets. Report this rate beside tD.

### inference 4 · major · 3 From control rates to weight

The licence uses a point ratio on very small counts. With 30 or 36 controls and the 0.5 smoothing, 2 true passes against 0 decoy passes gives a ratio of exactly 5 and tD of 0.014-0.016, so Supported is allowed. My binomial calculation at n = 30: if the true rates are 15 % and 5 % (real ratio 3), the licence is granted 26 % of the time, and at 5 % against 5 % still 10 %. If they are 30 % and 5 % (real ratio 6), it is granted only 54 % of the time. Zero decoy passes in 30 still allows a true rate of 9.6 % (95 % bound).

**Consequence.** The decision whether any plant name may be Supported is close to a coin toss, and it applies to all rows at once. A tD of 0.10 also permits about five false Supported rows if 50 of the names are wrong. The earlier 24-drawing calibration found agreed wrong names on 6 of 24 drawings when the key was absent, so a low tD cannot be assumed.

**Fix.** Require a lower confidence bound: one-sided 90 % lower limit of tT/tD above 2, and at least 8 true passes. Make 2-3 decoy claims per control drawing (different wrong names, different readers) so that tD rests on 70-100 trials, clustered by drawing. Report for the plant set the expected number of false Supported rows (upper bound of tD times the number tested), and state it beside every Supported name.

### inference 5 · major · 3 Controls easier than MS 408: copied pictures

True controls are readable-herbal drawings matched to pictures from other readable herbals, which often descend from the same models. FAMILY treats Marciana as independent of the tractatus group, but history/order-control.txt gives marciana-well626 z 4.6 (p .002), marciana-rome 4.1 and m873-jac 3.7. A control can therefore win its line-up by shared design rather than by plant structure. No such shared source is established for MS 408.

**Consequence.** tT is overstated and fT understated. That makes Supported easier to license. It also makes fD/fT >= 3 easier to reach, so true MS 408 names that fail only because no related model exists would be called Weakened.

**Fix.** Merge families that the order test links (at p <= .01) before drawing control options. In addition, have label readers or the clerk mark each control-option pair as same design, possible or independent, and compute tT and fT only on controls whose options are independent. Use those rates for the MS 408 rows.

### inference 6 · major · 3 and 4 Controls easier than MS 408: names, pictures and used features

controls.py admits only names with pictures in at least two other families, so every control name in pool.txt has 3 or more families. Of the 72 names in pool.txt, 12 have none and 9 have exactly one: herb Paris, lunaria, rupturewort, black bryony, campion, thistle, wood anemone, white bryony and lesser celandine. For those nine the equal-count rule cuts every option to one picture, a condition no control reproduces. Used features are also unequal. MS 408 drawings are coded from years of notes, controls from one short decoy entry, so controls keep more conspicuous features as new for P1.

**Consequence.** P1 and the line-up are both easier for controls. The rates do not describe the MS 408 rows they license, and wrong names in the one-picture group could be Supported on a rate measured with two pictures.

**Fix.** Give a third of the controls one-picture line-ups and report rates by picture count. A one-family name can only use the rate for that stratum. For each control, mark additional questions as used until the count and the plant parts match the median MS 408 drawing, removing the most conspicuous first by a fixed rule. If P1 is unavailable on over half of the MS 408 rows, say so at the gate, because Supported is then out of reach for them.

### inference 7 · major · 3 No decisive negative control on MS 408 itself

The transplant pass rate, the random-filler and near-filler first-place rates are only reported beside the result. No threshold uses them, although they are the only error rates measured on MS 408 drawings. Decoys exist only for readable herbals and come from one agent allowed two pictures per name, a much weaker search than the one that produced the 86 assignments.

**Consequence.** If control drawings discriminate but MS 408's rough style does not, wrong MS 408 names are still marked Supported. The report would print the warning number and keep the verdict.

**Fix.** Add MS 408 decoy claims. After stage A a script picks, for each drawing (or a random 40), the working name that best fits the blind answers and is neither the claim nor its recorded rivals. It gets the full route: P1, P3 and its own line-up with other readers. No plant row is Supported unless the pass rate of real claims exceeds that of these decoys by the same ratio required of the controls. Apply the same limit to the transplant test: if transplanted predictions pass more than half as often as real ones, P1 cannot count.

### inference 8 · major · 0 Sealed recognition fields; correlated readers

The plan uses sealed name fields only to flag items. In the earlier calibration five of six picture readers recognised MS 408 or its style. Readers, profile writers, decoy makers and challengers are one model family that probably knows published identifications, for example of f9v, f2v or f6v. The register itself lists many published proposals as rivals. Control drawings have no such public plant lore for the reader to recall, so tD does not measure this.

**Consequence.** A well-known name can be Supported because both readers recall the literature. Agreement between two readers of the same model would hide it.

**Fix.** Before the lock, run a text-only recall probe: fresh agents with no images are asked for the proposed plant of each folio. Any row where the claimed name is recalled, or is written in a sealed field, cannot rely on whole-drawing results. It needs the line-up repeated on part crops (leaf and stem only, flower only) in which readers do not recognise the page. Otherwise it is capped at Still plausible (contaminated). Print the pass rate separately for recalled and unrecalled names.

### inference 9 · major · 2 P3 and 12 Ruled out for plants

Necessary status is botanical and is written by two agents of the same model. A medieval drawing of the correct plant often breaks a botanical rule. The earlier M.652 test found changed foliage in 4 of 7 pairs carrying one catalogue name. The brake allows one true control in about 30 to be contradicted, a 95 % upper bound of 15 %. It also pools all questions, although each plant relies on different ones.

**Consequence.** Across some 86 claims with many N entries each, a few true names can be Ruled out. The coordinator and challengers examine the MS 408 drawing, but nobody asks whether herbal artists really kept that feature for that plant.

**Fix.** Before a feature may rule out a name, score the same question on all fresh labelled pictures of that plant (and on the controls) with two blind readers. It counts as necessary only if no securely labelled picture clearly shows another option and at least three independent families were checked. With fewer pictures, P3 stops at Weakened. Fix the N list this way before the lock, since it needs no MS 408 image.

### inference 10 · major · 5 Repeats, counterparts and shared models

The claimed counterparts were found by searching the whole manuscript for the best-looking partner. The foils are drawings without a recorded partner, shown with script-chosen look-alikes. They never contain a partner that someone selected as the best match, so f underestimates how often a wrong but well-chosen partner wins. The look-alikes are matched only on coded grouping features, while the claimed partner was also chosen on uncoded resemblance. That favours it in both the matching trial and the count of non-grouping features.

**Consequence.** Wrong pairs, which these same model readers originally proposed for their look, are matched again and become Supported. That would feed false same-plant anchors into the text tests, including the goal's priority repeats.

**Fix.** Build searched decoy pairs. On labelled herbals an agent finds, for each target, the best-looking drawing of a different labelled plant, using the project's search instructions. Put it in as the claimed counterpart with script-chosen look-alikes. Also run at least 20 MS 408 targets with the runner-up from the earlier searches as claimed partner. Use the pass rate of these searched decoys as f, for the matching and for the non-grouping feature test.

### inference 11 · major · 5 Threshold T and the ratio hR/f

There are 12 model pairs and 12 same-plant pairs, but a third have the true partner removed, which leaves 8 of each. T must be reached by 80 % of model controls (7 of 8) and by at most 10 % of same-plant controls (0 of 8, because 1 of 8 is 12.5 %). Zero of eight still allows a true rate of 31 %. The ratio hR/f >= 5 can be met with 2 of 8 hits against 1 of 28 false matches, and it is undefined when f is 0.

**Consequence.** One reader's count of particulars decides whether all K and S model claims can be Supported at all or are capped. A T that passes by luck gives false shared-model verdicts at a rate of up to about a third.

**Fix.** Use at least 30 model pairs and 30 same-plant, unrelated-book pairs with the partner present, and keep the 'none' trials separate. The books on disk supply these. Set T on one half and verify it on the other. Require an upper 90 % bound of 15 % for same-plant pairs, use smoothed rates with a lower bound for hR/f, and state the rule for f = 0. Fund this from the eight vessel-parallel trials and tier B profiles that the plan already lists as cuts.

### inference 12 · major · 7 Vessels: container verdicts

The control requirement applies to function profiles, not to the container verdict, which decides 45 tier A rows. Their recorded rivals are solid turned ornament, finial or candlestick (V01-V18) and row marker or imaginary ornament (V19-V45). The control set has containers and 10 plant roots, but no solid turned objects, and the plan expects too few candlesticks. A finial with a turned seam also satisfies 'separate lid with seam or overhang'.

**Consequence.** All 45 could be Supported as containers although the test was never shown to reject the named rival.

**Fix.** Add at least 12 period drawings or photographs of solid turned or decorative objects (candlesticks, balusters, finials, column drums, table feet, border ornaments), masked like the others. Container verdicts require at least 80 % of containers and at most 15 % of these solids to pass. Lid seam alone does not count: require an inner wall, contents, a lifted lid or an open mouth. If solids cannot be found on disk, cap those rows at Still plausible.

### inference 13 · major · 7 and 12 The count of 45 and row X19

Readers see only the 67 objects the project already isolated, so nobody can find a 46th container or a repeated view. The claim 'exactly 45' then stands by default if nothing is Weakened, even when rows are Insufficient. X19 is also wired backwards. Its tier A claim (V065) says it is a small box or container, yet the X-row rule marks a row Ruled out when readers find a free object with mouth or lid. Section 7 predicts 'plant part' for all X rows.

**Consequence.** The count gets a pass that no test supports. If both readers confirm that X19 is a container, the rule records its claim as Ruled out, although the claim succeeded, and the count of 45 should fall instead.

**Fix.** Give two fresh readers the twelve whole vessel panels with no numbering and ask them to mark every freestanding made object with coordinates. A script compares this list with V01-V45, and the coordinator checks the differences. The count is Supported only if the lists agree and no row is Insufficient. Give X19 its own rule: Supported if mouth, lid or seam is seen, and in that case the 45 count is Weakened or Ruled out.

### inference 14 · major · 7 and 9 Control objects and control diagrams for functions and uses

The function and use profiles are written by agents who see the period sources, and the controls come from the same small set of local sources: Reg. lat. 1283 degree wheel, Getty mansion wheel, Ghent gestation table, Cpg 644 lunary, De balneis scenes, Deruta and Krems jars. The use gate needs five right of six to eight, mostly with one example per use.

**Consequence.** The profiles describe their own controls, so they pass by construction and then license Supported and Weakened verdicts on MS 408 diagrams and vessels. The two reproductive uses, gestation and medicinal bath, would be licensed by the very pictures that suggested them.

**Fix.** Split the sources before the profiles are written: a clerk lists the control pictures and withholds them from the writers, who work from other examples or from text descriptions. Require at least two withheld examples per use plus two diagrams of another use with the same outline (for example a 30-part wheel that is not degrees). A use without a withheld example is capped at Still plausible.

### inference 15 · major · 9 Held-out diagrams and predictions

The held-out diagrams are not held out. history/recorded-counts.tsv already gives the zodiac figures, 21 stars on f67r1, 17 segments on f67v1, the sector series on f68r3, 10 heads and 10 paths on f75v, 12 heads under 7 descents on f84r and 9 figures on f78v. The planner read these before choosing which diagram forms and which tests a rule. PROTOCOL.md says a test chosen after seeing its result is exploratory. The counters may also recall published totals such as 30 figures or 29 stars.

**Consequence.** 'Held-out prediction passes' becomes a restatement of the project's own count, so a use could be Supported on it. A single total typed by both readers may be recall.

**Fix.** Mark a use prediction confirmatory only if a clerk confirms that no record in the project gives that count or arrangement for the test diagram. All others are labelled exploratory and cannot give Supported. For counts, readers place one numbered point with coordinates on every figure, star or division in a wheel cut into sectors with neutral names. The script totals them and compares the points, so agreement is about places and not about a number.

### inference 16 · major · 6 The 238 small drawings

A class is stable only if the tiles show a structure linked to it. The linked list covers root, leaf, flower or fruit and prepared material. It has no entry for complete plant, uncertain object or vessel-like object. The two C2 readers also see the tiles just before the whole view.

**Consequence.** No complete plant can ever be stable, although this is the first class the review must establish. Such drawings are pushed to 'outline-dependent', and the comparison of whole plants, roots and leaves that the goal asks for in section 7 has a hole in it.

**Fix.** Define complete plant as stable when the tiles of both readers contain root strands and leaf veins or stem in tiles from different ends of the drawing. For the other classes state that tiles are not applicable and rely on C1 and C2. Give tiles and grey wholes to different readers. Set the pass on the 36 whole and 12 part controls (raise the parts to at least 30) before the lock.

### inference 17 · major · 10 Verdicts for names

One rule is applied to 42 tier A name rows of at least three kinds. (a) Some claim several plants: nenufar covers Nymphaea and Nuphar, orchis is wide, papaver has two kinds. The table reads two witnesses with different genera as Ruled out. (b) Some concern one picture or label: Auslasser ff. 124r, 130r, 170r, 197r, 200r, 202r, 275r, Cotton f. 23r. They can never have three witnesses. (c) Some have a rival in the same genus: Potentilla reptans or erecta, Persicaria maculosa or hydropiper, the two burnets. Agreement on genus says nothing there. In addition, genera.py fills a missing taxon from the label by a key; 25 of the 36 controls have an empty taxon field.

**Consequence.** The nenufar row could be Ruled out by the evidence that confirms it, and the pentafilon species claim Supported by witnesses that also fit the rival. Counting key-derived genera as witnesses is circular, because the label supplies the genus that is then used to prove what the label means.

**Fix.** Give each N row a type before the lock: one plant, collective, single label or picture, or species. Collective: two independent genera support it, three witnesses with one genus weaken it. Single picture: judged on the label reading plus the plant test of that picture against its rival. Species: a witness counts only if its source states the species. Count only witnesses with an identification by a named modern editor or a period description, never a genus filled in by names/keys.tsv.

### inference 18 · minor · 10 Recipe-list and commonness tests

The Trotula 142 test counts how many ingredients are among the surviving working names, compares it with every recipe of five or more ingredients and requires the top 5 %. A raw count favours long recipes and common herbs. The 20 % and 5 % limits for common and specific have no basis, and values between them have no stated meaning.

**Consequence.** A recipe can enter or miss the top 5 % through its length and the commonness of its herbs, so the fertility-related S and D rows could move without a real link to the drawings.

**Fix.** Score the recipe against random recipes of the same length whose ingredients are matched on how often each herb occurs in the four sources, and use the permutation p. Report the property rate with its interval instead of two cut-offs, and treat the middle range as no evidence.

## coverage

The plan should not be locked as written, but every fault I found can be repaired before anyone opens an MS 408 photograph. The files it relies on mostly exist: pool.py, order_control.py, the 372 neutral views, boxes for all 45 vessels and 22 look-alikes, and most historical images. The list of missing control masks and the no-picture list match what is on disk.

The worst fault is the default verdict. About 40 tier A rows have no test, and the plan would report them as Still plausible. Next come the diagram predictions, whose "held-out" counts are already in the project's records, and the verdict table, which can support two rival uses at once.

Four parts cannot be finished as budgeted: the 12 part controls (six label matches, mostly unsuitable), the commonness tables (image-only manuscripts, and one source not arranged by plant), the challenger stage (50 agents for well over 100 rows), and a meaningful "Weakened" from the picture-order test.

Against the goal file, the plan covers the drawing side of sections 2, 3, 7, 8 and 11 and part of 4. Sections 12-15, 17 and 20 are out of scope because the writing stays uninterpreted, and the plan should say so. Sections 5, 6, 9, 10 and 18 also contain source-only work that it leaves out without comment. Until that is added, the review will say which plant names survive but not what the text beside them should be expected to say.

### coverage 1 · fatal · Plan 12 (verdict table) with 7, 9 and 11; goal 8 and 11

About 40 tier A rows have no question, prediction or sample, and section 12 says "Still plausible is everything not covered by another cell". Rows with nothing assigned in design/claims.tsv: V135 and V244-V253, V257 (Rosettes objects, f78v arches, overhangs, streams, bucket, striped arches, f77v fountain, conduit sleeves, stave tub, garden panels). Section 7 samples only V01-V45, X01-X22 and historical controls. Also S083-S085 (castle and Rocca di Riva), and D001, D002, D067, D069, D082, D099, D102, D107, D115, D119, D121, D122, D131, D133, D136, D137, D161, D164 and D178. For D137, f58r and ff. 103r-116r are not in the section 9 sample at all. Of the vessel functions, V075 (microscopes), V072 (wooden boxes) and V081 (spice towers) get no profile of their own or no controls.

**Consequence.** "Some objects are early microscopes", "the castle is the Rocca di Riva" and "the f66r figure is dead or very sick" would all be published as Still plausible with no test run. That is the same verdict a plant name earns after two descriptions and a line-up.

**Fix.** Add a sixth status, "Not tested", as the default cell. Before the lock, have a script check that every tier A id maps to a named question, sample item and verdict cell, and fail the lock if one does not. Add one object packet of about 15 bath and foldout crops using VQ1-VQ4, VQ7 and VQ8 plus "liquid / solid / cannot tell". Add closed questions for the emblem and centre figures. Mark the rest Not tested, with the reason.

### coverage 2 · major · Plan 9 (diagrams) with 12; goal 11 and 15

The held-out diagrams are not held out. history/recorded-counts.tsv already holds figure counts for all twelve wheels (scans 127-134), all eight sector totals of f68r3, the sector totals of f68v2 (9, 8, 9, 9 and 4), f69v, and the 29 and 59 stars of f68r1 and f68r2. The use tables were written by someone who had read them. Nominating "formed on scans 128-130, tested on 127 and 131-134" does not undo that. The plan admits only that its predictions are "not naive", yet section 12 still grants D-use Supported when the "held-out prediction passes".

**Consequence.** Thirty places per sign, or 29/59 lunar days, can reach Supported by re-finding totals the project recorded months ago. PROTOCOL.md requires a test chosen after its result is known to be marked exploratory.

**Fix.** Have a clerk mark each use prediction "recorded before" or "new" against recorded-counts.tsv, as section 2 does for plants. Recorded totals may settle D-count rows only. A D-use row may be Supported only on an attribute with no recorded value, such as start marks, order of abdomen grade or clothing pattern. Otherwise label it exploratory and cap it at Still plausible.

### coverage 3 · major · Plan 12 (order of precedence and K/S row)

Two rules contradict each other. (a) Precedence puts Supported before Insufficient evidence, but the D-use row relies on Insufficient ("two uses predict the same picture") to stop degrees and schematic days from both passing. (b) If no threshold T exists, sections 5 and 14 say model claims stop at Still plausible, while the section 12 table says Insufficient evidence.

**Consequence.** D009 (thirty degrees) and D010 (thirty schematic days) both meet the Supported cell and precedence keeps both, so two rival uses are Supported together. Every tier A K row and picture-source S row gets a different verdict depending on which section the coordinator follows.

**Fix.** Check blocking conditions first: missing part, no control class, same prediction as the rival, no T. Then apply Ruled out, Weakened, Supported, Still plausible. Use one outcome for "no T" in all three places; Insufficient evidence fits the protocol's wording.

### coverage 4 · major · Plan 11 (picture order); goal 1 and 4

The rule for Weakened is circular, and its power figure would describe a different test. "At least 75 % of names came through without being Weakened or Ruled out" counts names that could not fail: the 12 assigned drawings with no fresh picture, and every name if fD/fT falls below 3. The plan reruns order_power.py only at the new threshold, but that script keeps 60 names. I counted what the plan's own family exclusion leaves of the 60 named large drawings: 39 for the Dioscorides and tractatus books, 34 for Marciana, 33 for Auslasser. I reran the logic at p <= .0025 with 39 names. Detection of a true relative was 70 % (M.873 with Wellcome 626) and 57 % (Naples with M.652) with all names right, and 40 % and 33 % with a quarter wrong. With 60 names it was 97 % for both. Also, only 13 of the 54 names left for Florence or Pavia have a genus mapped anywhere in that book.

**Consequence.** Power computed at 60 names clears the 80 % bar and turns a non-detection into Weakened for S026 or S034, although the real test would miss a true parent about half the time.

**Fix.** Compute power per family with the actual number of names left after exclusion, the actual share present in the book, and an assumed error rate taken from the decoy results, not from verdict counts. Count only names that passed P1 as sound. State now that non-detection for the Dioscorides and tractatus families will be Insufficient evidence. Fix which book represents each family and what happens if an unrelated pair is detected: Marciana with Wellcome 626 came out at p = .0028 and with Rome at .0029, just above the threshold.

### coverage 5 · major · Plan 10 and 14 (commonness tables); goal 4, 5 and 6

The named sources cannot supply the table with ten agents. LJS 236 is the Thesaurus pauperum, a remedy collection grouped by complaint (its women's medicine sits together at views 84-96), so it has no "every plant entry" to count. Casanatense 459 (593 PDF pages) and Wellcome 626 (647 pages) are image-only: pdftotext returns nothing for the sampled pages, and local-sources.tsv records only "selected readings" and a "partial line transcription". cpp 10a 159 is also image-only, 100 pages. Recording ten properties for every entry means transcribing whole Latin or French manuscripts.

**Consequence.** The denominators will be partial, so "common" (20 % of all entries) and "specific" (5 %) cannot be computed. The menses, conception and cooling associations and the "top 5 %" recipe test would then rest on whichever pages were read.

**Fix.** Use sources with full text on disk: the Old English Herbarium in Cockayne (analysis/reproductive-tests/05-recipes/originals/leechdomswortcun01cock_djvu.txt) and, for recipes, Green's Trotula (derived/green.txt). Download one complete Macer edition and one printed Circa instans before the lock. For the manuscripts, draw a seeded sample of 60 entries each and report intervals. Drop LJS 236 from the per-plant table and use it only for recipe co-occurrence.

### coverage 6 · major · Whole plan against goal 2, 4, 5, 6, 9, 10, 18 and 19

The plan never says which goal sections it covers. Leaving the MS 408 writing uninterpreted rightly puts the text parts of 3, 7, 8 and 9 and all of 12-15, 17 and 20 out of scope, but that is not stated. Several parts that need only readable sources are also missing without comment: the per-plant record of names, variants, preparations, combinations and dangers (2, 4); the order of topics in a herbal entry and the predictions drawn from it (5); the property matrix, where goal 6 lists 35 complaints and 21 qualities with explicit opposites and the plan has ten properties tied to no plant table; formulas and quantities in historical recipes (9, 10); and the browsable evidence register (18). gallery/ is empty and the only output step is "report (3)".

**Consequence.** The review ends with verdicts on names but no list of what each surviving plant's page should say. The later text tests would have nothing written in advance to test, and the goal would look more complete than it is.

**Fix.** Open the plan with a table of sections 1-20 marked covered, partly covered or deferred to the text stage. Add one source-only step of about 12 agents for names not Weakened or Ruled out: names and variants, parts used, preparation, properties with yes / explicit opposite / not stated, and topic order, each with a page reference. Start from analysis/qualities/evidence.csv (277 hot/cold/dry/moist records). Add a scripted register page in gallery/ linking each row to its packet, answers and source page.

### coverage 7 · major · Plan 8 (placement); goal 7

Goal 7 asks which inscriptions physically belong to which drawings. The plan's blocks take writing inside vessels, repeated edge strips, two-plant pages and folds. The tier B caption rows are not named in any block: vessel labels V1-V18 against neighbouring roots, and the captions of F001-F049, F069-F143, F175, F191, F192, F212, F213, F220-F227 and F240. The tier B rule gives them only what falls out of other answers, and PQ1 is asked only of runs in the listed blocks.

**Consequence.** The review can support a plant name on a small drawing without saying whether the writing beside it belongs to that drawing. A label test on that anchor could use a neighbour's or a vessel's caption, which is the error already found under F204.

**Fix.** Apply the three layout rules by script to every short run, using the boxes already in analysis/shelf-study/results/placements.tsv and vessels.tsv, and publish agree / disagree per run. Ask PQ1 of two readers for the runs where the rules disagree and for all runs beside the 26 assigned small drawings. About eight more agents cover this.

### coverage 8 · major · Plan 13 and 14 (challengers and coordinator viewing)

Fifty challengers cannot give "every provisional Supported and Ruled out" one challenger and every Ruled out a second. Tier A alone has 67 single-object vessel rows (V01-V45 and X01-X22), 55 L rows, 42 N rows and about a dozen counts, most of them simple observations likely to end Supported. The stage is also listed as "never cut". The coordinator must open each of the same rows at original pixels and answer blind. The step table sums to 417 without the 33 reserve agents it says are included.

**Consequence.** Either well over 100 verdicts are issued without the check the protocol requires, or the run stops at this stage with verdicts unfinished.

**Fix.** Batch challenges by packet: one challenger per scan for container, placement and count rows (about 25 agents), and one per row only for P, R, K, S and D-use. Reserve second challengers for Ruled out. Budget about 90 agents and state the total as roughly 490 with the reserve; the limit is 1,000 per run. Let the coordinator work per scan with a prepared list of closed questions.

### coverage 9 · major · Plan 1 and 6 (part controls); goal 7

The 12 part controls do not exist. Matching `radix|root|semen|seed|folia|cortex|lignum|gumm` against the label field of analysis/herbal-index/plants.tsv gives six entries: two are lignum aloes, three are bare "Radix" (one catalogued as Radish) and one is "folia/follio". Adding the common-name field gives 14, including flax and gromwell, which are plants named for their seed. None is a control for cut, tied or prepared material, the class section 6 most needs to separate.

**Consequence.** The false "whole" rate for the 238 small drawings would be measured on whole-plant pictures keyed as parts, so correct readers would look wrong. The "prepared material" class would have no error rate at all.

**Fix.** Build part controls by crop. A masker who sees no MS 408 cuts 12 roots, leaves or flower heads from labelled medieval pictures not used elsewhere, with a clean margin. Add any cut or bundled drugs found by label readers in the Tacuinum and shop scenes on disk. If fewer than five prepared-material controls exist, report that class without a verdict.

### coverage 10 · major · Plan 10 and 12 (N rows); goal 4

The N rule fits only claims of the form "this name points to one plant". The section 12 table drops that condition, which section 10 had stated. At least 15 of the 42 tier A N rows concern one label or picture (Auslasser ff. 124r, 130r, 170r, 197r, 200r, 202r and 275r, Cotton ff. 23r and 41v, M.652 f. 31r, Marciana's cardo ortulano, Carrara's two vines), so three independent witnesses cannot exist. Label readers transcribe the caption but nothing tests which plant is drawn. Other rows claim that a name covers more than one genus, or that no source identifies it.

**Consequence.** N015 ("nenufar covers two genera, Nymphaea and Nuphar") would be Ruled out by the very witnesses that confirm it. N049 (f. 202r is an orchid despite its Primula label) and N081 (rupturewort on f. 275r) can never rise or fall, though they key plant claims F198 and H038.

**Fix.** Split N into three kinds before the lock. (1) One name, one genus: the present rule. (2) Collective name: Supported when two confirmed independent witnesses give different genera. (3) What a single label or picture shows: caption agreed by both label readers, plus GQ answers on the masked picture scored against the profiles of the two candidate plants, with a cap at Still plausible if the identification rests on one modern catalogue.
