# A feast cue can lose a name and mislead on the very next day

Erik Drigsdahl dates Copenhagen, Royal Library GkS 79 2° to 1430 from f.8v. Its illustrated *Speculum* contains a Latin Cisiojanus, a verse calendar with a syllable per day. I used his [guide, lines 28–44](originals/gks/gks79.html) ([original](https://www.manuscripts.org.uk/chd.dk/gks/gks79.html)) and [transcription and conversion, ff.3r–3v, lines 52–100](originals/cals/gks79ca2.html) ([original](https://www.manuscripts.org.uk/chd.dk/cals/gks79ca2.html)). The feast names are his interpretations. I did not verify the Copenhagen ink.

**Test.** Whenever a June syllable occurs in May, predict the following syllable from its May successor. Use only within-month successors. Follow [Bouchard’s normalization](../../../bouchard-overlap/originals/research/2026-12-14-calendrier-syllabique/METHODS.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-calendrier-syllabique/METHODS.md)), keeping letters a–z, ignoring case, merging i/j and u/v and discarding marks including asterisks and hyphens. These are all overlapping cases in these adjacent months, chosen after seeing the table.

| June date and cue | May exemplar | Predicted | Actual next day in June |
|---|---|---|---|
| 17 que | 15 | ma | mar |
| 24 jo | 6 io | han | han |
| 25 han | 7 | la | jo |
| 26 jo | 6 io | han | do |
| 29 pe | 31 | no successor | pau |

Only the i/j merger enables the hit. The two June *jo* cells carry the same asterisk yet lead to different continuations. Drigsdahl assigns John the Baptist to the first and John and Paul to the second. The second gives neither full name. Even after the first two syllables match May, the third fails. A reader who knows the date and feast list can supply names that a repeat alone cannot recover.

## Would the witness’s own zodiac pairing help?

[Bouchard’s study 105](../../../bouchard-overlap/originals/research/2026-12-14-calendrier-syllabique/RAPPORT.md) ([original, lines 5–23 and 33–39](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-calendrier-syllabique/RAPPORT.md#L5-L39), [review bou04](../../01-attempts/bouchard/rows.csv)) tested June on Gemini and also considered shifted months across panels. The Copenhagen guide actually pairs Gemini with **May** and Cancer with June. Try May locally with just one repeated pair.

On [f72r2, upper arc](gemini.png) ([Yale TIFF](../../../../images/130_71v_and_72r_1006203.tif), [original](https://collections.library.yale.edu/download/tiff/1006203)), crop x4770–5950, y440–1200, Bouchard’s .9 and .11 near (5140,725) and (5635,940) each show a small round form, tall looped strokes, a low rounded form and a short looped end. The intervening group near (5400,750) extends down in an extra curl. The right group is fainter and tilted. Grant equal values for the flanks without deciding exact sign identity.

In a run of 15 successive dates around the ring, the flanks lie two steps apart or thirteen if the break falls between them. Allow one skipped day and the possible separations become 2, 3, 13 or 14, even reversing direction or wrapping through May 31. May’s only duplicated units are **phi** (1, 11), **e** (10, 22) and **se** (20, 28). Their shorter separations are 10, 12 and 8. Reading the doubtful May 20 as *fe* removes the last pair. **None fits.** Interleaving rings or omitting more dates changes the test.

The [plant cases](../../03-plants/report.md) supply no equivalent day order or independent feast list. A mnemonic could omit names, but it gives us no reading there. For another illustrated sequence, fix traversal and date anchors independently, then predict the location of a second repeated pair before uncovering its labels. A match obtained by moving the start afterward would leave the problem open.

[Source records and gaps](sources.csv)
