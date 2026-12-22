# Does one followed by two travel with the middle group?

**I would keep the three groups together as a candidate phrase. I cannot read the middle as “or”, or the slants as quantities.** A fixed phrase repeated verbatim explains both copies. The extra evidence a general alternative marker needs is another pair of choices, preferably with a different base and an independent reason to expect the two amounts. The book gives no example with another base under this test.

## What repeats

[The earlier search](../tally/bath.md) already returned these two cases in [row 929](../tally/choices.tsv#L929) and [row 978](../tally/choices.tsv#L978). The book records three consecutive groups each beginning with G64. The first ends in a G13 with one free slant, the second ends in G75 and the third ends in a G13 with two. These are counts in the reviewed book. I did no photographic reassignment.

| Page | Book IDs | Pixels | Folded sheet |
|---|---|---|---|
| [f81v](../../../images/148_81v_1006221.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006221)) | [148004019–024](../../parallel/index.html#148/0/148004019) | x1932–2317 y556–630 | 4, paired with f78r |
| [f84v](../../../images/154_84v_1006227.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006227)) | [154011024–029](../../parallel/index.html#154/0/154011024) | x1580–1933 y1036–1106 | 1, paired with f75r |

These are [two different sheets](../pose-audit/sides.tsv) in the same section. See René Zandbergen's links to the opposite pages at [f81v](../../figures/originals/q13.html#f81v) ([online](https://voynich.nu/q13/index.html#f81v)) and [f84v](../../figures/originals/q13.html#f84v) ([online](https://voynich.nu/q13/index.html#f84v)), with the [existing source record](../../figures/sources.csv#L2). Reuse of wording across those sheets remains possible.

**The strongest counterexample is on f84v itself.** Start one pair earlier at [154011017–029](triples.tsv#L59), x1195–1933 y1035–1116. With the longer intervening group the change goes from two to one, then the short intervening group brings it back to two. The pairs share the one-slant group. At [154028018–021](local.tsv#L528) the change from one to two occurs with no intervening group. At [154037011–020](triples.tsv#L61) another middle occurs. The direction does not require the proposed separator.

## How unusual is the order?

The [prediction](prediction.md) concerns all triples with one complete intervening group and outer groups identical apart from a possible change in the final G13 count. One and two are eligible at either end. Keep G13 whole and the return type fixed. Use every certain group of ordinary writing in the book's row order within a scan. As in the previous search, omit labels and allow a line break. Preserve all typed variants, including G3 tips, which the [earlier matching function](../outlets/path.py) pooled. An empty stem means G13 alone. The indexed divisions give [99 triples](triples.tsv), including 17 from the bath section. The trial divisions give 95 and 17. Both target stretches stay intact. All results concern these proposed group boundaries.

Among the 17 bath triples, 15 different combinations of stem and middle remain when allowing eligible ending counts to change. Just [two can repeat across sheets](possible.tsv#L2). The other pair, [135049007](triples.tsv#L45) and [145002018](triples.tsv#L53), repeats one then one. It cannot change in the scan control. Across the book there are eight possible cross-scan pairs in each division, some sharing positions. Only our pair repeats a change in either direction.

I kept the positions and identities of these groups fixed, shuffling eligible slant counts within each scan, exact stem and return type. In a separate check I rotated those counts around their sequence on a scan, preserving runs and alternations except at the wrap. Every draw looks again for **any** repeated triple, allowing the middle's final count to move where eligible. The [results](null.tsv) use 49,999 draws per cell with saved seeds. Each percentage is the frequency of at least one match, rounded to one decimal place.

| Search | Forward twice, shuffle | Forward twice, rotate | Same change twice, either direction, shuffle | Same change twice, either direction, rotate |
|---|---:|---:|---:|---:|
| Bath pages, distinct sheets, index | 2.7% | 3.4% | 5.5% | 6.6% |
| All scans, distinct scans, index | 17.0% | 20.4% | 32.0% | 38.3% |
| Bath pages, distinct sheets, trial | 2.8% | 3.4% | 5.6% | 6.7% |
| All scans, distinct scans, trial | 15.5% | 15.9% | 29.1% | 29.8% |

The [two pages' exact rates](target.tsv) explain the narrower result. F81v has one short copy among seven, f84v three among thirteen. A one then two in the specified positions on both pages has probability (1/7) × (3/13) × (10/12) = 5/182 under the scan shuffle, or 3/91 under rotation. Both divisions have the same exact rates. The small simulated differences arise from different seeds. Holding each target row's counts fixed instead gives (1/2) × (1/3) = 1/6. That asks only about direction and placement once variation on both rows is given.

These tests condition on the repeated groups already being there. They say little about how a writer composed or copied them. They also leave out the wider search through other spacings, endings and proposed meanings. The small bath rate makes the shared order worth checking. It gives no probability for a translation.

## What happens under the original search rule?

A check against the [saved choices](../tally/choices.tsv) found 21 more triples per division when G3 tip variants are pooled. I repeated the test with that single change. **For judging the original search I would use this broader comparison.** The [pooled script](pooled.py) asserts equality of all eligible ink spans with the earlier table. The indexed comparison now has 27 triples in the bath section and 120 across the book, the trial 27 and 116. The original two triples themselves require no pooling.

With that rule the [indexed forward repeat](pooled.tsv#L2) across bath sheets occurs in **8.1%** of shuffles and **9.5%** of rotations. A repeated change in either direction occurs in 15.7% and 18.0%. Across all scans a forward repeat occurs in 41.9% and 48.0%. Trial forward rates are 8.2% and 9.2% across bath sheets, 41.0% and 45.1% across all scans. The wider search both creates new opportunities and changes which slant counts can exchange places.

In particular, [the same pooled frame](pooled-pairs.tsv#L11) goes from one to two at [138038007](pooled-sites.tsv#L48), stays at two at [139018006](pooled-sites.tsv#L51) and goes from two to one at both [183019013](pooled-sites.tsv#L91) and [196020017](pooled-sites.tsv#L112). In these four cases the three one-slant endpoints all have untyped G3, while the five two-slant endpoints have typed tips. This is a poor control for attributing the difference to slants alone. The last column of [the locations](pooled-sites.tsv) preserves those distinctions.

## Could a neighbour or repetition favour the short form?

Outside both selected scans, there are [795 eligible places](association.tsv#L8) with that G64 group followed on the same row by another readable group. The expected counts below preserve the one-slant total on each scan. The code combines the exact hypergeometric distributions across scans.

* Before another group starting with G64 there are 19 one-slant cases in 112 places, against 21.12 expected.
* Before the exact middle there are zero in eight places. Only 0.53 were expected and just two scans could contribute a difference. Compare [138016042–045](local.tsv#L452).
* I added a [follow-up](local-plan.md) after seeing that all four one-slant examples on the two selected pages precede another copy on their row. On other scans there are 27 one-slant cases in 160 such positions, against 30.82 expected. In the other bath pages alone there are six in eleven, against 4.62 expected. The trial divisions give the same overall conclusion.

These simple shortening rules find little support elsewhere. The [other orders](orders.tsv) also give no general preference for a rise. With the same short G64 stem and other middles outside the section, the index has four rises and eight falls. A phrase peculiar to this section remains plausible. Neither its purpose nor a word value follows.

## Reproduction

Run `python3 -B analysis/translation/reask-control/control.py` and `python3 -B analysis/translation/reask-control/pooled.py` from the repository root. The [script](control.py) reads [the current book via corpus.py](../corpus.py) and the existing [sheet map](../pose-audit/sides.tsv). [All local comparisons](local.tsv) retain the next group's location. In [possible pairs](possible.tsv), an asterisk marks a count allowed to vary. The [first plan](prediction.md) and [follow-up](local-plan.md) record prior exposure. I checked the handoff available at the time (see the [session audit](../../session-audit/README.md)), [premises](../../../HYPOTHESES.md), [session register](../../session-review/sessions.md), [prior audit of stellar writing](../tally-audit/other-bases.tsv) and [earlier bath search](../tally/bath.py). The comparisons use existing local sources only.
