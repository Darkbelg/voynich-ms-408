# Can the same three locations predict one drawing? N8

24 December 2026 · [Protocol, step 1](../protocol.md#a-test-that-does-not-require-settled-word-spaces-n8) · [Claim register](../../../HYPOTHESES.md#ranked-assumptions) · [All eight comparisons](offsets.tsv)

**Stop at the two one-drawing passages.** Under the visual book’s current divisions, seven offsets can be compared and all seven differ. The eighth is missing. Both passages would have to supply the same three consecutive locations at one offset to train the proposed rule. No such rule can be selected here. The other drawing counts, layout alternatives, baselines and shuffles were not tested. No f102 writing was released or scored in this comparison.

## What differs

| Distance from edge | Beginning | End |
|---|---|---|
| 0 | Missing at 176033001 | All three differ |
| 1 | Only the first agrees | All three differ |
| 2 | All three differ | All three differ |
| 3 | All three differ | All three differ |

* **First comparable pair, one location from the beginning.** On [f99r, line 13](../../parallel/index.html?lines#175/0/175013002), 175013002–004 occupy x418–550 y3026–3121. On [f99v, line 13](../../parallel/index.html?lines#176/0/176033002), 176033002–004 occupy x686–771 y2555–2594. The book assigns G87 to both first locations. The next ones are G54 and G296, respectively. The third ones also differ. This is the closest agreement.
* **Strongest counterexample, the last three locations.** The [f99r ending](../../parallel/index.html?lines#175/0/175018014), line 18, 175018014–016, x939–1069 y3398–3515, differs at each position from the [f99v ending](../../parallel/index.html?lines#176/0/176039012), line 19, 176039012–014, x1029–1156 y3001–3120. These differences involve the base groups themselves. The other three end comparisons overlap this one and each other. They are not independent replications.

**What remains open.** The [high link](../../dictionary/10-review/visual/symbols/current/held.tsv#L2400) at 176033001 has no separate line assignment. It spans other marks, and the possible position of a tall form is unsettled. It occupies the first location once in run 17603301. The first comparison stays missing. The other three opening comparisons are conditional on that indexing. If the link puts those offsets in dispute, count all four starts as missing. All four ends still disagree under the nominated layout. The [earlier layout study](../../shop-inventory/bands/README.md#L17) also left the separate right column on f99v and the short first row on f99r open to discussion. Neither boundary was moved to seek a match.

These two sides belong to one leaf. This failure weakens the precise fixed-position proposal. It leaves no reading for a count and cannot decide whether a count occurs elsewhere. Independent evidence changing a passage edge or how the opening strokes are divided could warrant another check. The [earlier complete-run test](../eligibility.tsv) lacked comparable boundaries and remains separate.

## Photographic check

Two [picture readers](../structure/readers.md#single-drawings-and-their-text) traced one connected drawing on [f99r](../structure/ink/99r-panel.png) and one on [f99v](../structure/ink/99v-panel.png). Both saw a separate right column on f99v whose relationship to the main text remains open. Two other readers saw the high bridge meet a ring and a later bar. They could not settle its position as a separate sign.

| f99r | f99v |
|---|---|
| ![Short first row on f99r](../structure/ink/99r-begin.png) | ![Opening under a wide link on f99v](../structure/ink/99v-begin.png) |
| ![Tail with an upper eye on f99r](../structure/ink/99r-end.png) | ![Separate lobes and descending curl on f99v](../structure/ink/99v-end.png) |

At the end of f99r the readers differed on the small penultimate shape. Both placed a dark extra eye on the last descent. On f99v the upper eye belongs to the preceding two-lobed form. This distinction survives the competing readings. [Original coordinates](../structure/crops.tsv).

## Reproduction and sources

Run `python3 -B analysis/reference-plan/pictures/screen.py --check` from the repository root. The [script](screen.py) uses the [shared inventory](../../parallel/inventory.cjs) on scans 175 and 176 only. The [input hashes](inputs.tsv) identify the versions. See [all selections and exclusions](../roster.tsv), [physical lines for V22](../../translation/paired_labels/blocks.tsv#L103) and [V26](../../translation/paired_labels/blocks.tsv#L121). After excluding [detached captions](../../translation/labels/queries.tsv) and [vessel inscriptions](../../translation/vessels/inscriptions.tsv), the blocks have 179 and 152 locations. The join at 175014031 includes 175014032 once. G13 stays whole and split parts stay together. The comparison retains assigned variants, slants and returns. Open and tentative locations block comparison. All triples read in normal order within a physical row.

The [24 individual boxes](targets.tsv) and [working assignments](locations.tsv) agree with the [current dictionary](../../dictionary/10-review/visual/symbols/current/locations.tsv). Negative box gaps indicate overlapping horizontal extents. They do not establish that strokes meet. These records use the book’s readings, without a new transcription. See [earlier use of the pages](../../reading-book/evidence/README.md#L76), [local f99r](../../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)), [local f99v](../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)) and [image provenance](../sources.tsv#L6).
