# Can the left tip of G3 predict the next form after a ring?

**Keep both tips available in searches. Leave the following form open.** In closely matched examples the free tip G3a favours a returning bowl G13 over a descending pocket G75 more often than the looped G3b does. Two scans account for most of that evidence. Using the tip to predict one missing form on an excluded scan cost four correct choices. This comparison supplies no translation.

## A contrast and a counterexample on one line

On [f114r line 41](../../../../analysis/reading-book/index.html#201/201041014/0) the book places G1 and a ring G87 immediately before each of three tall pairs. The looped tip at **201041014** precedes G75. The free tip at **201041024** precedes G13 with two additional slants. The looped tip at **201041037** also precedes G13, this time with three. Check x716–1887 y2659–2809 on the [local colour scan](../../../../images/201_114r_1006272.tif) or [Yale original](https://collections.library.yale.edu/download/tiff/1006272). These are [indexed assignments](../../../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv) found after counting. No new photograph readings were made.

## Which tips can be compared?

Only 1,759 of 16,087 G3 positions have a definite tip, with 108 unresolved G3u and 14,220 unlabelled. The [earlier study](../../../../analysis/grounding/left-loop/method.md) sampled eligible forms across 15 scans, then deliberately added particular endings elsewhere. The [catalogue](../../../../analysis/dictionary/10-review/visual/g3/README.md) includes other targeted studies. This matters even if every tag is correct.

| After a ring, with a firm following location | Definite tips | Before G13 | Before G75 |
|---|---:|---:|---:|
| 15 continuously sampled scans | 621/658 | 81/82 | 44/44 |
| Other eligible scans | 744/7,814 | 545/1,052 | 0/521 |

Restrict the tests to the first row and omit two sites with an uncertain location before the ring. Of the 619 remaining, only 125 have G13 or G75 next. Among those, G13 follows G3a in **63/91** cases and G3b in **18/34**. With G1 immediately before the ring the counts are **30/41** and **6/12**.

## How far does the preference travel?

* **Match the scan and the exact preceding form before the ring.** Nine sets on six scans contain both tips and both outcomes. Across these 54 sites the adjusted G13 rate is 51.4 percentage points higher with G3a. The two-sided conditional tail is 0.00355. With G1 alone there are 47 informative sites and a 40.0 point difference (0.0378). Matching just G1 versus other known form versus fragment start yields 98 informative sites and a 31.9 point difference (0.0091).
* **Given one of each ending, which goes where?** Within exact matches compare every pair differing in both tip and ending. Learn which tip favours G13 from other scan bands. It ranks 31 of 36 pairs correctly. **28 of 36 pairs come from scans 189 and 201**, all correct, leaving 3 of 8 elsewhere. The pairs repeatedly use the same sites. Omitting those two scans after seeing the counts leaves 28 informative sites, a 9.7 point difference and a tail of 1.0. No exact matched pair occurs on the reserved scans.
* **Predict just one ending.** Given the choice of G13 or G75 on excluded scans, pooling tips gives 81/125 correct and splitting gives 77/125. Only six cases are on the reserved scans. Both models get two right there. Across all following forms, the corresponding scores are 174.33 and 170.5 out of 619, sharing ties. Splitting costs 0.017 bits per binary prediction and 0.012 bits across all forms. Within scans the association across all forms weakens when matching the exact predecessor instead of the three opening classes (shuffle tails 0.239 and 0.0186 respectively).

A writer's preference on a few pages, recurring passages, local crowding and which tips readers could resolve could all contribute. The tests overlap and the pages had earlier review. The tails measure the fit of random reassignment within each matched set. They assume exchangeable sites and have no correction for multiple comparisons. A useful next test would rate all eligible tips on fresh continuous pages before showing readers the endings, then ask for single-site predictions.

## Reproduce

From `analysis/reading-book` run `python3 -B -m evidence.tips.tips > evidence/tips/results.txt`. [Code](../../../../analysis/reading-book/evidence/tips/tips.py) · [Results](../../../../analysis/reading-book/evidence/tips/results.txt) · [Coverage](../../../../analysis/reading-book/evidence/tips/coverage.tsv) · [Positions](../../../../analysis/reading-book/evidence/tips/sites.tsv) · [Exact matches](../../../../analysis/reading-book/evidence/tips/matched-left.tsv) · [Opening classes](../../../../analysis/reading-book/evidence/tips/matched-context.tsv) · [Yale source register](../../../../analysis/dictionary/10-review/corpus/sources.csv).

Use [published readings](../../../../analysis/reading-book/readings.js) in [physical order](../../../../analysis/reading-book/evidence/model.py), straight fragments without internal layout conflicts. Ignore proposed spaces. Require distinct firm sites for the ring, G3 and next location. Joined aliases count once. Preserve expanded parts, grouping registered G13 as one whole outcome regardless of slant count. Ink 189044014 has matching parts registered separately within one location. Including it as G13 leaves the exact matched comparison unchanged. Pool variants except the G3 tip. The [old sample field](../../../../analysis/grounding/left-loop/merged.tsv) identifies the 15 scans.

Use the [shared exclusions and folds](../../../../analysis/reading-book/evidence/design.md). Include 175 and 176 in the descriptive counts and exclude both from all training. Hold out each development band in turn. Within opening class add half a count per possible outcome, then shrink each tip distribution towards the pooled one with ten observations of weight. For paired ranking sum the matched excess of G3a with G13 above fixed-margin expectation in training. For binary comparisons weight each informative rate difference by the product of tip counts divided by their sum and convolve exact hypergeometric distributions. Across all forms compare conditional mutual information with 4,999 within-set shuffles, retaining all fixed margins.
