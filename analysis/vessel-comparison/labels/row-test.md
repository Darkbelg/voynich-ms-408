# Does the previous line help choose between the two signs?

22 December 2026 · [L12](../../../HYPOTHESES.md#ranked-assumptions) · [Initial comparison](contrast.html)

## Test chosen before counting the joins

Keep the same 58 line openings, including exceptions. The test target is the particular sign, not membership of a two-sign set. The aim is at least 95% correct across all 58, so at most two misses. For an opening on row n + 1, use the tail of row n on the same panel. Never join separate pages, wrap bottom to top, or add labels or rings. Keep the known line break for scoring. Leave the book’s divisions unchanged.

Predict the more frequent of the two outcomes among other scans with the same preceding final sign. Also try the last two signs, the first sign of the following row as a separate check, and the previous line’s final sign plus the sign after the crossed loop. Missing or tied information defaults to the majority on the other scans. Compare with always predicting the ring, separately reporting how many openings can receive a preceding line. Also count examples within single last-sign categories and how many cases they cover. A subgroup seen to reach 95% after inspection is a lead only.

Finally count new three-position sequences crossing the join in either direction of the split. Compare any ordinary continuation and entry restart flags already supplied by the [wrap study](../../reading-book/evidence/wrap/README.md). That earlier result tested boundary types, not this prediction. A reliable contrast within starts would refine L12. Failure to improve would leave its positional result intact.

## Result

[All 58 photographed pairs](row-test.html) · [Per-opening scores](row-test.tsv) · [L12 and L13](../../../HYPOTHESES.md#ranked-assumptions)

Adding the previous line's final two signs gives **51/58 (87.9%)**. Always choosing the ring gives 50/58. Of the 51 with a preceding line, these scores are 44 and 43. The seven panel openings all have rings. The final sign alone scores 47/58, the following line's first sign 50/58, and the previous final sign paired with the sign after the crossed loop 48/58. Choosing the most frequent answer for every final pair on exactly the examples being scored gives 55/58 (94.8%). That uses the answer to help make its own prediction. The scan-excluded result is the relevant one. Two of eight short legs were recovered, with one additional ring missed.

At [f80v line 11](row-test.html#i146011002) and [f107v line 36](row-test.html#i192036002) the preceding ring and crossed loop are followed on the new line by a tall pair, a short-legged pocket and a crossed loop. These two examples predict one another. The strongest caution comes from [f58r line 8](row-test.html#i115008002) and [f58v line 20](row-test.html#i116020002). The same recorded previous final pair precedes opposite outcomes. These two rows alone cannot tell us how to choose. The [f46v disagreement](contrast.md#the-withheld-location-on-f46v) remains open. All scores use the existing indexed answer there.

## A narrower result

I screened seven contextual clues after inspecting the full results. Withhold the entire scan. Accept a prediction only when at least three examples with the same clue remain on other scans and 95% or more favour one outcome. The second-to-last sign of the preceding line gave the largest perfect subset. The four qualifying groups were G64 (11), G54 (7), G296 (6) and G63 (4). All 28 across 25 scans have an indexed ring. Five required peers leave 24/24 and ten leave 9/9. **The rule covers 48% of the 58 and supplies no prediction for any of the eight short legs.** The sign immediately before the break does not give that result. The first sign of the line after the target gives 14/14 after requiring five peers, but one is the disputed f46v case. That comparison would be 13/14 under the alternative reading.

The seven clues were previous final, previous penultimate, first of the following line, first after the crossed loop, previous break type, previous final pair, and previous final with the first after the loop. I tried minimum examples of 3, 5 and 10. In 10,000 shuffles of the answers within six [scan blocks](../../reading-book/evidence/wrap/test_wrap.py) and availability of a previous row, 379 produced a perfect subset of at least 28 anywhere in this screen and 587 reached 95% on at least 28. The shuffles repeat these 21 choices, not every exploratory decision. They do not model dependence between inscriptions on the same scan. This is a lead to check against fresh ink, not an independently validated success rate.

## Does ignoring the break help?

The [earlier wrap study](../../reading-book/evidence/wrap/README.md) supplies 32 ordinary wraps, 17 possible entry restarts and two unclassified transitions. Among 28 selected examples, 19 are ordinary wraps, eight are proposed restarts and one is unclassified. The primary comparison includes all these cases. No transition is made between panels. At [f75v line 43](row-test.html#i136065002), the opening is higher on the scan than the previous indexed ending. It could start another block. [f108v line 34](row-test.html#i194034002) is also unclassified. Removing these two from scoring leaves 42 correct among 49 classified transitions for the previous-pair rule. The same 49 include 41 rings. None of the photographs or physical breaks were changed.

Across 3,950 same-panel joins between consecutive numbered horizontal rows, no new tall pair, ring or short leg, crossed loop sequence straddles the break. At [f80r](../../reading-book/index.html#145/145016050/0) and [f81v](../../reading-book/index.html#148/148020038/0) the middle sign differs. In the [larger comparison](contrast.md#narrowing-a-choice-versus-selecting-one), replacing the start marker with the preceding line's last sign where available yields 901/1,354 against 915/1,354 retaining the marker. Keep the line break visible when searching across it.

## Reproduce

Run `python3 analysis/vessel-comparison/labels/row_test.py`, then `python3 analysis/vessel-comparison/labels/row_controls.py` and `python3 analysis/vessel-comparison/labels/row_gallery.py`. The [test](row_test.py) uses the [same 58 cases](contrast.tsv), pooled tip variants, whole G13 with slants and the current book's order. It retains the previous line's final location and the following line's first location. The [control script](row_controls.py) repeats the selection with seed 408. The [gallery script](row_gallery.py) verifies the [Yale source hashes](../../grounding/sources.tsv), crops four positions at each edge where available, and uses the book's form tokens including variants. The photo links open the source passages. Each displayed strip's title lists its scan coordinates and ink range. The 95% screen is conditional on the earlier two-choice selection. No fresh transcription is implied.
