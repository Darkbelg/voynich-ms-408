# Which differences in the ink matter?

17 December 2026 · Beinecke MS 408 · [Browse pilot passages](passages.md) · [Source register](pilot.csv) · [Reserved pages](reserve.csv) · [Preparation](prepare.py)

The immediate goal is to find out which descriptions of the writing predict what appears elsewhere. A stroke can recur on its own, be part of a larger form or cross a neighbouring row. Keep those readings distinct. Leave translation, sound values, authorship, schooling and geographic attribution for later.

## Common sample

Twenty continuous passages on 20 distinct Yale scans, with context and a page or panel overview for each. The same passages go to all four investigations. I selected a range of layouts by folio and section, then located the passages on overview images before examining their detail. This is a deliberately varied pilot, not a random sample. It cannot give frequencies for the whole manuscript. The earlier regional survey included the entire volume. Reserved means withheld from this pilot’s rule selection.

| Batch | First | Second | Third | Fourth |
|---|---|---|---|---|
| A | 6v | 67r1 | 78v | 108r |
| B | 21r | 71r | 100v | 114v |
| C | 37v | 68v3 | 83r | 99r |
| D | 52r | 73v | 102v2 | 111v |
| E | 85v2 | 76r | 58v | 116v |

The sample includes plants, circular writing, zodiac panels, figures, a rosette, vessels, dense paragraphs and marginal writing. The marginal hand may belong to a different system. Do not force it into the main inventory.

[Source index](../../index.csv) · [Original scans](../../images/) · [Yale collection](https://collections.library.yale.edu/catalog/2002046) · [Panel coordinates](../../inventory/panels.csv). The CSV records each original file, URL, library, image ID, SHA-256 and local file date. This date comes from file metadata, with no separate HTTP log. Panel coordinates are navigational. No transcription was used to choose the passages.

## Readers and responsibilities

Five leads at High reasoning effort. Up to ten subagents per lead. In each of the first four investigations, two separate Low-effort AI readers per batch work in opposite page orders. That gives two observations per question per passage. These readers share a model. Repeated judgements are not independent physical evidence.

| Directory | Question | Alternative to test |
|---|---|---|
| forms | Which small visible differences recur in comparable surroundings? | A pen or position variant can mimic a distinct form. |
| joins | Where could one written unit end and another begin? | Contact, crossing and pen lifts need not define units. |
| marks | What do elevated, detached and crossing marks attach to? | A neighbouring row, decoration or drawing can create the appearance of an added mark. |
| spacing | Which gaps divide runs consistently? | Local crowding, curvature, an illustration or a line ending can change spacing. |
| validation | Do the proposed rules work on eight reserved pages and known medieval samples? | A simpler explanation may predict just as well. |

Each lead works only in the directory assigned. Readers see neutral image assignments without earlier results, possible language values, transcription keys or the other team's interpretation. Use no EVA, related material or other transcription for selection, analysis or scoring. Preserve independent notes before reconciliation. If a reader recognises material, document it. Do not decide a tie by voting. Keep runs, alternatives and unexamined areas visible.

## Where to look and what to record

Use the unmarked PNGs in [passages](passages/) for detail and the corresponding page JPEGs for orientation. The PNGs contain extra context. In pilot.csv, x0,y0,x1,y1 are the central study bounds in the original TIFF. Subtract crop_x0 and crop_y0 from each corner to locate that area in the PNG. The top left pixel is zero and right and bottom bounds are exclusive. Include the neighbouring writing in view. Mark clipped or obscured examples as such. Follow local arcs in diagrams and preserve uncertain directions. The original TIFF is authoritative. Record every studied location as passage ID, original pixel box, observation, alternative, uncertainty and reader. Distinguish an empty area from an unassessed area.

Each discovery lead saves report.md, sources, reader files, coverage and a dated predictions.md with a checksum. The last file specifies at most two testable rules grounded in continuous stretches of ink, including what counts as an opportunity, a prediction, a rival or baseline, exceptions, failure and abstention. A rule must predict something beyond what its selection already requires. Record no usable prediction if warranted. Preserve that version before validation. Avoid other discoveries until the rules are frozen.

## Independent check and expansion

[Eight additional pages](reserve.csv) come from distinct scans and leaves outside the pilot. Only the validation lead assigns them. Two fresh readers per pair of pages record observations without seeing the predictions. Two other readers repeat the exercise on known medieval writing before the answer key is opened. Record selection and scoring choices before comparing results. Keep medieval reader performance separate from predictions about Voynich ink. Readers can agree and still be mistaken.

Report rule by rule where predictions succeeded, failed or could not be decided, with inspectable locations, disagreement and missing coverage. Preserve cases in which rival rules perform equally well. The next stage is to extend only supported distinctions to the remaining written surfaces in batches and track coverage separately from the earlier regional survey. The pilot alone cannot establish a full alphabet or a manuscript-wide transcription.
