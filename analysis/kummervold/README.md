# Where the ink stops

[Compare the ink at equal scale](index.html) · [Kummervold’s thread](https://x.com/peregil/status/2131424437769781710) · [Offline post](originals/2131424437769781710.json) · [Preprint](https://arxiv.org/abs/2612.17262) · [Full offline PDF](originals/2612.17262.pdf) · [Source ledger](sources.tsv)

**My judgment, 21 December 2026.** The diagram is a useful summary of which shapes tend to occur together. The margin effects deserve to be taken seriously. The inference that the scribes routinely sacrificed the identity of words goes beyond what the comparisons show. No reading, language or translation follows. For MS 408 I would keep the observed variants, mark the ends of rows and interruptions separately, and leave an apparent missing ending blank.

## What was claimed

Per E. Kummervold’s 11 December thread introduces a preprint, arXiv v1, internally v1.2, dated 10 December. The four original attachments are [introduction](originals/HZRV_xxXQAAtT_x.png), [example](originals/HZRWGhCWMAAxf7f.jpg), [hands](originals/HZRWNClWIAEBFDu.jpg) and [diagram](originals/HZRWXJ4XUAEtQ_l.jpg). The corresponding posts are [1](https://x.com/peregil/status/2131424437769781710) ([local](originals/2131424437769781710.json)), [2](https://x.com/peregil/status/2131424441242689634) ([local](originals/2131424441242689634.json)), [3](https://x.com/peregil/status/2131424444279366128) ([local](originals/2131424444279366128.json)) and [4](https://x.com/peregil/status/2131424446883758414) ([local](originals/2131424446883758414.json)). The saved reply IDs form one chain.

Three percentages measure different things in [pp. 2–6, Figs. 1–3](https://arxiv.org/pdf/2612.17262#page=2) ([offline](originals/2612.17262.pdf#page=2)).

* **88.1%** of the starting information between adjacent signs within editorial words survived clustering on the 22 blind pages. This tells us about local spelling. Two different signs can have similar neighbours.
* **95.0%** of steps between different classes on those pages fit shared borders or shortcuts. The example written as `qokedy` follows Q → O → K → E → D → Y. Each arrow counts once.
* **97.8%** applies to recurring forms on the blind pages with added allowances for splitting at L, suffixes and compounds. The strict one-pass figure there is 88.7%. With all forms included, even singletons, the expanded test gives 93.6%. None measures how much text anyone has read.

The author reports a common structure with different transition frequencies across five assigned hands. Hand 4 enters through just four blind pages. Shared spelling constraints could also occur across varieties of one writing system. The diagram does not identify a physical device. Kummervold acknowledges that a dense transition table describes the validation sample more economically, 33,910 versus 35,163 bits including model cost ([p. 4 and Extended Data Fig. 3c](https://arxiv.org/pdf/2612.17262#page=22), [offline](originals/2612.17262.pdf#page=22)).

## A check on the 24 links

I asked whether the picture predicts which pairs will occur better than simply listing common pairs. I used every discovery and validation page **named** in [Supplementary Table 1, PDF p. 31](https://arxiv.org/pdf/2612.17262#page=31) ([offline](originals/2612.17262.pdf#page=31)). This is a retrospective check on selected pages, with the author’s classes already supplied. The author had access to many more discovery pages. The five named validation pages are all herbal pages marked Currier B in RF1b.

* Fit a frequency list on f57r, f66r, f75r, f75v, f78r, f84v, f89r2, f103r, f111r, f113r, f114r, f114v, f115r and f116r. These gave 4,997 usable groups out of 5,344.
* Score on f26r, f33v, f40r, f46v and f94r. These gave 448 usable groups out of 476. Count changes of class in either direction, skipping 15 same-class steps. Test the list and the diagram on exactly the same 1,306 changes.

| Check on the five named pages | Diagram | Most frequent pairs |
|---|---:|---:|
| 19 shared borders | 1,186 (90.8%) | 1,182 (90.5%) |
| 19 borders plus five links | 1,243 (95.2%) | 1,248 (95.6%) |
| Refit and score 24 links omitting steps out of L | 1,222 / 1,249 (97.8%) | 1,222 / 1,249 (97.8%) |

The five-step difference in the second row is small. The diagram has three more hits on f26r. The list leads on each of the other four. In training, AE and AS tie for 24th at 78. Alphabetical order keeps AE. Choosing AS would add ten test hits. Enforcing the paper’s shortcut arrows instead of allowing both directions gives the diagram 1,237 hits. This tests pair coverage only. It does not evaluate starts, stops, path direction, model cost, or the full word classifier.

**The informative part is where the lists differ.** They share 21 pairs. The frequency list alone contains CL, KL and LY. Kummervold already suggests that L can hide a boundary (p. 4). After seeing the discrepancies I removed every transition going **out of** L in both training and scoring. I kept steps into L and never joined the signs on opposite sides. The 24 most frequent remaining pairs give exactly the 19 borders and five extra links. Rank 24 occurs 69 times, rank 25 only 40. The very same set returns in all 14 fits leaving out one discovery page at a time, and under the five alternative preprocessing choices below. No other single excluded source class reproduced it in the main run. This is a post hoc comparison. It assumes the classes and the number 24. It shows how little geometry is needed to recover the list. It cannot establish that a space was actually omitted after any L.

[Ranked counts](results/pairs.tsv) · [Ranks after excluding steps out of L](results/after-L.tsv) · [Leave-one-page-out and validation counts](results/pages.tsv) · [All controls](results/controls.tsv) · [Alternative mappings and spaces](results/coverage.tsv)

### What went into the counts

[RF1b](https://www.voynich.nu/data/sta/RF1b.txt) ([offline](originals/voynich.nu/data/sta/RF1b.txt)) is a combined edition derived from ZL and Glen Claston’s v101. The [editor’s description](https://www.voynich.nu/transcr.html#RF) ([offline](originals/voynich.nu/transcr.html#RF), also line 1546) and [STA explanation](https://www.voynich.nu/extra/sta.html) ([offline](originals/voynich.nu/extra/sta.html)) matter here. STA can package several visible parts together. Comparing RF with [GC](https://www.voynich.nu/data/GC2a-n.txt) ([offline](originals/voynich.nu/data/GC2a-n.txt)) partly reuses its input. The [LSI archive](https://www.voynich.nu/data/beta/LSI_ivtff_0d.txt) ([offline](originals/voynich.nu/data/beta/LSI_ivtff_0d.txt), lines 63–109, 181–211, 266–290) also contains converted and aligned readings. Five matching entries confirm agreement on that rendering. They cannot establish that an unwritten sign was intended.

[check.py](check.py) uses the union of Supplementary Table 2 and Extended Data Fig. 1 ([PDF pp. 32 and 20](https://arxiv.org/pdf/2612.17262#page=20), [offline figure](originals/2612.17262.pdf#page=20), [offline table](originals/2612.17262.pdf#page=32)). The figure supplies Ba → D, Aa → A, Ab → Y and E2 → O. The table instead lists F2 under O and omits those four codes. Retaining both is a choice. Compound U1/U2/T1/T2 expands to CK per p. 16. The exact mapping and traced links are in the script. Discard entire groups with [unmapped signs](results/unmapped.tsv). Never bridge across an unknown sign.

Periods and illustration gaps divide groups. Exclude groups containing a doubtful comma. Ignore inline hand tags. Keep @P, +P, =P and *P loci. The prose list on p. 15 omits *P, but both archives mark the paper’s f75v.12 example *P0. Reruns separately use the table alone, treat compounds as C, split doubtful spaces, close doubtful spaces, or drop *P. Archives retain all original punctuation, comments and alternatives. The [printed Fig. 3b](https://arxiv.org/pdf/2612.17262#page=6) ([offline](originals/2612.17262.pdf#page=6)) gives shortcut counts summing to 3,669. On its printed 73,270-step denominator that gives 5.0%, short of the reported 5.9%. Whether reverse steps or other rules account for the difference remains open.

The author reports 52 discovery, 27 validation, 22 blind and 125 reserved pages. The last 125 had contributed to preliminary counts per p. 15. I could not verify the split, timestamp, classifier or full blinded figures. The public preprint names only part of the split. [Code availability, p. 18](https://arxiv.org/pdf/2612.17262#page=18) ([offline](originals/2612.17262.pdf#page=18)) defers public access to the peer-review package. I found no public runnable release. The arXiv source endpoint returned the same PDF. I did not try to reconstruct the reserved set. The separate visual-book surveys below and the LSI lookup use material already available in the project or public editions, without assigning it to any unpublished split.

## Does the writing lose an ending?

The most useful example is [Fig. 5e and Supplementary Fig. 2, cards 4 and 10](https://arxiv.org/pdf/2612.17262#page=36) ([offline](originals/2612.17262.pdf#page=36)). The paper itself includes both locations. The line numbers here identify archive loci. The visual book numbers rows and separate writing areas differently. Coordinates are original pixels from top left.

| Passage | Visible evidence | Transcription |
|---|---|---|
| [f75v.12](plates/band.png) · 136006022–025 · x1408–1511 y694–756 | Two tall shafts joined high, two small unbarred cups, two offset lobes. A descent from above reaches the upper lobe. About 30 px to the wavy band by eye. No additional descending pocket. Beyond it an arc over a cup has an uncertain join, then a ring and a loop with a diagonal tail, 136017001–003. | LSI 21191–95 gives `keed` across from `sol` in all five entries. RF 2594 gives Q1 K2 B1 before the gap. |
| [f75v.45](plates/interior.png) · 136050031–034 · x1592–1706 y2360–2428 | Same four outlines after a linked triangle and ring. Both lobes close. About 42–43 px before another written group without a drawing. The next two runs go from paired cups to a descending pocket, with no clear double loop. | RF 2627 gives D1 A1 **Q1 K2 B1**. Four LSI entries give `qokeed`. The C line differs, LSI 21375–79. |
| [f75r.13](plates/repeat.png) · 135013006–009 · x604–752 y1026–1109 | Here a distinct low pocket and long descending right edge follow the paired cups and double loop. The index represents both cups under ink 135013007. | RF 2541 gives Q1 K2 B1 A2. LSI 20877–80 gives `keedy`. |
| [f84v.30](plates/pool.png) · 154030008–011 · x873–989 y2235–2306 | Closer match in spacing, about 27–28 px before and 29–31 px after. Both readers mark the last double loop doubtful. The drop of 154029009 meets its upper-right edge. | LSI 26312–15 gives `keed` inside the line. RF 3443 ends in Ba, GC 3603 has 7 where GC 2736 has 8 on f75v. |

Originals and local copies for [f75v](https://collections.library.yale.edu/download/tiff/1006209) ([TIFF](../../images/136_75v_1006209.tif)), [f75r](https://collections.library.yale.edu/download/tiff/1006208) ([TIFF](../../images/135_75r_1006208.tif)) and [f84v](https://collections.library.yale.edu/download/tiff/1006227) ([TIFF](../../images/154_84v_1006227.tif)). The printed card’s 17 px clearance and 252 px for the middle example use a different measurement from visible gaps on the original. I use neither printed value to decide what could fit.

The strongest case for an omitted curl is the longer form on f75r and the dominant continuation in similar passages. The same-page interior case weakens a purely spatial explanation. Its longer beginning makes it an imperfect control. The closer unprefixed example is also the least certain. A complete shorter form, an abbreviation, or a copying lapse remain plausible. The rarer final pattern warrants inspection. **I would not add a curl.**

The four-outline search uses G3 G296 G296 G64 from the visual book, independent of EVA spelling. It counts sequences anywhere on an indexed row with no internal box gap over 20 px. Repeated IDs can describe two separately indexed parts. The longer form adds G75 within 20 px. This is a search through existing visual classifications, with fallible divisions. It does not establish a four-character word.

| Restriction on space before G3 | Scans 135–154 with G75 | Scans 183–205 with G75 |
|---|---:|---:|
| Any | 341/359 | 414/495 |
| Start or ≥10 px | 25/29 | 34/44 |
| Start or ≥15 px | 11/15 | 20/25 |
| Start or ≥20 px | 3/6 | 11/15 |

The f75v band case has a 22 px box gap before G3. Many of the 359 windows begin inside a longer sequence, 267 immediately after a ring. The shrinking denominators show why a frequent continuation cannot simply be restored. The thresholds are exploratory, including a 25 px check in [the summary](results/ink-summary.tsv). [Every occurrence with ink IDs](results/four-shapes.tsv) · [Code](ink.py).

### Two checks against convenient examples

**Four repetitions.** Across f75r.13, 135013010–015 and 135048001–018, x778–2004 y1043–1160, both readers see four close G1 G87 G3 G296 G64 G75 runs, one west and three east of the illustration. There is only one free cup in each. The fourth lower lobe looks more open. The next group has a slant and returning bowl instead. The paper’s “verbatim” description holds in the displayed EVA and after class merging. In RF1b the first three runs end B1 A2 and the fourth Ba A2. GC 2682 likewise distinguishes 8 from 7. These witnesses overlap. [STA1 definitions, p. 3](https://www.voynich.nu/data/sta/STA1_def.pdf#page=3) ([offline](originals/voynich.nu/data/sta/STA1_def.pdf#page=3)) keep both variants. Their linguistic status and the reading order across the drawing remain open.

**Joins at a fork.** [f26r](https://collections.library.yale.edu/download/tiff/1006124) ([TIFF](../../images/051_26r_1006124.tif), [detail](plates/stems.png)), x930–1850 y850–1190. At 51018001 the pocket is followed by two free slants and a returning bowl. At 51021001–002 the first low outline is open or faint before two shafts. At 51025001–002 and 51026001–002 a double loop and pocket flank a stem. A descent merges with its edge. The proposed joins in [Supplementary Table 5](https://arxiv.org/pdf/2612.17262#page=34) ([offline](originals/2612.17262.pdf#page=34)) span the **first** stem on row 7 and the **second** on rows 8–9. The intervening groups are real. Whether the parts should be read together remains open. See RF 667–669, LSI 6981–91 and GC 714–716.

The paper reports that 16/18 selected pre-drawing groups fail to combine with what follows into a form attested elsewhere. Its comparison with random splits of existing words tests a particular continuation rule. Its own ordinary-neighbour comparison yields very few joins too, 4.01% versus 7/272 or 2.57% for all gaps. Those groups differ in selection and length. Failure to join is compatible with ordinary separate groups. It tells us little about deletion without independent evidence for a particular missing stroke.

## The margin effect survives a change of evidence

The strongest practical result is a warning about layout. On the 19 named RF1b pages I counted endings B3/B4 in the last group of lines immediately followed by a continuation of the same P subtype. The comparison uses the other groups on those same lines. I excluded one-group rows, terminal illustration breaks, rows with a doubtful last group and individual ambiguous inner groups. There were **102/559 (18.2%)** at the edge against **35/4,694 (0.75%)** inside, a 24.5-fold ratio. Excluding every row with an illustration gap gives 89/493 versus 25/4,147. These are my counts. The paper's primary 38.5-fold and blind 12.1-fold ratios use different pages and rules ([p. 9](https://arxiv.org/pdf/2612.17262#page=9), [offline](originals/2612.17262.pdf#page=9)). [Each site](results/layout.tsv) · [Per-page totals](results/margins.tsv).

I separately counted the visible outline G799, a small upper eye with a long descent, without identifying it one-to-one with either transcription code. Following the [earlier project comparison](../sentences/README.md#L89), I used the last indexed position of each physical row and all internal positions with 20–80 px to the next box. The two stretches cover the illustrated bathing pages and the late starred pages. Tentative, feature and unknown readings stay in the denominator as unknowns. The [row map](../parallel/lines/README.md) sometimes treats the two sides of an illustration as separate rows. A row end need not be at the parchment edge.

| Scans | Row ends | Before 20–80 px on the same row |
|---|---:|---:|
| 135–154 | 60/844 | 11/4,060 |
| 183–205 | 241/1,084 | 42/6,056 |

[All positions and coordinates](results/edge-sites.tsv) · [Summary including other gap widths](results/ink-summary.tsv). These counts reuse the project's [visual edition](../parallel/index.html) and [display code](../grounding/display.cjs). They share the manuscript, some of the same pages and editorial judgments. They are descriptive and were not selected blind. The association alone cannot tell an abbreviation, line marker, positional form and change of intended word apart. In particular, comparing a selected pair of strongly positional endings with all Latin suspensions at once is not a matched comparison of equally specific signs.

The paper's other findings are worth distinguishing. Plumes cluster at the top, successive starts avoid some repetitions, and a dependency between nearby group boundaries fades across lines. A near-zero pooled test is compatible with weaker or different dependencies. The article itself gives a detection threshold of 34.4% of the within-line coupling at 80% power ([Fig. 6](https://arxiv.org/pdf/2612.17262#page=11), [offline](originals/2612.17262.pdf#page=11)). The masked-ending model's 3.95 percentage point bound is for that predictor, sample and context. Neither statistic tells us what an informed historical reader could recover. The earlier or parallel experiments below are not independent replications of this preprint.

**What would change the judgment?** A repeated longer passage with the same preceding and following groups and contrasting clearance would help. First use the roomy examples to predict a specific ending. Then inspect other copies where a drawing approaches, comparing them with equally spaced copies inside continuous writing. A consistently missing or replaced ending only under physical constraint would support shortening. Restoring a particular word would still require an independent reason for its identity. For now the evidence improves where to look for variants and how to count them. It brings us no closer to a translation.

## Readers, selection and prior work

The paper supplied f75r.13, f75v.12 and f26r.7–9. I located f84v.30 through a search of the LSI H rendering for the separate string `keed`. I selected the interior f75v example through the four-outline survey and checked it against the paper's Supplementary Fig. 2, which already includes it. Those page choices were deliberate. Two fresh AI readers per assignment saw the same [definitions](../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../dictionary/10-review/visual/reader-guide/key.png), [comparisons](../dictionary/10-review/visual/reader-guide/variants.png) and ordinary Yale photographs without proposed answers. They recorded each passage separately before comparison. Shared guides, images and model limit independence. No changes were made to the visual book.

| Assignment | Separate observations |
|---|---|
| f75r and f75v upper passage | [A](readers/a.md) · [B](readers/b.md) |
| f75v interior | [A](readers/row-a.md) · [B](readers/row-b.md) |
| f84v | [A](readers/interior-a.md) · [B](readers/interior-b.md) |
| f26r | [A](readers/plant-a.md) · [B](readers/plant-b.md) |

In the existing Bouchard snapshot, [the comparison at line 27](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-12-unites-de-lecture/protocoles/61-sensibilite-et-traits.md#L27) ([offline](../bouchard-overlap/originals/research/2026-12-12-unites-de-lecture/protocoles/61-sensibilite-et-traits.md#L27)) already pairs f75v.12 with f84v.30 and notes GC’s different endings. The two are on the same bifolium. The earlier [study of resumptions](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-renvois-entre-plantes/traversee/RAPPORT.md#L23) ([offline](../bouchard-overlap/originals/research/2026-11-18-renvois-entre-plantes/traversee/RAPPORT.md#L23)) selected drawing gaps in two editions and found other beginnings rendered `sol`. A separate [margin test](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-dam-en-fin-de-ligne/RAPPORT.md#L5) ([offline](../bouchard-overlap/originals/research/2026-11-18-dam-en-fin-de-ligne/RAPPORT.md#L5)) masked a sign after a particular transcribed base. [Study 87](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-13-retour-au-repere/METHODS.md#L5) ([offline](../bouchard-overlap/originals/research/2026-12-13-retour-au-repere/METHODS.md#L5)) explicitly credits Kummervold’s Fig. 6 for prompting a different question about line boundaries.

## Recheck offline

Run these commands from this directory. Python 3.11+, Node and libvips are sufficient. The originals are inputs. The scripts rebuild only the derived tables and unaltered colour windows. The [ledger](sources.tsv) includes the four posts and attachments, the arXiv record, complete article and supplement, transcription archives, supporting charts, Bouchard files and the existing Yale originals. Dates for Yale originals are the archive dates recorded by the project. The image files and PDFs are stored on disk under the project's existing Git ignore rules.

```sh
sha256sum --quiet -c inputs.sha256
python3 check.py
python3 ink.py
sh crops.sh
python3 verify.py
```

[ledger.py](ledger.py) records the source snapshot and is only needed when deliberately refreshing the manifest. The X page returned a shell. The public post records were saved through FxTwitter. The thread discovery snapshot and arXiv abstract retain their original HTML. Site navigation, scripts and profile decorations are unnecessary for the offline viewer. All supporting research figures are local. To browse without a server open [index.html](index.html).
