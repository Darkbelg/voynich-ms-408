# Where does the curve land?

17 December 2026 · [Look at the six passages and twelve details](compare.html) · [Sampling rule](design.md) · [Initial lead notes](lead.md)

**The short curve has a preferred place over a pair of low curved feet. Its contact with their connecting line varies.** That distinction held up better than an exact landing point, an obligatory join or a rule about the size of the blank beside it. My strongest evidence comes from comparing different amounts of space on one page, then looking for the converse on another page. The scans show the resulting ink. They cannot tell us whether the writer lifted the pen.

## The two directions of the comparison

**Change the gap, keep the position.** On [f96r](windows/E.png) the first two lines contain pairs of similar width. In line 1 the previous stroke crowds the pair. In line 2 the gap is wider than the pair. The upper curves remain within a few pixels of the middle by eye. A visible gap separates the second curve from its support. The first fades near the bar.

| Line | Low span, x | Centre of upper curve, x | Left gap, lead | Left gap, spacing reader | Corresponding passage in both editions |
|---|---|---|---|---|---|
| f96r.1 | 545–591 | ~568 | 9 px | 7 px | `ckheos.olsheeosol` |
| f96r.2 | 372–418 | ~397 | 57 px | 53 px | `oteeor.sheol` |

Thus the same visible arrangement occurs inside a transcribed group and after an apparent space. Nothing requires the two passages to be the same word. On [f76r](windows/D.png), seven short curves also remain over their spans with left gaps of about 10–43 px. Their upper parts often lean right. The two examples with 43 px before them differ by about ten pixels in their horizontal offsets. There is no single precise anchor in this small comparison.

**Keep the gap, change the mark.** On [f106r](windows/F.png) the spacing reader measured about 49 px on the left of both a plain pair near (1343,300) on .2 and a pair with a dark narrow upright near (1295,431) on .4. On f76r.8 there are about 43 and 44 px respectively before the pair with a short stroke at x898 and the one at x1067 crossed by a long descending tail. Trace that tail back to the row above. Neither width alone nor a connection to ink above reliably identifies a marked pair.

The spacing reader also found more open space on the left than the right for many plain pairs. This could partly reflect where pairs tend to occur in a longer run. On f16r near x720 there are about 79 px between row centres. At f76r near x1300 the first two row centres are about 60 px apart. Raised curves occur in both settings and on top rows with room to spare. We have no matched test isolating vertical room from differences in scale, writing or neighbouring forms.

## What changes under close inspection

Coordinates throughout are PNG pixels from the top left. Add 300 to x to locate the same ink in the [original scans](../../images). A visual row is not always an IVTFF line number. On f76r the six text rows correspond to .1, .2, .3, .5, .6 and .8 because the files include separate labels.

| Passage | Reading and strongest competing explanation |
|---|---|
| [f6r.1–2](windows/A.png) | A high narrow arch above the pair at x361 contrasts with the plain pair around x511 on .1. On .2 a small dark arc near (688,456) stands over a single wedge. A faint continuation could make it part of the wedge's own return. |
| [f16r.1–2](windows/B.png) | On .2 the hook reaches the left part of the link near (704,601). Its neighbour turns down into one foot at x788. On .1 the broken sweep above the slants near x800 can be followed towards the last slant on the right. I would leave open whether the faint fragments are continuous. I see no secure second arch there. |
| [f46r.2–3](windows/C.png) | Readers A, B and C all see light between the dark mark near (1122,458) and its bar. The neighbouring hook near x1222 comes much closer. On .3 the curve near x970 reaches the left cup, while the link to the next cup is hard to follow. |
| [f76r.3, .6 and .8](windows/D.png) | On .3 A, B and C see a gap below the pointed arch. The stroke analyst sees a fine join at (922,433). I leave it uncertain. The dark stroke at (1350,556) on .6 is a much clearer join. On .8 a narrow mark beside a descending diagonal at x898 can be separated from it. The next pair at x1067 shows how the line above can imitate a join. |
| [f96r.4](windows/E.png) | The upright meets a short shelf near (865,576). B sees a faint link across two feet. C and the skeptic allow a single foot because the line breaks before the next dark curve. This is the best challenge here to requiring an unbroken bridge. The blue patch higher up the page obscures other strokes. |
| [f106r.2, .4 and .7](windows/F.png) | A closed loop at x671, a dark narrow upright at x1295 and a thin angled stroke at x857 occupy similar places. The first pair crowds a tall stem. The last lies beside a falling stroke. These differences in shape survive even if all three are grouped together by position. |

I would record the base, the upper shape, the lowest visible tip, any gap and any neighbouring stroke separately. A conventional way of drawing a combined sign and a separately added modifier could both produce this evidence. Fading could account for some apparently separate tips. A linguistic distinction between joined and detached versions remains unproved.

## Only after the visual readings

The [verbatim extracts and comparison](context/transcriptions.md) preserve spaces, alternatives and comments. On f46r.2 ZL has `sh[{ck}:ek].sheet` where IT has `sheksheet`. Both retain the two raised forms despite different divisions. At f106r.4 the readings are `sholfchdy` and `shol.fchdy`. The comment in f16r.2 `otey<!corr?>` concerns an earlier group than the clear hook. There are no apostrophes in these six excerpted text payloads. The two transcriptions describe the same ink.

The [IVTFF hand field](https://voynich.nu/extra/sp_transcr.html) assigns A, B and E to Davis hand 1, C and D to hand 2, and F to hand 3. These are inherited attributions. The six windows supply examples across three assigned hands with unequal coverage. The older Currier classification is a different field.

The ordinary plumed and plain forms are familiar. [Petersen](https://voynichportal.com/2016/02/03/on-the-bench/) already describes variable caps and broken connectors. The [prior-work review](context/prior.md) covers Bouchard's measurements of room above the writing, tall strokes, connectors and returns, including earlier use of these folios. The [small arch above the opening before slants](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-petit-arc/RAPPORT.md) on f2r.10 and f49r.15 remains a separate comparison with the unmarked f19v.4 in the [earlier viewer](<../../Ink in MS 408.html>). No clear additional arch over a slant run in the new sample compels us to combine the two phenomena. No priority claim or interpretation of `aiin` follows.

The [historical review](context/palaeography.md) gives a useful warning. In a [1419 survey, lines 6–9](https://cdn.nationalarchives.gov.uk/documents/latin-palaeography-activities-and-documents.pdf#page=50), the same price abbreviation appears with different degrees of apparent contact between raised strokes. This illustrates a possibility in known writing. It supplies no expansion for MS 408.

## Scope and reproducibility

The [six rectangles](extract.py) were fixed before this round's inspection. The lead knew earlier work. Seven agents saw anonymous crops and neutral visual assignments without prior readings. The three context reviews proceeded separately. The lead opened those reports after the visual notes were recorded. The fixed rectangle gives only two eligible rows on B and parts of seven on F. Illustrations, line tilt, coloured areas and edge cases prevent an equal comparison. Agreement among AI readers does not substitute for independent human readings.

The twelve details in the viewer and the [measurements](measurements.csv) were chosen after looking. I used D for its many rows and E for the striking contrast. The [measurement script](measure.py) uses hand-estimated bounds and upper centres. It measures the preceding blank in a narrow strip at body height. At least two pixels in a column must be darker than the chosen green-channel threshold, and the preceding ink must occupy two adjacent columns. Thresholds 120, 140 and 160 give 10/9/8 versus 57/57/56 px on E. The spacing reader used a different strip, local thresholds and visual judgment. The mismatch by a few pixels does not change the direction. No inference about frequency, independence from spacing or the number of characters is warranted.

For a stronger test, have readers identify all low pairs and single feet with the upper area hidden, including doubtful links. Reveal the upper area to a separate reader and compare positions with equal attention to plain and marked forms. This would test how often seeing the mark first makes a reader supply a second foot.

## Execution record

Ten separate starts, ten completions, zero failed roles. The live agent list showed all ten running concurrently alongside the lead. That establishes overlapping runs, not simultaneous computation on ten processors. Each role ended with a saved report.

| Role | Result |
|---|---|
| [Visual reader A](readers/a.md) | Completed · mapped forms and compared apparent joins |
| [Visual reader B](readers/b.md) | Completed · independently recorded placements and gaps |
| [Visual reader C](readers/c.md) | Completed · plain examples and competing divisions |
| [Stroke analyst](readers/stroke.md) | Completed · followed slants, tips and returns |
| [Spacing analyst](readers/spacing.md) | Completed · both side gaps and adjacent lines |
| [Image reviewer](readers/interference.md) | Completed · paint, tails and possible interference |
| [Medieval palaeographer](context/palaeography.md) | Completed · dated analogies and their limits |
| [Transcription reviewer](context/transcriptions.md) | Completed · ZL and IT excerpts and differences |
| [Prior-work reviewer](context/prior.md) | Completed · Bouchard revision 816e49d and publications |
| [Independent skeptic](readers/skeptic.md) | Completed · exceptions and selection bias |
