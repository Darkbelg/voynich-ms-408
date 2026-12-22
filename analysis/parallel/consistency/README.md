# Which readings agree with the visual book?

Audit of 21 December 2026. The [current dictionary](../../dictionary/10-review/visual/symbols/index.html) and book agree. The line editions, teaching examples and saved experiments have different scopes. This is a comparison of recorded readings. I have made no new judgments about the ink.

**The most consequential difference for testing repeated expressions is run [20203306](../index.html#202/0/202033021).** The [f114v edition](../114v/runs.tsv#L284) records G2 followed by G296 after G3. The [later review](../audit-cups.tsv#L483) divides the G2 into two G296, giving three successive G296. This removes one complete example from a G3/G7 comparison. Neither sequence establishes how many letters the author intended.

## Current inventory

- The book and desktop dictionary agree with the [whole-form inventory](../../dictionary/10-review/visual/symbols/current/locations.tsv) on 162,199 positions. The 158,557 assigned positions include 52 tentative readings and 54 G13 parents with no separately recorded slant. Whole-form display uses a question mark for those 54. Keeping the parent group distinguishes them from the 2,841 open readings. Another 591 positions are set aside and 210 are folio digits.
- [Open readings](../../dictionary/10-review/visual/symbols/current/held.tsv) match the [queue](../review/queue.tsv) by ID, scan, run, box and condition. The export previously missed eight condition labels stored separately on f114v and f115r. The generator and test now cover both storage paths. The detailed observations remain in the [f114v](../114v/decisions.tsv) and [f115r](../115r/decisions.tsv) files.
- With G13 expanded, all 176,367 positions in the [study export](../../grounding/display.cjs) agree with the book after excluding folio digits and set-aside records. This includes open positions. The [archived projection](../../shiryaev/projection.tsv.gz) differs only in the variant column, covering 1,867 G3 and 1,824 G7 tags added later. Both catalogues agree with every current book tag. All 231 sign, ID and box comparisons in the [G7 reading desk](../../readings-g7/index.html) match.

## Where the editions differ

[All 32 differing runs](line-differences.tsv) list both sequences, source rows and original ink numbers. Across 358 f114v runs and 450 f115r runs, all original IDs, run rectangles and adjacent gap labels match. The sequence check compares base groups with G13 expanded and ignores tentative brackets. Uncertainty and variant tags remain in the source files.

- Five f114v runs and one f115r run differ at the [six later cup corrections](../audit-cups.tsv#L481). The remaining 26 are [local alternatives retained on f115r](../115r/README.md#L102). Regenerating the f114v edition from the latest book can remove a joined secondary without updating the primary. Keep the saved edition intact until its generator is reconciled.
- Both [main](../../dictionary/10-review/visual/reader-guide/examples.tsv#L36) and [alternate](../review/late-guide/examples.tsv#L36) guides agree on 39 of 40 examples with the book. They share the same exception. [Ink 203006053](../index.html#203/0/203006053) at x2139–2179, y574–664 is G75 in the book. The two guides use the [local G799 reading](../115r/decisions.tsv#L5). Count it as one disagreement. Do not treat the two guides as independent votes or use that example as a settled reference.
- The [G4 study](../../dictionary/10-review/visual/group-4/README.md#L31) has 1,921 earlier assignments. Accounting for aliases, six outside-page locations, one changed reading at 202011025 and nine additions gives 1,923 current G4 assignments.

## Which results change on replay?

These checks use the individual study filters. They do not replace the original observations, frozen samples or reported scores.

| Saved comparison | Recheck against the book |
|---|---|
| [G3 and G7](../../sign-families/occurrences.tsv) | 98 whole matches become 99. Runs 11602705, 18902402 and 19602608 enter. Runs 19501603 and 20203306 leave. |
| [Interchange](../../interchange/tests.md) | All 7,909 main test sites reproduce. Separating later variants reduces eligible pairs from 7,840 to 7,698. Completion is 91.39% against 91.93% shuffled. The test still gives no support for predicting the missing combination. |
| [Session review](../../session-review/recount.py) | All 133 selected runs and both passages reproduce. |
| [Sky and plant comparisons](../../grounding/frequency/index.html) | 528 forms still occur in both. The split between present and absent elsewhere changes from 445 and 83 to 446 and 82. See also the [previous recheck](../../grounding/frequency/recheck-20261220-1501/README.md). |
| [Root matches](../../visualize-roots/index.html) | Three windows enter and two leave. The two removed matches include ink 82010013 and 82012011. The changes do not affect the 77 earlier comparison pairs. |
| [Cup study](../../cup-audit/results/live.tsv) | Three saved runs differ in base groups, 13003401, 19700306 and 20000205. Four of 702 [block examples](../../blocks/examples.js) differ in signs or boxes. All 384 [alternation examples](../../alternation/photos.js) agree on the recorded fields. |
| [Single gaps](../review/index.html) | All 2,928 displayed context positions agree. Repeating the older [gap study](../review/gap-test/test_repeats.py) with later exclusions changes 42 of 112 pattern rows. The earlier selection reproduces the saved counts. |
| [Symbol patterns](../../symbol-patterns/README.md) | The stored score of 1,073/1,336 becomes 1,078/1,335 using the same rule with the newer readings. |

## Reproduction limits

Some tests pin earlier inputs. The [pilot guide check](../review/pilot/check.py) with `--guide` expects an earlier G3 definition. The [packet audit](../review/audit.py) and [ring check](../review/ring_views.py) no longer reproduce the original random control selection when later exclusions are applied. Restoring the original selection rule in memory recovered all 1,476 nonpilot controls. The [alternation](../../alternation/check.py) and [roots evidence](../../visualize-roots/evidence/verify.py) checks also encounter changed file hashes. Keep those historical checksums. A changed file hash alone says nothing about whether a particular reading changed.

This audit covers the current inventory, its principal displays and selected studies that reuse the same numbered ink. It does not certify every historical experiment, image, external source or manuscript reading.

## Run the checks

From the repository root, `python3 analysis/parallel/consistency/audit.py` compares the two line editions, two guides, variant catalogues, G4 gallery, G7 reading desk, archived projection and G3/G7 runs. Add `--write` to refresh only the line comparison table. The other study replays above were separate checks. Run the core checks in [AGENTS.md](../../../AGENTS.md#authority-for-the-dictionary-and-visual-book) to validate the book, dictionary and queue together.
