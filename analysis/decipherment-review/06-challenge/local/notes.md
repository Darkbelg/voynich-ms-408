# Can the repeat recover the label's panel?

**The sole exact lead outside f99 is f89r2.5 → f89r2.22, `opcheor`.** It survives removing internal separators and refusing doubtful outer spaces. Its position works against a simple reading as a nearby caption repeated in the following paragraph. In the edited sequence the first paragraph is .6–8 and the second .12–15. The repeat starts five groups into .22, just before `opcheol`. Local variation in a formula remains plausible. Neither edition tells us whether these are names or whether the two final shapes represent different signs. No plaintext follows from this test.

## Reverse the question

If we hid the origin of each agreed label outside f99 and predicted its panel whenever both editions pointed to just one panel, we would get **one correct assignment and seven wrong** with literal separators. With internal spaces ignored we get **two correct and seven wrong**. Both correct assignments land on f89r2, the panel offering the most plain groups to search in each edition (208 and 220, compared with ranges 77–168 and 76–167 elsewhere). The other 12 panels outside f99 yield no correct unique assignment. This does not test whether a label can be mentioned on a different panel. It tests whether uniqueness identifies its home.

The second case, f89r2.18 → .14, needs `cheys` to equal `chey.s` despite **both** editors dividing the latter. It sits in the preceding paragraph. Other continuations of `chey` on this panel include `oldy` at .22 and `cheokor` at .24. A local coincidence of two ordinary groups is a live alternative. The two cases give no repeatable instruction for selecting the relevant paragraph. See [ZL lines 5817–5856](../../../../handoff/sources/ZL3b-n.txt#L5817) and [IT lines 3781–3805](../../../../handoff/sources/IT2a-n.txt#L3781).

A negative control rotates label panels in file order while leaving paragraph text fixed. All 12 nonzero offsets outside f99 give 3–8 matched locations compared with 6 exact or 7 joined at home. They give 0–2 unique assignments each. Offset 8 alone gives two unambiguous exact matches on wrong panels, `oldam` f89r1.3 → f102r2.3 and `ykchdy` f100v.7 → f89r1.21 ([ZL](../../../../handoff/sources/ZL3b-n.txt) 5785/6550 and 6426/5807, [IT](../../../../handoff/sources/IT2a-n.txt) 3756/4256 and 4180/3774). This offset was chosen for illustration after checking all shifts. Those two hits are on separate panels. The control does not explain away the concentration on f89r2. With all 15 panels the joined count of three unique home matches exceeds each shifted count of 0–2, but includes the motivating example. These rotations preserve the panel texts and label sets, with unequal text lengths and unequal numbers of labels per set. No significance inference.

## Screen

| Agreed label locations | Eligible | Same line somewhere | Own panel | Own panel only |
|---|---:|---:|---:|---:|
| Exact | 140 | 27 | 9 | 2 |
| Joined | 140 | 29 | 11 | 3 |
| Exact outside f99 | 100 | 18 | 6 | 1 |
| Joined outside f99 | 100 | 19 | 7 | 2 |

The previously seen f99 cases show how the count changes. `doldam` f99v.31 → .34 needs IT's `dol.dam` joined (ZL 6346/6350, IT 4131/4134). `okeoly` f99r.25 → .18 (ZL 6266/6257, IT 4072/4065) loses exclusivity after joining because ZL f102r2.19 has `okeo,l.y,cheo` (6570, compare IT 4271). Disallowing the doubtful right boundary after `y` restores this one. Nothing changes for the two outside-f99 leads.

## Reproduction and limits

Run `python3 analysis/decipherment-review/06-challenge/local/check.py` from the repository root. [Independent implementation](check.py) of the [design](../../local-design.md) using only edited Lf and P0 records on the 15 specified panels. The sources are [Zandbergen–Landini 3b, local](../../../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) and [Takahashi 2a, local](../../../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)). Versions appear at lines 1–3, checksums in [handoff inventory](../../../../handoff/files.csv), URLs in the [source record](../../../../handoff/04-files-and-reproduction.md#L18). No new downloads. Both use EVA conventions. The comparison tests editorial sensitivity, with no independent ink verification.

- [Source rows](inputs.tsv) preserve locus, source line, raw payload and exclusions. Of 194 ZL and 195 IT labels, 3 in each contain interruptions and 19/5 more contain unresolved or additional markup. Remove only leading numeric identifiers with optional letter. Accept lowercase strings with optional internal periods or commas. Ignore container labels, marginal text and all panels outside the list.
- [Edition matches](labels.tsv) keep every valid label, including misses. Exact preserves internal separators. Joined removes both commas and periods inside a span. Both accept either separator at the edges, plus segment limits. Joined_firm disallows outer commas. End segments at paragraph markup, interruptions, marked gaps or tears. Stop spans at groups with other markup, uncertain signs or alternatives. No expansion of doubtful forms. [Sizes](size.tsv) count single plain groups split at both separator types.
- [Paired records](pairs.tsv) require identical unspaced rendering at the same label locus and count matches only on shared line IDs. Uniqueness requires no match elsewhere **in either edition**. For the reverse prediction take rows with nonempty same_lines and exactly one union_panels entry. Count label locations, including duplicate spellings. [Summary](summary.tsv) and [control](controls.tsv) retain all modes. Outside99 excludes f99r/v as label origins and rotation targets while still allowing both to compete for exclusivity. This is exploratory, with no guarantee of unseen examples.
