# Can we put the captions back from the drawings alone?

[Turn the captions](index.html) · [Inspect the blank](index.html#blank) · [All measured gaps](gaps.tsv) · [Rotation scores](ranks.tsv) · [Held-out checks](transfer.tsv)

**The spacing helps us recover a ring’s alignment. It gives no reliable reading of an individual caption.** We kept the order of the captions but removed their starting position and ignored the identities of the shapes. We then asked where a list of lengths best fitted the gaps between consecutive heads. The original placement was the unique best rotation on eight of thirteen rings. It came second on the other five. Only the unique win was specified as success. The top-two result is descriptive. These are thirteen rings on six wheels, including both bulls, representing five subjects.

The useful change for decipherment is a control for proposed meanings. A long label next to the crowned figure in Cancer might tempt us to read an additional title. That figure also precedes its ring's widest gap. Test a candidate title against figures in equally wide spaces. When assigning captions to figures, start with the figure just before the inscription clockwise, pending a stronger test below. Neither finding identifies the person, the star or a day. No inscription was changed.

## The most useful exception

![Three inscriptions at the same photographic scale with indexed shapes underneath](comparison.png)

| Position | Head separation | Width of writing in previous reader's upright window | Indexed shapes |
|---|---:|---:|---|
| [Gemini middle 3](../../parallel/index.html#130/0/130098001) | 25.78°, 356 px | about 78 px | ▲■✦□ |
| [Gemini middle 15](../../parallel/index.html#130/0/130109001) | 26.02°, 363 px | about 172 px | ▲■✦◈✦□★✚ |
| [Red bull outer 5](../../parallel/index.html#130/0/130051001) | 40.24°, 574 px | about 174 px | ▲■✦◈✦□★✚ |

On the [Gemini photograph](room-gemini.png) the short group has a low ring and narrow tall strokes with a right loop. The other has a left projection too. Inspect x5595–5676 y909–988 and x4540–4703 y831–982 on scan 130. The two longer examples show a high returning bend, a second arch, a crossing, stacked loops and a final descending hook. The bend curves more broadly in [the bull detail](../zodiac130/packet/02.png), x3749–3912 y1761–1919. The endings crowd together on [Gemini](../zodiac130/packet/09.png). I would preserve these differences.

The first two positions are almost equal in width, yet one has twice as many indexed shapes. The longer form appears again in a much wider opening while keeping nearly the same ink width. This argues against a simple rule that the scribe padded each caption to fill its allotted space. We do not know the order in which the artist and writer worked. A common plan, different poses, extra text in wider spaces and adjustments of letter size could all contribute. The three examples were selected after scoring. Both the repeat and the width estimates come from the earlier [first reader](../zodiac130/ink-a.md) and [second reader](../zodiac130/ink-b.md), cards 01, 09 and 02 in [their original register](../zodiac130/packet.tsv). These three windows share the same scale.

## Do the measurements transfer?

The [first plan](room-plan.md) was to relate angle to length on f71v–72r. Its [measurements](room.tsv) and [results](room.md) were available before the [rotation and transfer plan](plan.md). The [input checksums](plan.sha256) document the files. Both sides of f73 had been indexed previously. They are a new leaf for testing the length rule, not two independent replications. The caption list and selected examples were already known.

1. For each closed ring, divide each head-to-head angle by the mean angle of that ring. Count visual components across every run in the gap. A question mark counts once. An opening with no recorded writing is left out of the correlation. Distinct ink identifiers give another, coarser count because several displayed components can share one ink number.
2. Keep the circular order of lengths and try each rotation in turn. Use the Pearson correlation between the assigned lengths and the normalised gaps. A win requires a strictly higher score at the original position than at every other rotation. Checking reverse order also compares every rotation of the reversed list. This does not establish reading direction or where the author started.
3. Separately fit one slope using differences from each ring's mean on the nine original rings. It was 5.729 components per average gap width. Apply this same slope to the four f73 rings using their own average lengths. A flat forecast using these averages is the baseline. This tests where relatively long and short inscriptions sit given the inventory. It cannot infer an unknown ring's average.

| Sample | Scored gaps | Original uniquely first | Also beats all reverse rotations | Within-ring correlation | Reduction in squared error |
|---|---:|---:|---:|---:|---:|
| f71v–72r | 84 of 85 | 6 of 9 | 5 of 9 | 0.676 | 45.7% in sample |
| f73r and f73v, angular assignment | 51 of 52 | 2 of 4 | 2 of 4 | 0.528 | 9.3% on transfer |
| Same leaf, one inscription per position | 52 of 52 | 3 of 4 | 3 of 4 | 0.585 | 10.2% on transfer |

The original placement on each of the two outer rings of f73 wins among 16 rotations. Only 73 of the 25,600 joint rotations over the four f73 rings equalled or exceeded the pooled correlation. This comparison assumes independent, uniformly chosen offsets by ring. Nearby structures can share rhythms and page layout. It tests alignment against arbitrary rotations and supplies no semantic evidence. Counting ink IDs, the wins fall to 7 of 13, only one of four on f73. Three of the thirteen beat all reversed arrangements with ink IDs. The stronger performance of the expanded count may reflect how much space the slants occupy. It cannot establish that they are letters.

**The most sensitive position** is [Sagittarius inner 4](issue-left.jpg), original crop x1740–2440 y1320–2243, turned 90° left. [Reader A](head-a.md) and [reader B](head-b.md) independently found 10 and 16 heads on each side. Their [first](head-a.tsv) and [second](head-b.tsv) centres differ by a mean of 5.9 pixels, maximum 19.7. I used the mean of their head coordinates and their page centres. The mid-angle of the [second caption](../../parallel/index.html#134/0/134034001) is very near the boundary defined by one head. Using the centre of its bounding box gives two captions in gap 3 and zero in gap 4. In the photograph the two sit in different spaces between bodies. I favour the one-per-position arrangement here, but retained the geometry result as primary. The alternative keeps the circular order and minimises the squared angular distance to gap midpoints. The two rules agree everywhere else on f73. The apparently empty slot in the geometric assignment is a bookkeeping consequence.

The result on Scorpio's inner ring is close to a tie. Its original score is 0.7442, against 0.7460 for the next best offset. Perturbing head coordinates independently by up to five pixels on each axis under the one-per-position rule put the original first in 483 of 1,000 trials. The other three rings on that leaf won all 1,000 each. This is a sensitivity check, no estimate of dating or authorial intent. See the [reproduction log](model.log).

## The harder test failed

[Gemini middle, original](fold.png) · [Upright detail](gap.png) · [Reader one](detail-a.md) · [Reader two](detail-b.md)

Both readers located writing in the outer two openings and bare parchment in the middle opening at roughly x4455–4565 y1498–1549. I would no longer describe the fold as an established reason for the missing caption. There is no clear sign of erasure. This leaves an intentional blank, omission and loss possible. The writing above and below belongs to other bands.

We discarded the location of that blank and tried all 16 possible missing positions and 15 offsets for the remaining captions. The model chose gap 13. Gap 12, the real one, came second by a small margin. If that position held an ordinary caption, the fitted length would be about four shapes. The estimate alone supplies no evidence that one was ever present.

I also removed each f73 caption in turn under the one-per-position convention. The model found the missing location uniquely **6 times in 52**. Random guessing averages four. Only two of the six also recovered the entire original order. Dropping the disputed inner Sagittarius ring leaves 5 of 42 against three expected. These tests reuse the same four rings many times. [Exploratory plan](lost-plan.md) · [Every result](lost.tsv). Do not fill the space from this model.

## Which figure owns each inscription?

The [three open rows](previous.md) are the best independent guide. On [f73v](open-a-134-top.jpg), four bodies, four stars and four short inscriptions end with writing to the right of the last body. [f73r](open-a-133-top.jpg) and the upper arc above [Gemini](../zodiac130/gemini.jpg) show the same arrangement. No corresponding caption precedes the first. The [independent layout reader](open-a.md) notes how the third inscription on f73r nearly touches the following figure. A simple nearest-neighbour rule could mislead us. I would index a figure with the writing to its right when turned upright, which corresponds to clockwise on these rings. That convention is consistent with the figures, their stars and the intervening positions. It does not distinguish them.

For the illustrated spread, two readers classified 90 shuffled upright crops with the indexed writing masked. They had no inventory or labels. See the [first observations](one-a.tsv), [second observations](one-b.tsv), [assignment key](key.tsv), [agreement table](consensus.tsv) and [sample sheet](sheet1.jpg). Masking can obscure headgear or limbs. We used only agreements and excluded the open arc.

| Trait | Agreed present / absent across 90 | Mixed closed rings | Eligible after / before |
|---|---:|---:|---:|
| Clothing | 15 / 72 | 3 | 29 / 29 |
| Container | 19 / 65 | 0 | No comparison |
| Headdress | 16 / 13 | 2 | 6 / 6 |
| Markedly bent or lifted leg | 32 / 8 | 4 | 27 / 26 |

I tested for different shape frequencies between the two classes within each ring. Each caption contributes the relative counts of its known components. I also compared its length residual after fitting space, separately on each side. In each comparison the statistic sums the squared difference between class averages weighted by the product of class sizes divided by their sum. For signs this includes all components. Each exact test rotates the complete sequence independently on every mixed ring. The smallest upper-tail fraction over the tested outcomes was 0.161 even before correcting for the 16 planned checks. The [trait table](traits.tsv) gives every count. The sample is especially weak for hats. No visible feature here licenses a reading.

The [earlier-study audit](previous.md) includes [alxbouchard's clothing test](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-11-zodiaque-anneaux/RAPPORT.md#L21) ([offline report](../../bouchard-overlap/originals/research/2026-12-11-zodiaque-anneaux/RAPPORT.md#L21), [record](../../bouchard-overlap/sources.csv)). Its transcription-selected features and page categories differ. Our test uses the project's visual index and includes a mixed ring on Gemini. The same manuscript underlies both comparisons.

## Reproduction and sources

Nine separate assignments covered the two masked readings, two head maps, two blank inspections, the layout check, the initial length measurement and prior work. They share source images. All new symbol comparisons use the existing visual book. We made no textual or dictionary changes.

* Yale University Library, Beinecke MS 408, [f71v and f72r](https://collections.library.yale.edu/download/tiff/1006203) ([offline](../../../images/130_71v_and_72r_1006203.tif)), [f73r](https://collections.library.yale.edu/download/tiff/1006206) ([offline](../../../images/133_73r_1006206.tif)), [f73v](https://collections.library.yale.edu/download/tiff/1006207) ([offline](../../../images/134_73v_1006207.tif)). The [archive manifest](../sources.tsv) records paths, originals, dates and checksums for scans 130, 133 and 134. The viewer uses local ordinary-colour book plates. All coordinates refer to original pixels from upper left.
* Inputs include the [head list and original observations](../zodiac130/figures-b.md), [positions](../zodiac130/spaces.tsv), [figure register](../lunar-actions/label_test.tsv) and [book inventory](../bull-test/inventory.tsv). Check plan.sha256 first. Run room.py, dial.py, traits.py, lost.py and model.py with Python 3, then verify.py with local Chrome. The six sheets come from sheets.cjs with Node and libvips. It screens each indexed component with a three-pixel margin and samples upright windows centred 66 pixels inward of the head. All derived material remains separate from the TIFFs.
* The [viewer](index.html) keeps the photo fixed. The numbered markers and brown bars show lengths in the current assignment. The green bars show gap widths. The close-up always uses the source location of the selected inscription. Use the dark dots, bars or summary buttons to inspect every position. The rotation test is a modern experiment, with no claim that the original diagram was a moving device.

