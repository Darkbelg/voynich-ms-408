# Can the five plant links support the proposed comparison?

25 December 2026 · [Question and rule](../first-plan.md#4-check-whether-ms-408-can-actually-test-the-result) · [Every site, both sides](windows.tsv) · [Every comparable pair](pairs.tsv)

**Stop before making predictions.** No two eligible occurrences on the same side share the group two places away. Even if [P7](../../../../HYPOTHESES.md#L19) holds, these passages cannot show whether knowing the plant helps predict the role of the intervening group. This leaves L15 untested. All 27 sites were [already examined](../sites.tsv). The 17 usable sides belong to 15 sites in nine [exclusion blocks](../roster.py#L19). None is a fresh test.

## Where the opportunities disappear

I kept the [earlier minimum of two positions](../../../rescan/distinct/names/context/plan.md#L5) for each whole group and checked single positions separately. I counted the first two consecutive runs on one mapped row, panel and segment, allowing possible divisions and stopping at an incomplete run. The [counts by candidate](counts.tsv) and [successive filters](filters.tsv) distinguish sites from unordered pairs.

| Filter | Left | Right |
|---|---:|---:|
| Sites outside the five source captions | 22 | 22 |
| Mapped row | 18 | 18 |
| Immediate group present | 15 | 10 |
| Immediate group comparable | 12 | 9 |
| Second group present | 11 | 8 |
| Second group comparable | 11 | 6 |
| All pairs of these sites | 55 | 15 |
| Same proposed plant | 16 | 6 |
| Same recorded details at the plant and a changed immediate group | 13 | 6 |
| Second group identical | **0** | **0** |

Three left pairs compare the tip recorded on [f39v](../../../rescan/distinct/names/readers.md#L15) with an unspecified tip elsewhere. That leaves agreement open. Keeping those pairs still gives zero. Across **different** candidates, the outside group agrees in [0 of 39 left](counts.tsv#L2) and [0 of 9 right](counts.tsv#L26). These repeated uses of the same sites are dependent. Without a fixed outside group there is no contrast to match by hand or formula frequency, no second plant to test and no prediction to score against swapped, unlinked or copying controls.

* For [F058 on f79v row 3](groups.tsv#L30) and [f107r rows 11 and 45](groups.tsv#L65), all three groups have firm edges. The second groups to the left have seven, four and six positions respectively. These give the [only two pairs](pairs.tsv#L14) with matching anchor details, changed neighbours, matching row and segment slots, different blocks and firm edges. Both reuse f79v.
* For F069, compare [f33v row 8](groups.tsv#L2) and [f101v1 row 1](groups.tsv#L52). The second groups to the right have five and nine positions. The latter site has [box gaps of 328 and 208 pixels](windows.tsv#L24) beside the anchor. Excluding windows with a gap above [150 pixels](../../../rescan/distinct/names/check.py#L101) leaves ten left and five right windows. On f85r resolving [155014015](groups.tsv#L45) alone cannot rescue the five-position comparison. The third positions [155014013](../../../dictionary/10-review/visual/symbols/current/locations.tsv#L88019) and [66008012](../../../dictionary/10-review/visual/symbols/current/locations.tsv#L19857) already differ in the book.
* Allowing complete single positions adds [two F101 windows](pairs.tsv#L76) on one sheet. The intervening groups at 189016009 and 200045004 agree and their outside groups differ. The other exclusions include the [unresolved f57r positions](groups.tsv#L15) and [f80v with no separate slant](groups.tsv#L38).

Reopen this route if independent evidence changes a boundary or adds a complete occurrence with the required pattern. A changed reading would first supply a comparison. Identifying a material or action would still require an independent contrast on [two fresh sheets](../first-plan.md#L50).

## Reproduce the audit

Run `python3 -B analysis/ingredient-readings/next/coverage/audit.py --check` from the root. Omit `--check` to rebuild only these tables. The [script](audit.py) checks the [shared inventory](../../../parallel/inventory.cjs) against current locations, words, key, held and outside records. Using the earlier candidate lookup, I recovered exactly the 27 registered sites among 35,812 comparable leaf runs of at least two positions. Exact comparisons retain variants, return, contact and slant count with G13 whole. Joined locations count once. [Split parts](groups.tsv#L23), aliases and uncertainty stay attached to their ink records. No photographs were reread.

[Groups](groups.tsv) gives original pixel boxes, exact full-book run frequencies among comparable leaf runs, and line numbers in the [words](../../../dictionary/10-review/visual/symbols/current/words.tsv), [locations](../../../dictionary/10-review/visual/symbols/current/locations.tsv), [held](../../../dictionary/10-review/visual/symbols/current/held.tsv) and [ordinary Yale source register](../../../rescan/shared/sources.tsv). [Windows](windows.tsv) points to the prior [occurrences](../../../rescan/distinct/names/windows.tsv), [neighbours](../../../rescan/distinct/names/context/sites.tsv) and [edges](../../../rescan/distinct/names/context/edges.tsv). [Input hashes](inputs.tsv) identify the local files.
