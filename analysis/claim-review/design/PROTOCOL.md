# Claim review of MS 408 · protocol

Written 21 December 2026, before the coordinator opened any MS 408 photograph for this review. The coordinator had read PLANTS.md, HYPOTHESES.md, HANDOFF.md and the earlier vessel, sky and shelf reports, so this is a fresh test of old claims and not a naive reading. The writing in MS 408 stays uninterpreted throughout.

## Claims

Every claim has one row and one ID. Different kinds of claim never share a row.

| Prefix | Claim | Example |
| --- | --- | --- |
| P | This drawing depicts this plant (or genus, or group) | P08-H089, poppy on f44v |
| R | Two drawings depict the same plant | R01, f44v and f6r |
| K | Two drawings share a pictorial source | F212 and f18v |
| V | This object is a container; this object had this function | V38 |
| L | This writing or drawing belongs to this page, panel or object | the trace under F204 |
| S | MS 408 or a drawing in it derives from a named source or tradition | f3r and Cotton f. 23r |
| D | A diagram or bathing scene had this use | the zodiac wheels as a gestation table |
| N | A historical name points to one modern plant | *lunaria* |

"A medieval author gave both drawings the same name" is not testable without reading the text. It is recorded as untestable here and never inferred from P or R.

Each row states the claim, the best alternative, a distinguishing observation, and what would count against each. Rows are locked with a checksum before the image readers start. A test chosen after seeing its result is marked **exploratory**.

## Tests for plants

1. **New structural prediction.** Name a visible feature that the claimed plant requires or strongly predicts and the rival does not, and that PLANTS.md does not already cite for that drawing. If every visible feature was already used to make the identification, say so and mark the row exploratory.
2. **Blind description.** Two readers who are not told the proposed name answer neutral questions about the drawing alone, and save the answers before seeing any comparison picture.
3. **Fresh-picture line-up.** The same readers then rank six plants for each drawing. Each plant is shown by up to three medieval pictures that PLANTS.md does **not** cite. The six are the claimed plant, its strongest named rival and four fillers drawn at random from the other working names. Order is random. Readers are not told which is claimed.
4. **Controls.** Labelled drawings from readable herbals go through the same line-up, with their own book excluded from the options. Their success rate shows what the method can detect. The rate at which *filler* plants win on MS 408 drawings shows how often a wrong name would succeed.

Pictures are chosen by a script from the written catalogue fields with a fixed random seed. Nobody picks them by eye. Related copies (Vienna, Naples and Morgan M.652; the Old English and Pseudo-Apuleius herbals; Florence, Pavia and Bologna) supply at most one picture per plant.

## Verdict rules for plants

- **Ruled out.** Both readers and the coordinator see that a *necessary* feature of the claimed plant is contradicted, and paint, cropping, damage, growth stage and rough drawing have each been checked as explanations.
- **Weakened.** The locked prediction failed for both readers, or both ranked the rival above the claimed plant, but a reasonable explanation remains.
- **Still plausible.** Results are mixed, or the claimed plant and a rival do about equally well.
- **Supported.** The locked prediction succeeded for both readers, the claimed plant ranked first of six for both, and no necessary feature is contradicted. Where no fresh picture exists the line-up cannot be run, so the claim cannot rise above *still plausible* on this evidence.
- **Insufficient evidence.** The part needed for the test is missing, hidden or unreadable, or the readers disagree about what is there.

A verdict of *supported* means the drawing is better explained by this plant than by the alternatives tried. It does not mean the author had that plant in mind.

## Other tests

- **Repeats.** The features that led to the grouping are listed. A different feature is predicted for the second drawing.
- **Counterparts between small and large drawings.** Two readers match in greyscale among look-alikes, with "none" allowed. They must name interior details, not colour or outline.
- **Smaller drawings.** Two readers classify all 238 independently.
- **Vessels.** Two readers record opening, lid, base, supports, straps and connections for all 45 objects and the 22 look-alikes, without being told a proposed function.
- **Shared sources.** Known related books (Florence and Pavia; Vienna and Naples) must score as related, and unrelated books must not, before the same measure is applied to MS 408. Dependent copies count once.
- **Diagrams.** Two readers count people, stars and divisions. Hidden positions give a range. Predictions for each use are written first.
- **Historical passages.** Each passage that decides a claim is checked against the page image with its heading, the entry before and the lines after.

## Independence

Readers are separate AI agents of the same model family. Their agreement shows that an observation is repeatable, not that it is true. They may recognise MS 408 or a famous herbal page. They are asked to report any prior knowledge they notice. After provisional verdicts, separate reviewers try to overturn every *supported* and every *ruled out* verdict.
