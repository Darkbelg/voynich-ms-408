# Can a medieval plant drawing recover its written name?

18 December 2026 · [Inspect all 45 drawings and scores offline](index.html) · [Methods and reproducibility](methods.md) · [Source ledger](sources.csv) · [Card results](results.csv)

**Keep the atlas scores as comparisons. I found no defensible cutoff for turning a winner into a plant name.** With the intended group among three choices, the mean of two blind readers’ scores put it first on 14 of 15 held-out drawings. When two other readers saw those drawings with the intended group omitted, **seven still gave a wrong winner a mean of at least 80**. Five of those seven led by at least ten points. Even a strong lead can survive a missing answer.

This is a **proxy test**. I reproduced both catalogues’ ordering from their inputs. The percentages themselves were supplied judgments. The rubrics specify priorities and four bands, with no numerical recipe. I applied those criteria to named plant groups, using ordinary wild or historically plausible forms. The original catalogue mixes genera and species. It would be much harder to tell two closely related species apart. Neither CSV has been changed. [Score audit and exact rows](methods.md#where-the-scores-came-from)

## What the readers had to recover

The question was whether the picture could predict the **name written beside it**. A medieval label can be ambiguous, erroneous or applied to a different plant today. Two independent readers examined the ink of the names with the target picture largely covered. Two others proposed names with the labels covered. Four more judged plausible alternatives. All were separate AI contexts. No generated pictures were used. The coordinator saw the answers when constructing the lists. Readers could recognize the style and might know these public images from training.

I used all five archived British Library Sloane 4016 comparisons plus neighbouring subjects for calibration. I held out 32 different rectos from Vitus Auslasser’s 1479 herbal, Munich Clm 5905. The latter selection includes schematic, unflowering and partly drawn plants. Of 42 candidate subjects, **20 had a usable working key and 22 stayed open**. See [both](votes/names.md) [readings](votes/names2.md), [each decision](decisions.txt) and [sampling limits](methods.md#what-was-hidden). In particular, the *Primula veris* wording on [202r](../reproductive-tests/01-plants/originals/202.jpg) ([Munich](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00092488_00407/full/full/0/default.jpg), lower left) conflicts with an easy equation of its paired swellings and modern orchid filename with an independently known orchid. It was excluded. This selection can favour familiar, recognizable plants.

| Test, counted once per drawing | Sloane calibration | Auslasser held out |
|---|---:|---:|
| Usable labels | 5 of 10 | 15 of 32 |
| Genus anywhere in either catalogue, same counts for both | 4/5 | 15/15 |
| Unaided first answer, readers 1 and 2 | 4 and 3 | 15 and 15 |
| Within up to three unaided suggestions, each reader | 4/5 | 15/15 |
| Supplied trio with target, first for A and B separately | 3 and 3 | 13 and 14 |
| First by mean score, no tied leads | 3/5 | 14/15 |
| Wrong winner ≥80 with target supplied | 1/5 | 1/15 |
| Wrong winner ≥80 with target absent | 3/5 | 7/15 |

These are separate tasks. Supplying the right name tests ranking conditional on coverage. It cannot show how often the Voynich lists contain the intended plant. Even the unaided result is conditional on an archive originally assembled for atlas comparisons. The supplied trios show much better performance in Munich than the five correct answers expected from uniform guessing on 15 cards. There was **no observed gain over the unaided first answers** there. Separate readers and tasks prevent attributing the difference to the rubric. Dropping the shared *Calendula* target, which in Munich relies on a gloss, leaves 13/14 correct and six high false winners with the key removed.

### Two errors worth inspecting

* [Sloane 23v, upper right](../reproductive-tests/01-plants/originals/E14.jpg) ([British Library via Commons](https://upload.wikimedia.org/wikipedia/commons/0/05/BL_Sloane_4016%2C_f.023v.jpg), [P36](index.html#P36)). The label reads *Calendula*. Three crowded fans sit on a low curved bar. Both ranking readers favoured *Hieracium*, mean 88, over *Calendula*, 59.5. On [Munich 282r](../reproductive-tests/01-plants/originals/282.jpg) ([original](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00092488_00567/full/full/0/default.jpg), [P38](index.html#P38)) the *Kalendula* gloss accompanies separated blades along one upright stem. Both chose *Calendula* at 90. The earlier [project comparison](../root-to-page/controls/report.md) already noted this difference. The name persists across a major change in layout. The two pictures need not depict the same species.
* [Munich 142r](../reproductive-tests/01-plants/originals/142.jpg) ([original](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00092488_00287/full/full/0/default.jpg), [P26](index.html#P26)). Both unaided readers proposed yarrow first, consistent with *Millefolium* at the foot. Both ranking readers preferred carrot, 84.5 against yarrow’s 68. They treated the sloping, tapering base as strong evidence for carrot. The separated upper view favoured yarrow, the base alone hemlock. Three domes over fine foliage suffice for several stories about a plant. This is the only held-out ranking error.

## What the numbers can support

| Mean score band | Sloane intended / rival options | Munich intended / rival options | Munich winners when target absent | Historical MS 408 large drawing leads |
|---|---:|---:|---:|---:|
| Below 40 | 0 / 1 | 0 / 2 | 0 | 1 |
| 40–59 | 1 / 1 | 0 / 15 | 0 | 89 |
| 60–79 | 1 / 6 | 1 / 11 | 8 | 42 |
| 80–100 | 3 / 2 | 14 / 2 | 7 | 2 |

The first two columns count all three options per keyed card in A/B. The third counts only C/D leaders. The final column is a [range check](ranges.txt), with historical sorting retained. The [specified rule](protocol.md) found **no qualifying threshold** on Sloane. The held-out figures describe the existing bands. No threshold was selected on Munich. Even the lowest winning mean in Munich with the target present, 84.5, exceeds all but the highest revised atlas lead. So these results cannot supply odds for a Voynich 44, 54 or 67.

An important alternative explanation is that C/D simply scored more generously. If we delete the target *after* A/B score the list, only two Munich cards have a remaining rival at 80. In C/D, six of the seven high wrong winners were already among the original rivals. On [175r](../reproductive-tests/01-plants/originals/175.jpg) ([Munich](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00092488_00353/full/full/0/default.jpg), [P33](index.html#P33)), *Brassica* scored 76.5 with celandine present, 92.5 without it. Both groups saw four yellow petals and narrow pointed structures. We changed both judges and lists. The [comparison](sensitivity.txt) establishes the risk of a high wrong score, without isolating its cause.

## Which parts helped?

| Held-out trait rated with whole drawing visible | Usable cards | Intended group uniquely first | Tied leads | Points against two rivals per card |
|---|---:|---:|---:|---:|
| Growth habit and branching | 15 | 11 | 3 | 27/30 |
| Leaf shape and insertion | 15 | 10 | 5 | 26.5/30 |
| Flowers or fruit, excluding hue | 14 | 11 | 2 | 24/28 |
| Colour alone | 15 | 7 | 8 | 24.5/30 |
| Root or basal structure | 11 | 4 | 6 | 16/22 |

Half a point per tied pair. Colour often eliminated one rival while leaving two options tied. Layout, foliage and flower or fruit structure did well here, but layout failed on Sloane *Calendula*. A simple sum of trait ratings got 14/15, and dropping any one trait still gave 14/15. There is no basis here for precise new weights. Readers saw the whole plant when judging traits, so recognizing a familiar plant could inflate several ratings together. [All scores](ratings.csv) · [Calculations](summary.txt)

In an [exploratory physical separation](parts.md), two fresh readers saw complementary cuts, one view per subject per reader. On the eleven held-out drawings with a visible base, **the base alone won six times, the rest alone ten**. In Sloane it was one plus a tie versus two out of four. A useful counterexample is [Sloane 21r](../reproductive-tests/01-plants/originals/E13.jpg) ([original](https://upload.wikimedia.org/wikipedia/commons/a/a3/BL_Sloane_4016%2C_f.021r.jpg), [P32](index.html#P32)). The thick forked base narrowly recovered bryony. The vine alone went to cucumber. Keep a distinctive base as a test against rivals. Avoid letting it settle the name by itself. [Every separated result](separated.csv)

Bouchard’s earlier [two-aristolochia comparison](../bouchard-overlap/originals/research/2026-11-18-formes-souterraines/herbier/RAPPORT.md) ([original, opening paragraph](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-formes-souterraines/herbier/RAPPORT.md)) selected a named long/round opposition and checked the forms against text in two herbals. The long form was clearer in one, the round in the other. The present task used different pictures and tested ranking against alternatives. No priority claim follows.

## What changes for MS 408

The [three full pages](index.html#P43) received the existing candidates reduced to genera, with no supplied proposed scores. At least one reader recognized the pages. There is no independent answer key. Point values below are means of two new resemblance judgments. They are useful for checking the ordering, not replacement percentages.

| Folio | Original lead → historical lead | New whole-page scores | Base alone / rest alone |
|---|---|---|---|
| f1v | Nightshade 64 → same 54 | Atropa 56, Solanum 50.5, Paeonia 49.5 | Paeonia 43 / Atropa 73 |
| f29r | Aloe 50 → foxglove 44 | Aloe 71.5, Digitalis 40.5, Phytolacca 29 | Aloe 64 / Aloe 63 |
| f41v | Monkshood 69 → same 67 | Aconitum 78.5, Daucus 52, Dactylorhiza 31 | Aconitum 72 / Aconitum 73 |

**[f1v](../../images/004_1v_1006077.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006077)) remains unresolved.** In [x1280–1760, y380–780](f1v.png) the dark dome emerges behind three pale rounded lobes at the top. I cannot tell a fruit from a dark floral centre. The terminal position and single occurrence weaken both nightshade analogies. The base-only preference for peony was a one-point difference over black nightshade. Compare [Auslasser 283r](../reproductive-tests/01-plants/originals/283.jpg) ([Munich](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00092488_00569/full/full/0/default.jpg), [P28](index.html#P28)). Several dark bodies sit laterally in pointed green cups. Its 94.5 for Atropa is a resemblance check only. Neither label reader established Atropa from [the writing](labels/L126.jpg). A second, clearly lateral fruit with a spreading lobed cup on a related drawing would change the comparison.

**[f29r](../../images/057_29r_1006130.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006130)) no longer has a stable foxglove lead.** The [enlargement at x1240–1700, y635–1600](f29r.png) shows a pale segmented rim surrounding the top red oval. An opening is quite plausible. Five smaller red ends face up or out below it. I see no clear one-sided run of hanging bells. Both whole-page readers preferred aloe. The [labelled aloe on Sloane 16r](../reproductive-tests/01-plants/originals/E15.jpg) ([original](https://upload.wikimedia.org/wikipedia/commons/e/ec/BL_Sloane_4016%2C_f.016r.jpg), lower left) has a narrow upright toothed fan, unlike the broad draping tiers here. The base reader even considered the straight lower lines possible leaves. I would reopen the candidate list. Neither the red paint nor the score decides which structures are flowers.

**[f41v](../../images/082_41v_1006155.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006155)) is the best of these three for a further test.** Both the divided blades above and the crossed necks with swollen pendants below (x1350–2310, y2300–3500) separately favour monkshood within this trio. Yet [x1160–2280, y310–830](f41v.png) shows small outlined blue units spread over a fan of fine rays. I cannot resolve individual hoods. Carrot explains the radiating canopy better, while the orchid comparison preserves the paired swelling but conflicts with the leaves. Neither Aconitum nor Digitalis was a securely keyed positive in this benchmark. A labelled drawing that combines this canopy with the divided leaves and paired base, tested against close alternatives, would matter more than another high resemblance score.

**No word has been read.** I would use f41v to test a proposed plant or part reading only if that reading independently predicts which other drawings carry the same feature and which lookalikes lack it. A match to a proposed name on the page used to choose it would be circular. These results establish neither a plant name in the writing nor a medical use, ordering rule or alphabet.
