# Which gaps divide words, and which lines belong together?

**Earlier trial.** These marks and counts belong to the layout study. See the [revised hypothesis and current edition](../../analysis/reading-book/evidence/README.md).

**Try a word at each ordinary recorded gap and one sentence per visibly separate entry.** Read across ordinary line breaks. Keep a second reading in which the same entry contains a heading and several instructions or list items. No sentence count or translation follows from the layout.

In the reading book, **·** means a proposed space and **¶** a proposed sentence end. Both belong to the reader. Neither represents newly identified ink. [Use the controls](../../analysis/reading-book/README.md#trying-word-and-sentence-divisions) to change one without replacing a sign.

## A word to follow

Open [f13v](../../analysis/reading-book/index.html?earlier#26). Choose **Trial word** and click the last sign of line 5, then try **Within a line**. In the published reading the first search finds lines 5 and 8 on this page. The second adds 6 and 7.

| Line | Ink and original pixel box | What changes |
|---|---|---|
| 5 | 26005005–006, x1099–1251 y852–908 | After a descending curl, about 29 px separate the boxes. Two offset lobes lead into a low arch, two additional slants and a bowl returning left. The row stops well before the leaf. |
| 6 | 26006004–005, x890–1042 y2309–2366 | The same outline follows an upright loop with a diagonal tail. The boxes are only 6 px apart. A 40 px gap follows the bowl. |
| 7 | 26010008–009, x1952–2103 y2437–2492 | Writing resumes beyond a stem. It is unclear whether the group ends a word here. |
| 8 | 26012005–006, x988–1138 y2458–2511 | The adjacent boxes leave 38 px before the lobes and 36 px after the bowl. A low curl and descent follow within the same fragment. |

[Original f13v](../../images/026_13v_1006099.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006099) · [Line 5 in the visual book](../../analysis/parallel/index.html#26/0/26005005) · [Current locations](../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv#L7525)

If this group stands alone, it should recur with space on both sides away from line ends. I looked for the five published positions at the end of line 5 on scans 5–113, excluding 25–26. This is an exploratory comparison. I required neighbours on both sides in the same straight fragment, excluded gaps over 150 px and tentative matches, and pooled variants. G13 is expanded. The final four positions share a single ink number here. Five positions need not be five characters.

Of **382** matches, **247** have a recorded gap on each side, **125** only on the right, **8** only on the left, and **2** have a cut inside. The right edge is the better place to begin aligning passages. Keep the left edge open. An ending that can also stand alone, or a preceding short form sometimes written close, could account for the difference. Compare what can precede this group at a narrow interval with what can replace the whole group between wide intervals. A reading that requires a sentence end after every bowl already fails on line 8.

## A sentence to try

On [f115r](../../analysis/reading-book/index.html?earlier#203), read lines **1–3**, **4–7** and **8–9** as three trial sentences. Their right edges fall at x1710, 1475 and 1731 against about x2250 for surrounding full lines. The following lines begin beside marginal stars. The hook and ring on line 3 (131238–239, x1657–1710 y375–427) recur at the full end of line 5 (131558–559, x2222–2277 y520–570). On line 7 a hook stands last, on line 9 a low curl descends. No single ending accounts for these breaks.

[Original f115r](../../images/203_115r_1006274.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006274) · [Line 3](../../analysis/parallel/index.html#203/0/131238) · [Line 5](../../analysis/parallel/index.html#203/0/131558)

**What would change the reading?** Look for a closing group followed by a recurring opening inside long entries. Check whether each half also occurs as an entire short entry on other leaves, with cuts away from the physical margin. That would favour more than one sentence. If the middle groups recur in different orders under one opening, test a list. A [previous order test](../../analysis/sentences/README.md#do-these-clues-transfer) failed to predict the order on other pages. The one-sentence model is a starting point for comparing intact contexts.

## How the book places the marks

Open [the book with divisions](../../analysis/reading-book/index.html?earlier#3). The [page review](../../analysis/reading-book/layout/README.md) covers all 213 scans. Choose **Page notes and proposed endings** to check a decision against the ink.

* **33,211 proposed spaces** on all 204 scans with indexed writing. The 13,604 clear gaps have darker dots. The 19,607 doubtful gaps have lighter dots. Keep the recorded order, including across strips on a ring. Leave 625 fragment joins and 83 intervals over 150 px open. The cutoff comes from the [block comparisons](../../analysis/blocks/README.md). Box edges can miss low-body spacing. A sentence end takes precedence over a space.
* **750 proposed sentence ends** on 192 scans. Follow an entry across ordinary line wraps. Look for an unused stretch of writing space together with a fresh start, a marginal star, or separation from the next block. Check whether an illustration, fold or change of angle accounts for the break. Leave a further 88 possible endings open. A page edge or the index cut through a ring alone never decides the question.

## What the original tests establish

The pilot covered 30,055 spaces in straight writing and 163 stops on 24 scans. All 163 stops remain in the expanded trial. Six new stops inside numbered rows replace three dots and resolve two joins and one wide gap. The tests below concern the pilot and straight passages. The same spacing test has yet to be established for other orientations.

* **Pilot endings.** On the late starred pages, 138 come from the [saved transition table](../../analysis/sentences/endings.tsv). Require at least 15% unused width and a star aligned with the next row, excluding near ties. The [width calculation](../../analysis/blocks/study.py#L49) uses the median left edge and the 90th percentile right edge of that page. The [alignment test](../../analysis/sentences/test.py#L62) excludes candidate rows within 15 px of a tie. Use the 23 [individually reviewed transitions](../../analysis/parallel/lines/README.md) on f114v and f115r even when the preceding line fills the width. Add the two inspected ends on f13v, after ink 26005006 part 4 and 26018016. No automatic stop at every page end. An absent mark leaves a question open.
* **Check on layout.** The previous whole-page readers saw the same stars and line lengths. On their six pages, all 39 selected transitions coincide with starts they judged clear. The rule misses another 21 clear starts. These are layout judgments from [reader A](../../analysis/blocks/readers/context-a.tsv), [reader B](../../analysis/blocks/readers/context-b.tsv) and [reader C](../../analysis/blocks/readers/context-c.tsv). They cannot establish the grammar.
* **Check on spacing.** In six separate scan ranges, hide one range at a time. For each adjacent pair of base signs, ask whether it accounts for a greater share of clear gaps than of unmarked sites in the other five ranges. Exclude open or tentative positions, repeated ink IDs within the comparison window and unseen pairs. Never train on doubtful gaps. The test covers straight fragments before the 150 px screen. It reproduces a feature of the editors’ grouping. The same editorial practices could recur across all six ranges.

| Test on the omitted range, pooled across ranges | Clear gap | Doubtful gap | No recorded gap |
|---|---:|---:|---:|
| Pair favours a gap | 11,267/11,790 (95.6%) | 16,315/17,596 (92.7%) | 7,425/105,125 (7.1%) |
| Hide both adjacent signs and use the next sign out on each side | 82.4% | 77.7% | 19.1% |

Doubtful gaps behave much like clear ones in this test. These percentages do **not** estimate the chance of a correct word division. A comparison that ignored gap labels and asked only whether the pair was rarer than expected from its two frequencies separated the groups much less well (26.9%, 26.8%, 14.2%). On f115r line 2 the ring and hook at 131143–144 (x1641–1731 y306–365) have a 31 px box gap even though this pair usually sits inside a run. Keep the space visible. That example was found through the index.

[Check the counts](../../analysis/reading-book/test_divisions.py) · [Spacing test](../../analysis/reading-book/test_gaps.py) · [All results](../../analysis/reading-book/gap-test.tsv) · [Book build](../../analysis/reading-book/build.py) · [Viewer](../../analysis/reading-book/reader.js) · [Readers’ separate observations and sources](../../analysis/reading-book/division-readers.md)
