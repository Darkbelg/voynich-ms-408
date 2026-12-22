# Do similar lower plant drawings go with similar opening strokes?

17 December 2026 · [Inspect the blind crops](comparison.html) · [Source photographs and exact cuts](sources.md) · [Rules fixed before reading](protocol.md) · [All results](score/summary.csv)

**I would stop using overall root resemblance to predict the opening writing.** On 28 plant pages, the real assignments scored almost exactly in the middle of the alternatives. We can see striking repetitions in the writing. We have no reliable evidence here that the shape of the lower drawing explains them.

## The most instructive case

[Compare the four colour photographs](similar-roots.jpg). The drawings on [f3r](../../images/007_3r_1006080.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006080)) and [f22r](../../images/043_22r_1006116.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006116)) both spread into long outer arms around thin, downward strands. They scored **5/6 for drawing similarity and 2/6 for writing similarity**. The writing reader gave f3r and [f19r](../../images/037_19r_1006110.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006110)) 5/6. Their drawings also scored 4/6. Choosing only that example would make the case for a connection look much stronger.

On the second row, compare f3r around x405–552, y650–724 with f19r around x495–655, y535–603. In both I see a low connecting stroke, small bends, a rounded opening and a raised return. The surrounding strokes differ. Short familiar sequences could recur in many openings. I would keep the visible similarity and leave the number, identity and meaning of the signs open. This illustration was selected after scoring. [Individual drawing judgments](packets/alpha/ratings.csv), lines 97 and 103 · [writing judgments](packets/beta/ratings.csv), lines 57 and 63 · [four-page comparison](score/contrasts.csv), line 13.

## What counted as a match

The [earlier label exercise](../reconstruction/09-pictures/report.md) found no link where both the drawing and its neighbouring inscription had just one possible partner under the primary rule. Even among 123 possible links, only eight had clear codes on both sides. All eight showed the same picture feature. There was no contrast to test. Here each page had a single principal plant. I associated its lower drawing with the opening region of the page, without deciding that any particular word names the plant or describes its root.

I screened [32 candidate rectos](setup/frame.jpg) from the first seven gatherings. Intruding drawings on f2r and f38r removed those leaves and their two sheet mates. I chose the rectangles while seeing both regions. All 28 retained pages share the same **attributed** writing hand in the metadata. That attribution could be wrong. The images came from the archived Yale TIFFs. The Zandbergen–Landini file supplied page metadata only. No transcribed letters, spaces, botanical names or proposed interpretations entered the ratings or scoring. The project has seen these pages before. The blind task was new.

Two fresh AI readers worked separately. One saw only [lower drawings](packets/alpha/), the other only [writing](packets/beta/) in 450 × 250 pixel windows around the opening lines. Each supplied a description and 118 pair ratings, with unrelated codes and independently shuffled card order. Neither reported recognizing a specific page or seeing the other material. I checked the [frozen inputs](before-reading.sha256), complete pair coverage and [sealed votes](readings.sha256) before releasing the key to a third agent who prepared the analysis separately. One reader per channel leaves agreement between different observers of the same drawings or writing unmeasured.

Take two folded sheets from different gatherings. Each gives two pages. There are two ways to pair the pages across sheets. We asked which way the picture scores favoured, then which way the writing scores favoured. We dropped the 14 same-sheet scores in each channel. The other 104 gave 26 comparisons, each using four similarity ratings per channel. A tie means at least one set of ratings gave equal weight to the two pairings. **Ten agreed, eight disagreed and eight tied.** A preferred pairing can still have low scores throughout.

The primary calculation also counted how strongly each reader favoured a pairing, using the ranks of the scores within that reader's panel. We swapped the two writing samples on each sheet in every possible combination. Comparisons involving the same sheet always moved together. Of 16,384 assignments including the original, 8,112 scored higher and eight tied the observed agreement. The one-sided fraction was **8,120/16,384 = 0.496**. It is not a probability that the writing has meaning. Some assignments give identical comparisons by reversing an entire panel. Pages may have been produced in a systematic order, so treating the two writing samples on each sheet as interchangeable is an assumption.

## The most extreme comparisons

- [Strongest agreement in colour](agreement.jpg) · [scores](score/contrasts.csv), line 14. Both sets of ratings favoured pairing f3r with f25r and f6r with f32r. For the drawings the winning two scores were only 2 and 0, compared with two zeros. The f32r drawing reader could not establish how some horizontal strokes joined the upright. The writing scores were 4 and 4 against 2 and 3. This is a relative preference based on one weak visual resemblance.
- [Strongest disagreement in colour](disagreement.jpg) · [scores](score/contrasts.csv), line 9. The drawings favoured f36r with f42r and f37r with f47r. The latter two have a swollen oval with descending strands. The writing favoured f36r with f47r and f37r with f42r. In the last pair, both passages have short consecutive slants followed by a high curving return. That writing pair scored 5/6, compared with 2/6 for f37r with f47r. All four cards in each channel were unflagged. Some high strokes extend beyond the writing crop.

The [source table](sources.md) gives both local photographs and Yale links for every page, with coordinates for each rectangle. The [interactive view](comparison.html) uses the readers' greyscale pixels. Colour views were made from the same rectangles after scoring.

## How much depended on the rules?

Agreement ranges from −1 for exactly opposed preferences to +1 for exactly aligned preferences, with 0 indicating no net alignment. The prespecified checks give no consistent positive result.

| Calculation | Four-page comparisons | Agreement | Fraction at least as high under swaps |
|---|---:|---:|---:|
| Primary ranks | 26 | +0.004 | 0.496 |
| Original 0–6 ratings | 26 | −0.106 | 0.668 |
| Omit panel 1 | 16 | +0.043 | 0.445 |
| Omit panel 2 | 16 | −0.013 | 0.492 |
| Omit panel 3 | 20 | −0.011 | 0.516 |
| Remove sheets with uncertain cards | 15 | −0.083 | 0.590 |
| Adjust for position, density and folio distance | 26 | −0.035 | 0.543 |

[Uncertainty flags](score/flags.csv) cover the writing on f5r and f17r and the drawing on f32r. Matching the same four pages on both sides controls for some page effects. It cannot remove all layout, production order, ink quality or shared drawing habits. The adjusted calculation is descriptive. These comparisons share pages and do not give 26 independent replications.

## What remains open

A medieval description could begin with an unrelated name or an ordinary formula. It could describe uses later or group plants by properties invisible in drawings. A short meaningful inscription within an otherwise different passage could disappear under our broad similarity rating. We did not test a particular historical notation, recover a word, or decide whether the text describes the plant. The sensitivity of these readers to a genuine link in known writing remains uncalibrated.

Bouchard and collaborators have already compared blinded drawings selected from similar transcribed labels ([offline](../bouchard-overlap/originals/research/2026-11-18-deux-legendes-botaniques/RAPPORT.md), [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-deux-legendes-botaniques/RAPPORT.md#L7)), tested a transcribed ending against forked roots ([offline](../bouchard-overlap/originals/research/2026-11-18-racines-fourchues/RAPPORT.md), [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-racines-fourchues/RAPPORT.md#L3)) and distinguished plant pages from bathing pages using transcriptions ([offline](../bouchard-overlap/originals/research/2026-11-18-mots-et-dessins/RAPPORT.md), [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-mots-et-dessins/RAPPORT.md#L7)). We rated photographed strokes inside one section. No direct replication or priority claim follows. The [source notes](sources.md) include prior exposure to some of these same leaves.

**I would reconsider** if a short, identifiable sequence predicted a specific visible feature on fresh pages and distinguished them from similar drawings without that feature. A claim about categories would need the sequence to follow the feature across several different objects, including a new combination, while the rest of each inscription changes. Ordinary descriptive phrases can also do this. Even success would leave the choice between ordinary words and special notation open.

[Scoring instructions and code](score/README.md) · [Preparation](setup/sample.py) · [Card and source key](keys/pages.csv) · [Verification before release](setup/seal.py) · [Rebuild the colour views and interactive file](setup/evidence.py). Run preparation and view scripts from the experiment directory. The seal script intentionally refuses to overwrite the readings record. The analyst replaced matrix multiplication that emitted warnings on synthetic inputs with explicit sums of products before the single manuscript run. That run completed with warnings treated as errors.
