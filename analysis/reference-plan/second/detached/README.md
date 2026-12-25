# Can either part stand alone beside a drawing?

24 December 2026 · [D55 history](../../../../HYPOTHESES.md#decision-history) · [Counts](counts.tsv) · [Book locations](hits.tsv) · [Reproduction](check.py)

**None of the four distinct proposed halves fills a complete detached interval in this sample.** Keeping the two curls together in one interval also produced no match. The version with only the final curl gave one candidate, on the Leo wheel. It concerns the least secure of the three comparisons.

| Source in the earlier [firm pairs](../../review/sites.tsv) | First half alone | Second half alone | Both curls | Only last curl |
|---|---:|---:|---:|---:|
| f27r, 53012010–015 | 0 | 0 | 0 | 1 |
| f55r, 109011005–012 | 0 | 0 | 0 | 0 |
| f43v, 86016017–023 | 0 | 0 | 0 | 0 |

All three contain the same three-position group at one end. The additional searches for the first half minus its curl and for the two halves in reverse order gave no matches. There are just [36 complete three-position intervals and 69 four-position intervals](lengths.tsv) in the main sample. Short groups common in prose need not be common as detached captions. The negative result offers little leverage against an abbreviation used in prose.

## The candidate and its objection

[Leo, f72v3](../../../parallel/index.html#131/1/131061001), scan 131, 131061001–005, x2471–2604 y1197–1308. [Yale original](https://collections.library.yale.edu/download/tiff/1006204) · [Local TIFF](../../../../images/131_72v_part_1006204.tif) · [Archived source record](../../../dictionary/10-review/corpus/sources.csv#L132). The [earlier caption register](../../../translation/count/zodiac.tsv#L184) includes this interval. The [older division check](../../../reading-book/evidence/isolation/audit/cuts.tsv#L733) already found no support from detached halves for a cut after 131061002.

The book counts a separate cup at 131061002 before the crossed shafts at 131061003. The same apparent relationship was questioned by [both readers on f53v](../../review/readers.md#early-pages), at 106005010–011. Check for an extra cup beyond the one belonging to the left of the crossing. Even if the five groups survive, the book match would connect broad shapes. It would leave their meaning unresolved. This analysis gives no new visual judgment.

## Earlier comparison and control

I used the [earlier f71r division](../../../reading-book/evidence/isolation/README.md#a-plausible-cut-beside-a-star) as a positive control for finding **both** halves separately. Splitting 129028001–007 after position four recovers the first half at 123022001–004, 123027001–004, 150108001–004 and 161110001–004, the second at 133050001–003. I excluded the seed and adjacent scans from this control. This reproduces the [earlier set of scans](../../../reading-book/evidence/isolation/audit/cuts.tsv#L424). It does not show that either piece is an abbreviation. The [session audit](../../../session-audit/README.md#L5) separates reference to an illustration from the much stronger claim of naming it.

## Scope

From the repository root run `python3 -B analysis/reference-plan/second/detached/check.py`. The inputs are scans 114 and 121–178 plus the [three preselected cases](../../review/readers.md#early-pages) as recorded in the earlier review. The [shared book inventory](../../../parallel/inventory.cjs) supplies groups with G13 whole, split parts preserved and joined locations counted once. It is checked against the current locations, words, key, open readings and outside list. The four pooled group templates for the two halves were fixed by those previous split passages. The single-curl candidate removes just the left terminal G75. No tip variant was assigned to the Leo candidate in the book. Variant pooling can hide distinctions.

Each detached interval is a complete label segment from the [reading book classification](../../../reading-book/build.py#L139), across all internal divisions. No slice from a longer inscription is accepted. The [90-space survey](../../../grounding/zodiac130/spaces.tsv) joins four pairs of segments on scan 130 that occupy single spaces. Elsewhere a segment remains a working interval. Only a photograph can establish if it is physically separate. I separate [partial views](../../../reading-book/evidence/model.py#L11) as in the older division study. The main [inventory](inventory.tsv) contains 563 complete intervals, 131 with unavailable readings and 45 outside the working text. The six overlapping views contribute another 42 complete intervals as a separate check, no extra matches. “Full” in the tables means the principal view selected by that study, even where Yale's catalogue describes part of a foldout.

As a sensitivity check [unresolved rows](unknown.tsv) allow one wildcard per open, tentative or held position, with nothing inserted or deleted. Every compatible row had all its positions unresolved under that rule. These are not positive matches. No new external source or transcription was introduced.

**Subsequent photograph check.** [Two readers](../readers.md#other-possible-comparisons-to-f27r) leave the count unresolved at the Leo crossing. This hit has no independent support for the proposed division.
