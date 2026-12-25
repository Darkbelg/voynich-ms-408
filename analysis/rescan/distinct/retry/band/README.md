# Can the other writing at V23 find f39v?

25 December 2026 · [P7 and H12](../../../../../HYPOTHESES.md#ranked-assumptions) · [Plan recorded before counting](plan.md)

**It finds a short stretch unique to f39v, but the passage as a whole places f39v 61st out of 129.** Taking the five names in P7 as given, I asked whether the remaining text could tell us that V23 also refers to the plant of f39v. The test removes the writing that suggested this link. It gives no independent reason to translate the jar heading or any additional word. A heading can name a plant even if its instructions never repeat the name or reuse the plant account's vocabulary.

## Two extra correspondences worth checking

These are leads from the [current assignments](../../../../dictionary/10-review/visual/symbols/current/locations.tsv). For the underlying ink compare [f99v](../../../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)) with [f39v](../../../../../images/078_39v_1006151.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006151)). Coordinates give opposite corners in original pixels.

* **Six positions.** Starting at 176016002–007 (677,861)–(1002,947) picks out only f39v, 78014001–006 (700,2913)–(1048,2984), even [restoring the excluded sites](rivals.tsv). The first tip is unresolved on f99v and assigned G3b on f39v. The book starts this stretch inside a group on f99v, at the beginning of a line on f39v and ends it inside a group on both. Moving the start just two positions to 176016004–009 (733,861)–(1048,961) now singles out [f3r](../../../../../images/007_3r_1006080.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006080)), 7024015–020 (1192,2433)–(1562,2512). Across V23 the [17 six-position matches confined to one retained panel each](matches.tsv) point to 14 different panels. Selecting the stretch after seeing the destination gives us considerable freedom.
* **One whole group.** The same line at 176016014–018 (1317,843)–(1498,960) matches 78011015–019 (1297,2735)–(1465,2815) in every recorded detail. Both have a G3a assignment in the middle. Yet the basic group appears on [20 plant panels](rivals.tsv). Eighteen lack a tip assignment at that position, and f5v has G3b. Reviewing the tips on those 18 panels could decide whether this apparent distinction survives. Both edges on each side are only possible spaces.

## How well did the other text predict the link?

I [removed complete runs](excluded.tsv) touching any of the five P7 sequences or F098, including the first six positions of V23 and the known F101 matches. I kept captions and vessel inscriptions out of prose. The [remaining material](pages.tsv) comprises 35 comparable runs at V23 and 119 on f39v. G13 stays whole with its slant count and joined locations count once. The primary score uses distinct whole groups of at least four positions, downweights common groups and normalizes for the amount of writing. The matched set adds 20 other panels close to f39v in length and frequency of individual forms. These are approximate controls for writing habits.

| Comparison | Shared types | f39v of 129 | f39v of 21 matched | V23 of 33 for f39v | V23 of 4 on f99v |
|---|---:|---:|---:|---:|---:|
| Whole groups, variants pooled | 2 | 61 | 8 | 11 | 2 |
| Whole groups, preserve details | 1 | 7 | 1 | 3 | 2 |
| Six positions regardless of divisions | 2 | 42 | 4 | 8 | 3 |

[Scores](scores.tsv) · [Summary](summary.tsv). V26 beats V23 for f39v on both whole-group rules. Requiring clear edges leaves no eligible V23 group. None of the [five remaining clear captions](captions.tsv) F095, F096, F097, F100 and F102 occurs on the retained f39v text even ignoring divisions. F099 has uncertain attachment.

## Why the first choice changed

The [follow-up](followup.md) checks an alternative suggested by these results. V23 and [f28r](../../../../../images/055_28r_1006128.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006128)) initially rank each other first. [Fourteen of 33 bands](leaders.tsv) have a reciprocal first choice. One of the six shared groups on f28r, 55013015–020 (1223,931)–(1388,1017), matches [the previously known F095 repetition by the hole](../../../../translation/paired_labels/README.md#L23) at 176012024–029 (1508,696)–(1696,783) when tips are pooled. [Subtracting local caption repeats](subtractions.tsv) leaves [f15r first, f28r fourth and f39v 58th](adjusted.tsv). That rule was chosen after seeing f28r, so this gives us no basis to assign a different plant either.

From the project root run `python3 -B analysis/rescan/distinct/retry/band/followup.py` to reproduce [both](check.py) [calculations](followup.py). [Input checksums](inputs.tsv) · [Source register](../../../shared/sources.tsv) · [All caption occurrences](caption_hits.tsv).
