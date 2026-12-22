# Does an entire group travel to new neighbours?

**Use the repeats to align passages. Keep possible divisions inside them.** Of 1,355 reserved groups between wide gaps, 103 recurred with both neighbours new. Moving both cuts left or right by one location gave only 40 or 43. But exchanging halves while keeping local triples intact gave almost the same pattern. We gain no reliable way to distinguish one word from a regular spelling or several words used together.

## Two consecutive matches on f19r

On [f19r line 6](../../../../analysis/reading-book/index.html#37/37006007/0), three box intervals of 30, 28 and 26 px enclose two groups of six locations. Compare x623–1144 y828–931 on the [local photograph](../../../../images/037_19r_1006110.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006110).

* **37006007–012** matches [f23r line 3](../../../../analysis/reading-book/index.html#45/45003012/0), 45003012–017, x699–1126 y562–628. Neither copy has an internal recorded space. [Local](../../../../images/045_23r_1006118.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006118)
* **37006013–018** matches [f22v line 1](../../../../analysis/reading-book/index.html#44/44001012/0), 44001012–017, x1202–1604 y475–594. Both have a recorded possible space after the third location. The intervals after 37006015 and 44001014 are −3 and 15 px. The 20 px rule joins both. Try two groups of three here. [Local](../../../../images/044_22v_1006117.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006117)

These [first two results](../../../../analysis/reading-book/evidence/grouptransfer/examples.tsv#L2) each have one qualifying training match. Both survive checking for either familiar neighbour anywhere in development. Of the 56 single-source returns before this extra check, eight have a recorded internal space at the same position in both copies. These are leads from the book, without new judgments of the ink. Boxes include the neighbours.

## Held scans

Move the training and test cuts together. Require an exact group match with neither immediate outer location previously seen on that side of this group in the corresponding training sample. Each column counts held occurrences. Expected counts average all possible exchanges including self. Exchange right halves with their right neighbours within the same scan band and length, matching one or two central locations respectively. This keeps both edge frequencies and all adjacent pairs or triples at their positions.

| Cuts | Any return | Both new | Expected preserving pairs | Expected preserving triples | Both new even ignoring training gaps¹ | Expected preserving triples¹ |
|---|---:|---:|---:|---:|---:|---:|
| One left | 881 | 40 | 42.9 | 41.7 | 9 | 6.7 |
| Wide gaps | 985 | 103 | 110.5 | 104.2 | 36 | 37.9 |
| One right | 889 | 43 | 51.7 | 45.8 | 11 | 11.0 |

¹ Follow-up after scoring. Still require the group in training under that cut. Discard a hit if the group with either neighbour occurred in any eligible straight development fragment, regardless of spacing.

With one eligible training occurrence the unshifted count was 56 against 59.2 preserving triples. Keeping variant tags gave 108 against 106.6 across all training frequencies. Using recorded spaces with variants pooled gave 179 against 180.0 on 2,314 sites. The control retains short formulas. Only 910 of 1,355 unshifted groups can change their contents under the triple exchange. Nearby windows share locations. A reproducible excess over these controls on independent pages would strengthen the case for a longer unit.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/grouptransfer/test.py` from the repository root. [Plan](../../../../analysis/reading-book/evidence/grouptransfer/plan.md) · [Script](../../../../analysis/reading-book/evidence/grouptransfer/test.py) · [Counts](../../../../analysis/reading-book/evidence/grouptransfer/scores.tsv) · [Sites with first training match](../../../../analysis/reading-book/evidence/grouptransfer/examples.tsv) · [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv).

Use the [ninth book](../../../../analysis/reading-book/readings.js), SHA-256 `91c6d7485c0a68b8996370273940dbf0b2f7e46238cacad51e55a3039ee28130`. Follow the [common split and exclusions](../../../../analysis/reading-book/evidence/design.md), including 129–130. Omit rows with an inside break. Use 6,678 development groups and 26 contributing reserve scans. Keep G13 expanded, count each ink number once with all parts, pool variants by default and exclude open or tentative positions including two flanks each side. Aliases do not add positions. Require 4–8 locations in one straight fragment between 20–150 px intervals, with −25 to 19 px inside. Recorded spaces pool clear and possible run breaks. Earlier results on the same scans were known.
