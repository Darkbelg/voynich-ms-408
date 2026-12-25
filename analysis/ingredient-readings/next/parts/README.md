# Can we compare roots and leaves of two different plants?

25 December 2026 · [All 238 drawings](drawing-register.tsv) · [Counts](counts.tsv) · [Pairs](pairs.tsv) · [Alternative rankings](alternative.tsv) · [Reader one](reader-one.md) · [Reader two](reader-two.md)

**One plant is worth following, f55r. We cannot yet make the four-way prediction.** Two readers separately preferred f55r over f24r for the crossed roots F113 and the lobed blade F222. Neither could establish that the root and blade belong together. Even granting this identification would leave us a second plant short.

If the same writing follows the plant across a change of part, L3 gains support. If it follows the part across a change of plant, L4 gains support. The test needs two plants with both parts, and some independent reason to associate each inscription with its drawing. [Earlier work on the opening ring](../../../translation/reask-parts/README.md) asked a different question about predicting a developed base.

## What survives before looking at words?

I used the [two previous readings of the drawings](../../../translation/reask-parts/captions.tsv), the [placement register](../../../translation/labels/register.tsv), the [earlier picture pairings](../../../translation/labels/large.tsv) and the [later review of working names](../../../claim-review/results/working-names.md). These observations overlap. A comparison to the same large drawing is a lead, never an identity key.

| Selection | Drawings | Roots only | Blades only | Both parts | Readers differ | Proposed targets with both a root and a blade |
|---|---:|---:|---:|---:|---:|---:|
| All drawings | 238 | 55 | 22 | 133 | 28 | 6 |
| Clear, complete, uniquely assigned inscriptions | 101 | 28 | 10 | 51 | 12 | 1 |
| Also require at least a partial picture match | 87 | 23 | 9 | 46 | 9 | 1 |
| Require strong picture matches | 25 | 8 | 1 | 11 | 5 | 0 |

All 38 single-part examples in the second row fall in the same [99–102 withholding block](../roster.py). This groups possible dependencies conservatively. It does not imply a single piece of parchment. Of the 26 small drawings with earlier working names, ten have eligible inscriptions. Nine show both parts and the readers differ on the tenth. They cannot provide an independent answer key for the two parts.

## Why the apparent second plant drops out

* **f55r, H110.** [F097 and F113](../../../translation/labels/large.tsv) both have the root as their most plausible point of comparison. The first preserves the many strands. The second has a band marked with short strokes, then two broad descending strips crossing below it. On F222 six rounded projections run along one side of the blade. The two new readers preferred f55r for each of the three drawings, with different qualifications. One root cannot borrow details from the other. The blade match is partial.
* **f24r, H044.** The original register calls F053 a root. Both earlier anatomy readers marked both parts. [Reader one](reader-one.md) traces a faint shoot and questions whether green from the reverse belongs to the drawing. [Reader two](reader-two.md) leaves its attachment uncertain. F214 resembles a tapered leaf, but the fine line may join its narrow end rather than the broad end as on f24r. Both historical comparisons were already weak. Counting this pair requires two relaxed assumptions.
* **A competing result.** The [separate five-choice exercise](../../../visualize-roots/last-pairs/README.md#what-the-numbers-test) gives two apparent targets among 72 eligible scored drawings if the first listed result wins ties. [F100](../../../visualize-roots/last-pairs/ranked.tsv#L164) ties f37v with H083. [F177](../../../visualize-roots/last-pairs/ranked.tsv#L40) divides the scorers. Removing pooled ties leaves f55r alone. For [F222](../../../visualize-roots/last-pairs/ranked.tsv#L116) the second scorer ties f55r with H120. Requiring both scorers to choose the same unique first target leaves 34 drawings and no qualifying pair. They shared a shortlist.

The five new comparisons were selected from these tables and made without a proposed target or label reading. Readers received ordinary Yale colour photographs, the definitions and both example sheets, including the late examples. Their reports link to the originals with pixel locations. They judged two possible whole plants, with neither and uncertain allowed. This is a retrospective check, not a population test.

## Two useful missing cases

**The caption is missing.** Before the placement filter, [F083](../../../visualize-roots/last-pairs/ranked.tsv#L81) and [F149](../../../visualize-roots/last-pairs/ranked.tsv#L7) both lead to H086 on the left of f43v with both scorers choosing the same unique target. F083 has an inscription. [F149](../../../translation/labels/register.tsv#L149) on f101r has no separate inscription recorded above the continuous lines. A blank is not a failed word match. This route needs independent evidence of a text boundary.

**The caption may be prose.** F212 supplies a root comparison with H033 on f18v. [F226](../../../translation/labels/register.tsv) offers a blade and a disputed stretch at scan 181, x2307–2542 y1155–1227. A sloping stem divides it from a line. The book treats it as part of row 1. Find out whether the writing continues across the stem before testing a part name. A caption there would still require an independent picture identification.

Run `python3 -B analysis/ingredient-readings/next/parts/census.py --check` from the root. The [script](census.py) joins the three F-number registers and keeps both part codings, weaker matches, ties, excluded cases and missing captions. It does not use a caption’s transcription to assign a plant.
