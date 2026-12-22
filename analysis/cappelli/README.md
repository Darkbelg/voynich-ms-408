# Cappelli's abbreviation dictionary compared with the signs of MS 408

**Question.** Mary D'Imperio (1978) set Voynich signs beside Latin abbreviations from Adriano Cappelli's *Lexicon Abbreviaturarum*. Does the comparison hold when it is repeated against the photographs, and does it tell us what any sign stands for?

**Short answer.** One sign matches firmly: the loop with a long tail to the lower left (our working group G75) has the form of the medieval "9" sign. All eleven readers graded it close. Its mirror image found no match with ten of them; the eleventh graded it close to a different Latin mark, a looped final stroke. The Latin values of that sign do not fit the book. G75 ends 41% of all words. Latin *-us* ends 7%, and even every Latin word ending in s is at most 22%. The 2-shaped sign (G63) also did better than its mirror image, and its Latin value *-ur* fails the same test (18% of words against 1%). Other signs share forms with Latin letters and with 14th–15th-century numerals, on thinner evidence. The comparison gives no sign a value.

**What this changes for reading the manuscript.** Nothing can be read that could not be read before. The result removes one tempting route: assigning Cappelli's values to lookalike signs. It leaves one small practical gain: the back-swept stroke (G9) marks a word end wherever it stands, which settles 171 word ends the dictionary now records as doubtful gaps.

## Sources

| What | Local copy | Original |
|---|---|---|
| Cappelli, *Lexicon Abbreviaturarum*, 3rd ed., Milan, Hoepli, 1929 | [PDF](originals/lexiconabbreviat29capp.pdf), [page images](originals/lexiconabbreviat29capp_jp2.zip) | [Internet Archive](https://archive.org/details/lexiconabbreviat29capp) |
| D'Imperio, *The Voynich Manuscript: An Elegant Enigma*, 1978, Figure 17 and §4.1.2 | [PDF p. 97](../decipherment-review/01-attempts/early/dimperio.pdf#page=97), [PDF p. 29](../decipherment-review/01-attempts/early/dimperio.pdf#page=29), [crop of the figure](work/dimperio-figure17.png) | [govinfo.gov](https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-gpo58694/pdf/GOVPUB-D-PURL-gpo58694.pdf#page=97) |

Checksums, retrieval dates and notes are in [sources.csv](sources.csv). D'Imperio used the 1949 printing of Cappelli; only the 1929 edition is openly available, and differences between the printings were not checked. Links to the Cappelli PDF below open the PDF page; the printed page number is given in the text (printed p. XXIV is PDF page 28; dictionary printed page = PDF page − 94).

## What was compared

**Our signs.** Nineteen working sign groups from the [visual dictionary](../dictionary/10-review/visual/README.md) ([picture key](../dictionary/10-review/visual/reader-guide/key.png)), six photographs each from six different pages, cut from the ordinary Yale colour scans: [sheet 1](work/voynich/signs-1.png), [2](work/voynich/signs-2.png), [3](work/voynich/signs-3.png), [4](work/voynich/signs-4.png), [5](work/voynich/signs-5.png), [6](work/voynich/signs-6.png). Five extra rows are mirror images of real rows (G75, G54, G63, G1, G64), labelled X1 to X5 and shuffled in. Scan and pixel coordinates of every photograph are in [work/key/locations.tsv](work/key/locations.tsv); the sheets are built by [work/build_sheets.py](work/build_sheets.py).

**Cappelli's pages.** The whole introduction on medieval abbreviation (printed pp. XI–LV), the dictionary section for entries beginning with the "9" sign and the two pages before it (pp. 66–74), the conventional signs (pp. 405–412), the Roman and Arabic numerals (pp. 413–429) and seven plates (I–VI and VIII). Not read: the rest of the dictionary (about 395 pages of ordinary entries, pp. 1–65 and 75–404), the epigraphic abbreviations from p. 429, and plates VII and IX.

**Readers.** Nine independent readers (Claude Fable 5.2), each given only the sheets and a set of 15 to 17 Cappelli pages, with no sign names, no transcription and no earlier comparison. Each graded resemblances as close (same strokes, same arrangement), partial (one stroke added, missing or moved) or weak. Mirrored or turned forms did not count. Four page sets were read twice by separate readers; the numerals and plates were read once. Records: [R1a](readers/R1a.md), [R1b](readers/R1b.md) (pp. XI–XXV); [R2a](readers/R2a.md), [R2b](readers/R2b.md) (pp. XXVI–XL); [R3a](readers/R3a.md), [R3b](readers/R3b.md) (pp. XLI–LV); [R4a](readers/R4a.md), [R4b](readers/R4b.md) (pp. 66–74, 405–412); [R5](readers/R5.md) (numerals and plates). A tenth reader checked D'Imperio's chart entry by entry: [F17](readers/F17.md).

**Second pass.** Two further blind readers (Claude Opus 5.5 at its highest effort setting) read a selection of the same pages under the same instructions: [O1](readers/O1.md) (27 half-pages of the introduction) and [O2](readers/O2.md) (28 half-pages of the dictionary, conventional signs and Arabic numerals). Their grades are reported in their own column below.

**Review.** The conclusions were then attacked by a separate reviewer (Claude Opus 5.5 at its highest effort setting), who recomputed every count and opened the cited pages: [review/refute-opus-xhigh.md](review/refute-opus-xhigh.md). This report is the version revised after that review.

**Limits of the design.**

- The sign groups come from our own dictionary, which is still under review. A group that merges two signs, or splits one, would blur its row.
- The mirror rows were not a blind control. Their labels began with X, at least two readers said they recognised them as mirror images, and because mirrored likenesses did not count, a recognised mirror could not be paired with the form its source row had matched. The control shows which shapes have a handedness that matters. It does not measure how often a random shape finds a match.
- Each "of 9" count below pools readers who saw different pages. The numeral pages were read by one first-pass reader (R5); O2 read only pp. 422–423 of them, so the pairings with the forms of 4 on p. 425 rest on R5 alone.
- Word breaks used in the position counts come from the same dictionary. The line-end counts do not depend on them.

## What D'Imperio's chart claims, and whether Cappelli supports it

D'Imperio claims resemblance only. She calls the chart "a selection of Latin abbreviations extracted from Cappelli (1949) and some Voynich symbols that resemble them in my opinion", credits Petersen and Feely with the earlier work, and warns that a symbol looking like a numeral "need not imply that it actually stands for that number" ([§4.1.2, PDF p. 29](../decipherment-review/01-attempts/early/dimperio.pdf#page=29)).

Of the 44 Latin forms in her chart, checked against the 1929 page images ([F17](readers/F17.md)):

- 23 are in Cappelli with her meaning, and one more in part.
- 4 exist only as the first letters of a worked example (*termi*-num, *cerc*-ar, *circ*-ulo twice).
- 11 have a different form or a different meaning in Cappelli.
- 3 were not found ("cor" and both "-nd, -nt" forms).
- 2 ("cuius") match in meaning but only loosely in form.

Two glosses look like copying slips: "-etam" for *etiam* and "-mbrus" for *…ris* as in *decembris*. Most of her forms come from the undated rules in the introduction; the dated ones run from the 8th to the 15th century and from several scripts.

She and Tiltman also noted a likeness between the tall looped signs and the first line of Cappelli's plate IV ([PDF p. 71](originals/lexiconabbreviat29capp.pdf#page=71)). The plate is a charter of 1172 whose first and last lines have every tall stroke drawn as a doubled upright with a looped knot at the top. That is a decorative habit, not an abbreviation. Our reader graded it partial for one tall looped group (G6) and weak for three others.

## What the blind readers found

Best grade per reader for each row, with pairings to plain drawn letters kept apart from pairings to abbreviation marks, conventional signs and numerals: [work/reader-grades.tsv](work/reader-grades.tsv). Every pairing with its page: [work/reader-pairings.tsv](work/reader-pairings.tsv).

| Row | Nearest Cappelli form (not a plain letter) | First pass: close / partial or better, of 9 | Second pass, of 2 | Mirror row, first pass | Mirror row, second pass |
|---|---|---|---|---|---|
| G75 | The "9" sign: *con, com, cum, cun* on the line (p. XXIV, [PDF p. 28](originals/lexiconabbreviat29capp.pdf#page=28); p. 68, [PDF p. 162](originals/lexiconabbreviat29capp.pdf#page=162)); also numerals 9 and 5 of the 15th century (pp. 423 and 428; R5 and O2) | 9 / 9 | 2 / 2 | X1: 0 / 0 | 1 / 1 |
| G63 | The 2-shaped sign: raised *ur, tur* (p. XXIV, [PDF p. 28](originals/lexiconabbreviat29capp.pdf#page=28)), standalone *et* (p. 408, [PDF p. 502](originals/lexiconabbreviat29capp.pdf#page=502)), numeral 2 | 2 / 9 | 0 / 2 | X3: 0 / 4 | 0 / 1 |
| G1 | Numeral 4 of the 15th century (p. 425, [PDF p. 519](originals/lexiconabbreviat29capp.pdf#page=519)); *solidi* (p. 411, [PDF p. 505](originals/lexiconabbreviat29capp.pdf#page=505)); q with a bar, *qui* (p. XXX, [PDF p. 34](originals/lexiconabbreviat29capp.pdf#page=34)) | 3 / 6 | 1 / 2 | X4: 1 / 9 | 0 / 2 |
| G54 | Looped numeral 4 of the 14th–15th century (p. 425, [PDF p. 519](originals/lexiconabbreviat29capp.pdf#page=519)); the *rum* sign | 1 / 7 | 0 / 1 | X2: 1 / 4 | 0 / 1 |
| G64 | Two stacked loops: numeral 8 (p. 427, [PDF p. 521](originals/lexiconabbreviat29capp.pdf#page=521)), *et caetera* | 3 / 7 | 2 / 2 | X5: 2 / 7 | 2 / 2 |
| G9 | Last stroke of a final m carried up and back: *conditionem* (p. 73, [PDF p. 167](originals/lexiconabbreviat29capp.pdf#page=167)); the raised ending *…tum, mum* (p. XLVII, [PDF p. 51](originals/lexiconabbreviat29capp.pdf#page=51)) | 2 / 6 | 1 / 2 | none | none |
| G5 | Only its raised hook: the hook over c for *car, cer, cre, cir* (p. XXXV, [PDF p. 39](originals/lexiconabbreviat29capp.pdf#page=39)) | 0 / 6 | 0 / 2 | none | none |
| G3, G4, G6, G7 (tall looped signs) | Nothing close. Partial likenesses to barred double stems (*propter*, *digestum*), to barred looped stems (*esse*), and to the plate IV ascenders | 0 / 0 to 4 | 0 / 0 to 2 | none | none |
| G10, G13, G799, G2 | Nothing close | 0 / 1 to 4 | G799: 1 / 2; others 0 / 0 to 1 | none | none |

Two figures show the strongest pairings: [G75 and the "9" sign](figures/g75-and-the-9-sign.png), and [G1, G54 and the numeral 4](figures/g1-g54-and-the-numeral-4.png).

**G75.** The match is in the strokes and their arrangement. G75's tail is longer and bows further than Cappelli's printed examples.

**The mirror of G75.** Ten readers paired the mirror row with no mark or numeral above weak (one graded it partial against an ordinary drawn letter, the tall first letter of *sempiternum*, p. XLVII). The eleventh, O2, graded it close to the looped stroke that ends *certis* (printed p. 66, [PDF p. 160](originals/lexiconabbreviat29capp.pdf#page=160)) and *conditione* (p. 72): a loop at letter height whose tail drops below the line and sweeps right ([crop](readers/O2-work/j_x1chk.png)). I looked at the crop and the likeness is fair. The two first-pass readers of that page had set the same stroke beside G799 instead. So even the mirror image of the "9" has a counterpart among Latin final strokes. G75's match is still the firmer one: it is unanimous, and it is with one of the commonest signs in the book and not with one stroke in two entries.

**Other second-pass differences.** O2 graded G9 close to the reversed-c form of the *con* sign (p. 68) and G799 close to a 16th-century sign for *soldi* (p. 411), where first-pass readers gave partial at best. Neither Opus reader graded G63 above partial.

**Plain letters.** G87 (ring), G57 (bowl closed by a stroke), G296 (open curve), G8 (short slanted stroke) and G2 (two curves under a bar) were graded close or partial to ordinary drawn letters by most readers. These shapes occur in any Latin hand and say nothing about meaning.

**What the mirror rows show.**

- G75 beat its mirror image with ten of eleven readers, and G63 did better than its mirror in the first pass (2 close and 9 partial against 0 and 4). Their handedness is that of the Latin signs.
- The mirror of G75 still found a close match with one reader. A dictionary of several hundred drawn signs offers a counterpart for most simple shapes, in either handedness.
- For G1 the result is mixed. The one reader who saw the page of 4 forms graded G1 close to three of them and paired its mirror with no numeral. Across the abbreviation pages the mirror did as well as G1, because a loop on a stem matches p as readily as q.
- For G54 the same reader graded both the row and its mirror close to different forms of 4.
- G64 is nearly symmetric, so its mirror row tests nothing.

**Where paired readers disagreed.** The second reader of a page set often graded one step apart from the first (G63 and G9 were close for R3b and R4b, partial for R3a and R4a; mirrored G1 was close to *omnis* for R1a, partial for R1b). No pair disagreed about G75. No reader found a close match for the tall looped signs.

## Does a sign behave like its Latin lookalike?

Cappelli states where each mark stood. That gives predictions to check against where the signs stand in the book. Counts are from the 34,453 comparable runs (word candidates) of the visual dictionary: [work/positions.tsv](work/positions.tsv), [work/neighbours.tsv](work/neighbours.tsv), [work/predictions.txt](work/predictions.txt), [work/line_edges.tsv](work/line_edges.tsv). Two Latin baselines were used:

- Apuleius, 53,336 words, classical prose ([local copy](../bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt)).
- The Latin lines of Green's edition of the *Trotula*, about 14,000 words of medieval medical Latin, pulled out by a rough filter ([project extract](../reproductive-tests/05-recipes/derived/green.txt); the filter and its output are [review/latin.py](review/latin.py) and [review/latin.out](review/latin.out)).

Neither is an abbreviated manuscript text; they show how often the endings occur in the language.

**G75 and the "9" sign.** Cappelli (p. XXV, [PDF p. 29](originals/lexiconabbreviat29capp.pdf#page=29)): the *con* sign was "always used on the line with the other letters of the word, never above the line", in his examples mostly at the start of a word. The similar sign for *us, os, is, s* was "placed almost always above the line and at the end of the word"; sometimes it was written on the line (p. XXIX, [PDF p. 33](originals/lexiconabbreviat29capp.pdf#page=33); example *tribus*, p. XXXIX).

| | G75 in the book | Apuleius | *Trotula* Latin |
|---|---|---|---|
| Closes a word | 40.1% of runs, plus 0.5% standing alone | *-us* 7.3%; *-us, -os, -is* 16.2%; every final s 21.7% | *-us* 3.8%; every final s 11.6% |
| Most common final letter of any kind | | s, 21.7% | t, 16.3% |
| Opens a word | 4.2% of runs, plus 0.5% standing alone | *con-/com-* 2.6%, *cum* 0.5% | *con-/com-* 1.4%, *cum* 2.2% |
| Last sign on a line | 40.8% of line ends whose last sign is legible (11.2% of all legible signs) | | |

G75 is drawn full size on the line in both places.

- **Word end.** No value Cappelli gives for the sign comes near 41%. His widest gloss, every word ending in s, reaches 22% in Apuleius and 12% in the medical text. No single final letter in either text reaches 22%. The result holds when only runs with clear gaps on both sides are counted (42%) and at line ends, which need no word breaks.
- **Word start.** G75's rate is of the same order as *con, com, cum*. That agreement is weak: an opening G75 is followed by one sign (G3) in 68% of cases, and Latin *con-/com-* is followed by many different letters (the two commonest cover 39%).

**Judgment: the shape is the Latin "9"; its use at word end is not any Latin use Cappelli records.**

**G63 and the 2-shaped sign.** Cappelli has the raised mark at word end for *ur, tur*, the same shape on the line as a letter after o (*concordantiis*, printed p. 71, [PDF p. 165](originals/lexiconabbreviat29capp.pdf#page=165)), and standalone for *et*. G63 closes 17.9% of runs. Latin words ending in *-ur* are 1.1%. So the abbreviation value fails as it does for G75. G63 follows a ring or a bowl-and-stroke sign in 65% of its 8,623 occurrences, which is how the 2-shaped r of Latin book hands behaves after round letters. But G54 and G799, which look different, follow the same two signs in 82% and 80% of cases, so that company does not single out G63.

**G9 and the back-swept final stroke.** In Cappelli's facsimile of *conditionem* the last minim of the final m is carried up and back over the word. G9 has that shape and that place:

- G9 closes the run in 99% of its 477 occurrences and follows a short slanted stroke (G8) in 96%.
- G8 closes a run in only 23 of 2,594 occurrences. The reviewer opened all 23 on the scans and found no clear back-sweep in any; 19 of them are a single slant after the bowl-and-stroke sign, which is where G63 endings occur and not where G9 occurs.
- Of the 470 runs ending in G9, 225 are followed by a clear gap inside the line, 74 by a line end and 171 by a doubtful gap.

So the stroke with the back-sweep marks a word end, and it does so inside lines as well as at line ends. The counts cannot tell whether G9 is the final form of the plain slant or a separate final sign written after slants. Slant-group sizes lean slightly towards a separate sign: groups ending in G9 hold as many plain slants as groups ending in G63 ([review/slants.out](review/slants.out)). G13 is defined in the dictionary as an arch, slants and the same return, so its 98% word-final rate is the same observation again. Runs ending in G9 or G13 are 15.7% of all runs; Latin words ending in m are 18.5% (Apuleius) and 14.5% (*Trotula*). That agreement is suggestive, but the same flourish closed final n, final i and purely decorative strokes in medieval hands, so it fixes a writing habit and not a letter. D'Imperio's chart already set these forms beside *-um* and *-tum*.

**G1 and the 4-like forms.** G1 opens the run in 99.4% of 4,999 occurrences and is followed by the ring in 97.5%; in the photographs its bar runs into the ring. A numeral would not stand only at the front of words before one fixed sign. Latin q is always followed by u, which is the same kind of pairing, but *qu-* opens 4.1% of Latin words and G1 opens 14.4% of runs.

**Is there a spelled-out counterpart?** In an abbreviated Latin text a mark alternates with its expansion: the same word is written both ways. Stems that take a final G75 also take every other common ending, and no longer ending stands out as its partner ([work/predictions.txt](work/predictions.txt), last block). That test found no expansion.

## Judgment

**What the ink shows.** One sign has the form of the Latin "9" abbreviation, written on the line. The 2-shaped sign resembles the Latin 2-shaped mark more than its mirror image does, though only two of eleven readers graded it close. Others share forms with Latin letters, with a final back-swept stroke and with 14th–15th-century numerals 4 and 8; the pairings with 4 rest on one reader. The tall looped signs have no close counterpart among the abbreviation marks read.

**What Cappelli prints.** Values and positions for those marks. For the two signs whose shape match is firm, the word-end values are contradicted by the counts.

**What I infer.** The writer knew the shapes of a late-medieval Latin hand and its numerals. The text is not Latin written with Cappelli's abbreviations at their Latin values. This agrees with D'Imperio's own caution and with the project's earlier verdict on Gibbs's 2017 claim ([attempt rom01](../decipherment-review/01-attempts/attempts.csv)).

**Strongest competing reading.** G75 at word end could be a general mark for "ending omitted", covering many Latin endings at once. Counts of endings cannot refute that, because any rate is possible for a mark with no fixed value. What speaks against it is that no spelled-out ending alternates with G75 on the same stems, and that none of the general truncation signs Cappelli shows (p. XII) is the "9" shape.

**Best counterexample to my own reading.** G75's rate at the start of words is about what *con, com, cum* would give. If that is more than coincidence, the sign has two jobs, as "9" did in Latin. The narrow range of signs after an opening G75 makes coincidence the likelier explanation.

**What would change my mind.** A passage where the same run is written once with G75 and once with a longer spelled-out ending, repeated across pages; or an abbreviated medieval text, in any language, where the "9" sign closes about 40% of words.

**What can be done with this.** Mark the 171 doubtful gaps after G9 as word ends and see whether the runs on either side then match words attested elsewhere in the book. That is a check on word division, which every later statistic depends on.

## Earlier work

- Theodore Petersen and Joseph Feely compared the signs with Latin abbreviations before D'Imperio; she credits both, and John Tiltman for the plate IV likeness.
- D'Imperio's Figure 16 ([PDF p. 96](../decipherment-review/01-attempts/early/dimperio.pdf#page=96)) covers the numeral lookalikes 4, 8 and 9, drawing on Hill (1915) and not on Cappelli; our numeral pairings repeat hers from the photographs.
- Nicholas Gibbs (2017) read the text as Latin recipe abbreviations using Cappelli; the project's review found it unsupported ([attempts.csv](../decipherment-review/01-attempts/attempts.csv), rom01 and rom02).
- The earlier note in [foldout-corner/venetian/history](../foldout-corner/venetian/history/README.md) used D'Imperio's Figure 17 for one inscription.
- The observations that the 4-like sign is nearly always followed by the ring, and that the loop-and-tail sign is mostly word-final, are long-standing in transcription-based studies. Here they are counted from the project's own image-based dictionary.

## Files

- [sources.csv](sources.csv): provenance and checksums.
- [originals/](originals/): Cappelli 1929 as downloaded.
- [work/tiles/](work/tiles/): half-page images given to readers, named by PDF page.
- [work/voynich/](work/voynich/): the six sign sheets. [work/key/](work/key/): where each photograph comes from, and which rows are mirrored.
- [readers/](readers/): each reader's record and working crops (R = first pass, O = second pass, F17 = check of D'Imperio's chart).
- [review/](review/): the reviewer's findings, scripts and crops.
- [work/](work/): scripts and tables (`build_sheets.py`, `positions.py`, `line_edges.py`, `predictions.py`, `predictions2.py`, `tally_readers.py`, `build_figures.py`).
