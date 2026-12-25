# The same neighbours in a different passage

24 December 2026 · [Prediction before counting](plan.md) · [Earlier sample](../../review/README.md#what-would-justify-another-round) · [D55](../../../../HYPOTHESES.md#ranked-assumptions)

**No exact example of the proposed shared curl emerged.** The neighbours recur, but very few of the intervening groups even have the required length. This check gives no reason to translate the curl or assume the other pieces are abbreviations. It does not settle whether abbreviated units ever combine.

The [book inventory](../../../parallel/inventory.cjs) gives 12,575 comparable horizontal runs on scans 115–120 and 135–178. Of the 5,486 ending in G75, 4,102 have usable neighbours on both sides. Each pair of consecutive runs was compared to single runs on different scans that shared both neighbours. Both the pair and the single had to be complete, each with its neighbours in the same segment and physical row. The second member and the single always end in G75.

| Expected single run | Combinations sharing both neighbours | Of those, length fits | Of those, centre matches |
|---|---:|---:|---:|
| Remove the curl ending the first run | 794 | 20 | 0 |
| Keep the first curl | 794 | 6 | 0 |
| Join an ordinary pair with no first curl, preserving every position | 784 | 41 | 1 |

[Counts](summary.tsv) · [Length check](length.tsv) · [Every shared context](frames.tsv). The 20 combinations with room for curl loss reuse just **ten** split sites. None has all central boundaries firm. Among different rows on the same scan, there were no length-compatible combinations in any condition. A lack of examples under such a narrow rule is weak evidence against D55. Nor does one control suffice to estimate an expected success rate.

Looking first for matching centres instead reproduces the [earlier selection procedure](../../review/check.py) on different pages. Of 1,594 distinct eligible two-curl pairs, 26 occur on another scan as one run with the inner curl absent. Four have a firm comparison. The 26 give [196 site combinations](centres.tsv), including 125 with all neighbours available. No combination matches both neighbours. These are two views of the same search.

## The ordinary control

[One comparison](frames.tsv#L972) repeats 13 whole positions including four on each side. Compare [f75v, row 32](../../../parallel/index.html#136/0/136052001), 136052001–013 at x479–1087 y2469–2563, with [f80v, row 31](../../../parallel/index.html#146/0/146031017), 146031017–029 at x1582–2179 y2303–2404. Both flanking groups themselves repeat. All four G13 positions have one slant in the book. In the middle, 136052005–009 has a possible division after 136052006. The counterpart 146031021–025 is one run. Neither has a curl at that division. The difference could be wholly editorial.

The [earlier repeat inventory](../../../session-review/repeats/disjoint.tsv#L196) already includes overlapping spans. A [comparison with f75r](../../../shelf-study/timing/README.md#L30) found other middles between the same flanking groups. A [longer repeat later in the f75v line](../../../translation/formulas/README.md#L9) also has variable divisions. These are book findings. No new image reading or identification of meaning was made here.

## Reproduction

Run `python3 -B analysis/reference-plan/second/context/check.py` from the repository root. The [script](check.py) checks positions against the [current dictionary](../../../dictionary/10-review/visual/symbols/current/), counts joined sites once, retains split parts, keeps G13 whole and pools variant distinctions in matching. Unresolved runs block adjacency. The study treats uncertain spaces as working divisions. Firm means no gap marked possible at either edge of any central run, including the division inside the paired passage. [Passages](pairs.tsv), [ink numbers, variants and boxes](runs.tsv), and [counts by scan](scans.tsv) are preserved for review. In the tables, omit removes the first curl, retain keeps it, and ordinary joins a pair whose first run ends in another form.

**Subsequent photograph check.** [The readers](../readers.md#the-controls) disagree with the book about one cup at 136052007–009 and a link at 136052004. Keep the 13-position control as an index result only.
