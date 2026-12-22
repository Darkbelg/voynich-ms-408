# How we tested the proposed readings

[Findings](README.md) · [Photographs](index.html) · [All source records](sources.tsv) · [Earlier tests of similar ideas](prior.md)

## What would count as reading something?

A proposed name or function should let us predict **which illustrated setting goes with a passage that was left out of the search**. A term for an outlet and a term for a pool should make different predictions. A term for a star and a formula used to start a short caption should also differ. A single repeated inscription on one leaf cannot resolve such alternatives.

The [rules](design/rules.md) required a candidate to occur in appropriate settings on at least three new physical leaves, exceed its controls, withstand stricter boundaries and different observers, and survive attempts to find competing referents. The one-sided screening threshold was tightened to 0.05/14 or less in the [astronomical supplement](design/extra.md). This is a conservative screening choice. No planned contrast came close on agreed reserved examples. There was no occasion to promote a result on the basis of an uncorrected probability. Repeats on one leaf do not multiply the number of independent leaves. Several comparisons had too few observations to decide even a fairly strong hypothesis.

All scans here had been transcribed previously. “Reserved” means excluded from the automated development search for this study. Readers mapped drawings in advance in both sets. The links between the reserved maps and the writing were tested after fixing the choices. Earlier work could have influenced the categories or even the existing segmentation. [Prior work](prior.md) lists especially exposed examples, including f99v. Checksums record which files went together. They cannot establish that a passage was unknown to everyone. Findings made during later searches of the book must go into development for future work.

## Separate pictures and writing

The ordinary Yale colour photographs were already stored locally. [Sources](sources.tsv) gives each original TIFF path relative to this folder, the Yale download address, institution, retrieval and checking dates and SHA-256. It covers the 204 scans in the existing [index of runs](../dictionary/10-review/visual/symbols/words.tsv). The [gallery](index.html) displays local colour plates. Each of its 85 views has links to the book, original TIFF and Yale. [Coordinates](results/views.tsv) give the original pixel boxes, angles, run and ink numbers. In botanical views the upper picture is centred on the drawing using the mean of the two readers’ coordinates. The lower strip enlarges writing on the same scan, which may be far from that plant detail.

Fresh readers worked independently from the photographs, without the transcriptions, outcomes, earlier theories or each other's results. Their [separate records](readers/) include disagreements. These are independent assignments to instances of the same model using the same photographs. Shared errors remain possible. Two readers per section covered both sets. For plants three different pairs covered scans 4–40, 41–77 and 78–113. Read the actual prompts for [plants](design/botany.txt), [figures](design/figures.txt), [sky](design/sky.txt) and [pharmacy](design/pharma.txt). The reader prompts specified what to look for, so shared category choices could still drive a result.

| Domain | Development scans | Reserved scans | Primary unit |
|---|---|---|---|
| Botanical | Odd folio numbers among 4–113, 56 scans | Even folio numbers, 54 scans | One side of a leaf per eligible feature |
| Anatomical | 135–142 | 143–154 | Agreed isolated inscription |
| Astronomical | 121–124 and 126 | 129–132 | Agreed inscription and text on its scan |
| Pharmaceutical | 175–176 | 161–166 and 178–182 | Top of a vessel or neck of a root |

These are scan numbers. Keep the two faces of a leaf together. The [initial allocation](design/split.md) was broader for the sky. The [decision rules](design/rules.md) narrowed the test to lone stars against figures with stars. Readers also mapped 127–128 and 133–134. Those four scans were excluded from the main comparison, including the earlier f73 examples. Scans 131 and 132 are parts of f72v and scan 130 spans f71v and f72r. Scan 177 was a buffer in the pharmacy comparison. The count of distinct leaves is a conservative count of scans with nonoverlapping folio numbers, choosing single-leaf scans first. It does not establish independence between texts on different leaves.

## Read the visual book as it stands

[display.cjs](display.cjs) uses the [viewer's own routines](../parallel/viewer.js) and its default parts view. This applies local corrections and combinations of overlapping boxes before extracting positions. It leaves out set-aside marks, foliation and marks without a registered run. Where recorded, G13 displays as an arch G57, separate slants G8 and a return G9. A raised return uses the book's special handling. The search compares the main G groups, pooling G9a and G9b with G9, and G63a with G63. Suffixes remain in the output where present. The printed shapes are keys to drawings. In particular ★ does not identify a star in the manuscript.

[study.py](study.py) drops runs with feature or span flags, those with a displayed feature, segments numbered 900 or higher and records no longer represented in the projected book. Of 41,196 indexed runs, 39,205 on 203 scans entered the broader comparison. Scan 206 has only excluded segments. This is coverage of the eligible index, with no assertion that the whole manuscript has been segmented correctly. A question or tentative site becomes an unknown in the search. No match passes through an unknown. A known stretch on either side may still qualify. Marks entirely set aside by the book are absent from this projection. An indexed gap can be clear, possible or a segment edge. A strict comparison rejects the entire run if either outer boundary is possible. Original notes, doubtful readings, punctuation, variant records and spacing remain in their source files. No EVA-based ranking, imported vocabulary or external plant identification entered the tests.

## How candidates were chosen

[Initial file digests](design/initial.sha256) · [1,337 ranked possibilities](design/development.tsv) · [Fixed choices](design/predictions.tsv) · [Development and input digests](design/lock.sha256) · [Supplement digests](design/extra.sha256)

Search for a whole indexed run of at least two known groups (=) or any contiguous two or three groups (+) inside a run. Count each expression at most once per observation. Rank only positive associations seen in at least four development observations for plants or three for captions and on at least two disjoint leaves counting **all** hits, including controls. This permits sparse leads. The person and pool candidates each had positive examples on just one development leaf. Rank by the one-sided Fisher exact tail, breaking ties in favour of whole runs, then longer sequences, then lexical code order. Keep the top candidate per feature. Selection makes the development probabilities unsuitable as evidence for meaning. No runner-up replaced a failed prediction. The sky search returned no qualifying expression. Its two exploratory tests were recorded separately before evaluation. The three historical pharmacy expressions were fixed directly.

## How a hit could fail

- **Botanical.** Use only pages with agreement on a plant and a definite yes or no for the feature. Count presence anywhere on that page. Reader-specific runs use just that reader's ratings. In a follow-up, pair positive and negative pages by closest total eligible sign count, excluding shared leaves within pairs. Sort globally by absolute length difference, then scan order, and take unused pairs in that order. This greedy procedure cannot guarantee the best overall match.
- **Anatomical.** Each reader marked the centre of an isolated inscription and described the closest drawing. Take the nearest indexed run centre within 130 original pixels, collapsing repeated assignments and marking conflicts as mixed. Require both readers to assign the same run and the same eligible class. Compare each class with the other two. Exclude ambiguous sites from the main comparison. A channel, stream or outlet could all satisfy the original conduit class. [Within-scan checks](results/conditional.tsv) fix class counts and total hits per scan, then combine exact hypergeometric distributions. This conditions on the page but cannot account for copying between captions.
- **Astronomical.** Readers covered at most the first 40 inscriptions per early scan or 20 per later scan in the specified order. They omitted the later month annotations and circular bands from their caption lists. Apply the same 130-pixel agreement rule. Match to an unmarked run in a segment of at least four eligible runs from the same scan, prioritising length then distance. Neither reader may have assigned that comparison to a caption. It can still lie some way away or in another panel. The original matching allowed reuse. A follow-up took pairs in order of length difference and distance, allowing no reuse and at most one sign of difference. Rematch under firm boundaries. The [pairs](results/pairs.tsv) and [summaries](results/pair-summary.tsv) include one-sided sign tests of discordant pairs. These remain descriptive because pairs share leaves.
- **Pharmaceutical.** Greedily pair same-class object locations up to 150 pixels apart, nearest first, once per reader. Exclude uncertain objects. Assign each matching run to the closest agreed midpoint within 260 pixels. This radius admits the two rivals near the original label. It cannot cover the full painted surface of every jar. Count an object once. Keep unassigned writing and unmatched objects. Compare the complete f99v lead, its last four signs as a complete run, and the proposed vessel opening as a **prefix**. Also check strict boundaries, internal stretches and concatenated eligible runs within an indexed segment. The last test ignores divisions and can skip excluded material. It serves only as a sensitivity check.

[Scores and individual readers](results/scores.tsv) · [Decisions including misses](results/decisions.tsv) · [Both caption maps joined to runs](results/captions.tsv) · [Objects](results/objects.tsv) · [Matches and distances](results/matches.tsv). In the score file h/pos is the proportion carrying the sequence among targets and f/neg is the proportion among comparisons. The nominal probabilities treat observations as independent and are especially optimistic when a comparison was reused.

## Later challenges and independent ink checks

The [follow-up plan](design/challenge.md) and [arch prediction](design/arcs.md) followed the first results. These are exploratory. [challenge.py](challenge.py) inventories the broad runs, then checks longer sequences, page effects, matched controls and the G3 detail. The [concordance](results/concordance.tsv) reports the first position of a sequence per run. In the [arch table](results/arches.tsv), match classifies the proposed arch sequence, while role and focus refer to the embedded G64 G57 pair. A run alone in its indexed segment is a lead to inspect, with no guarantee that it labels the nearest picture.

The first head comparison used six G3 sites on scan 175 and fourteen on 176 in [shuffled order](design/tops.tsv). Later readers saw shuffled windows around the second sign on every [full taper match](design/checktops.tsv) and every [full arch match](design/archtops.tsv), with one other G3 per matching scan. Arch examples were aligned to the writing. Separate pairs described the visible form, without the proposed gloss or which windows were controls. [Their observations](results/heads.tsv) separate projection from closure. These were re-examinations of selected ink. They do not establish that the variant changes a letter. For the [damaged f101v passage](pigment/selection.md), two other readers recorded [first observations](pigment/1-raw.tsv) and [second reader observations](pigment/2-raw.tsv) before seeing the shared sign guide. [Their comparison](pigment/compare.tsv) preserves reservations in brackets.

The last [opening challenge](design/opening.md) concerns all twenty cases with G64 G57 G63 at the start of the only eligible run in a segment. The anatomical examples already informed the choice and some other illustrations had also been inspected. Pairs were assembled before the new observations and assigned in shuffled order. [windows.py](windows.py) records the first unpaired comparison on the same scan after sorting all edges by length difference, then centre distance and IDs. Runs are used once. Nearby windows can overlap and share the very feature being tested. The [key](design/windows.tsv) preserves original centres and crop hashes. The [prompt](design/windows.txt) gives the radius and definitions. The [first](readers/windows-a.tsv) and [second](readers/windows-b.tsv) inventories had to agree for a yes or no. The [joined file](results/openings.tsv) uses ? for disagreement or uncertainty. The [summary](results/opening-counts.tsv) separates figures from the remaining material. The [viewer](index.html#opening/1) uses the normal book plates and an expanded context for checking the setting. The original 900-pixel square reader windows can be regenerated with python3 windows.py.

## Reproduce locally

From this directory, use Python 3.11 or newer, Node, vips and the existing colour archive. The browser check additionally uses Google Chrome. The evaluation commands rewrite the derived tables, gallery data and source index. Use a copy for experiments. The book and its readings remain untouched.

```sh
sha256sum --quiet -c design/initial.sha256 design/lock.sha256 design/extra.sha256
sha256sum --quiet -c design/challenge.sha256 design/arcs.sha256 pigment/selection.sha256 pigment/first.sha256
sha256sum --quiet -c design/opening.sha256
python3 evaluate.py
python3 challenge.py
python3 ../parallel/review/compare.py pigment
python3 openings.py
python3 gallery.py
python3 check.py
python3 check.py browser
python3 check.py example
```

The first evaluation checks the locked inputs. The challenge also regenerates the second head packet under /tmp. Run python3 packet.py and python3 arc_packet.py to reproduce the other head windows from the originals. Run python3 study.py only in a scratch copy to repeat candidate selection because it replaces the predictions and lock file. The source check compares sizes and index digests for every registered source, rehashes the original TIFFs for the 31 gallery scans and checks local report links. The browser test opens every topic at 1280 and 425 pixels, verifies that each view has both images and the expected sign links and tests the two display controls.

The last command exports a side-by-side image of the shared five-group sequence on f82r and f99r. To check the saved study and the visual book inputs used in the full concordance, run sha256sum --quiet -c evidence.sha256 before regenerating anything. This final manifest was made after analysis. The earlier design digests above preserve the separate stages.
