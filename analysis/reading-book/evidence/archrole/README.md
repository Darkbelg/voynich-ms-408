# Which ending should we try after G64?

**Try the two-slant arch first when there is room on both sides of the pair. Keep both readings after a short lead-in.** This ranks two candidate readings in the tenth book. We made no new visual identifications. It establishes no word or meaning.

Use four firm sites in one straight fragment, with G64 second and the hidden ending third. Require −25 to 19 px inside the pair and 20–150 px after it. Predict G75 for −25 to 19 px **before G64** and the arch for 20–150 px. The arch is expanded G13, exactly G57, two G8 and G9 at one location. Width never enters the prediction. All gaps are between boxes. Negative values mean overlap.

| Sample | G75 after smaller gap | Arch after wide gap | Correct with two choices | Correct allowing any firm ending | Two choices, equal scan weight |
|---|---:|---:|---:|---:|---:|
| Development | 3222/3552 | 236/258 | 3458/3810 | 3458/4018 | 83.6% |
| Reused reserve | 518/572 | 43/49 | 561/621 | 561/647 | 79.4% |
| Ten extra scans | 23/41 | 19/19 | 42/60 | 42/63 | 67.9% |

The ten pages favour arches. Always choosing an arch would give 37/60. Fourteen of the 19 wide cases come from scans 12, 64 and 72, where even all four smaller cases have arches. Two other wide cases have a one-slant arch. **If neither interval touching the missing site is known**, the rule gets 53/74 among the two choices but only 53/139 overall. Even after a wide gap, only 23/59 have this precise arch.

## What survives matching?

Match the same scan, left and right neighbours on different rows with opposite gap classes. In development 16 pairs favour the rule, two reverse it and 17 have the same ending. Eight of ten informative scans favour it. Retaining variants leaves the counts unchanged. The reserve gives one each way and three with identical endings. **The ten extra scans supply no such pair.** Dropping all 7–19 px intervals leaves 12 wins on six development scans and one reserve win, with no reversals. Pairs can reuse a site.

* On f55v with G87 on each side, [row 19](../../../../analysis/reading-book/index.html#110/110019015/0) has 4 px before G64 and G75 at 110019016. [Row 23](../../../../analysis/reading-book/index.html#110/110023006/0) has 44 px and the arch at 110023007.
* On f17v between G54 and G2, [row 3](../../../../analysis/reading-book/index.html#34/34003016/0) has the arch at 34003017 after 8 px before G64. [Row 8](../../../../analysis/reading-book/index.html#34/34008012/0) has G75 at 34008013 despite 56 px.

Exclude row one and require a further site on either side. The two-choice totals become 3293/3610, 531/587 and 40/53. Where the ending instead finishes a physical row, count no right space. After wide gaps the arch then wins 48/63, 13/15 and 4/4.

## Do neighbours add anything?

With equal scan weights, neighbours alone score 45.5% on the ten, pooling rare combinations toward the overall training rate. Splitting by gap raises that to 46.6%. Pooling toward the gap-specific rate instead, a follow-up fixed before testing the ten, gives the same choices as the gap alone. It lowers mean squared probability error from .271 to .228. The gap helps choose between the two forms. Neighbours may help judge confidence.

[Plan](../../../../analysis/reading-book/evidence/archrole/design.md) · [Code](../../../../analysis/reading-book/evidence/archrole/test.py) · [Source register](../../../../analysis/dictionary/10-review/corpus/sources.csv). From the reading book directory run `python3 -B -m evidence.archrole.test --matches`, then repeat with `--extra`. The script restores and verifies edition ten. It trains on development only, excluding the tested band when scoring development. The ten were withheld for this comparison only.
