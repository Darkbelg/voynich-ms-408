# Finding a likeness and restoring a neighbour

[Try the comparison](../index.html#match/1) · [Frozen choices](lock.md) · [Digest](lock.sha256) · [Original map snapshot](maps.json) · [Ranking snapshot](ranking.js)

## What a successful match buys

Of 55 presentations two are reciprocal. Among 53 distinct pairs there were 52 shared choices. The readers preferred the retrieved crop in 51. Always choosing A got 22 and always B got 30. Picking the closer width got 3½, ties split. The control was deliberately chosen for width, so this is a particularly weak rival for appearance. This is a best case test of retrieval. We chose the strongest eligible pair per sampled scan and compared it with a size match rather than the next closest shape. No rate of identity for the whole dictionary follows.

The readers agreed on the complete visible sequence for only 35 of those 52, including the control that beat retrieval on [trial 30](../index.html#match/30). Six choices were partial for both. In 11 the readers differed on extent. One reader tied the two options on [trial 50](../index.html#match/50). Counting the two reversed presentations, the figures are 53 of 54 shared choices and 36 judgments of full agreement by both. Scan 163 had no qualifying query. [Reader one](one.tsv), [reader two](two.tsv), [joined table](readers.csv), [cards](cards.py), [key](key.csv), [score](readers.py). These are familiar pages. The two readers initially saw only shuffled crops. No transcription was used. Reversals 19 and 28 repeat 9 and 12, respectively.

When we opened the rows, even some complete matches broke down. On [5](../index.html#match/5) the query has a high arch outside the cut. In [51](../index.html#match/51) a diagonal belongs to the row above. Inspect [trials 1–28](early/report.md) and [29–55](late/report.md) for all contexts, overlaps and competing cuts. The closest shape can direct a reader to the right part of a line. It cannot certify which strokes are part of it.

## Swapping continuations within a row

[Code](swap.py) · [All choices](swaps.csv) · [By scan](by-scan.csv) · [Additional controls](control.py) · [Their results](controls.csv)

For each of 2,296 guides on 156 development scans, keep the two left fragments in place and decide which of two actual right fragments belongs beside each. The two gaps share no box. We also reversed the task. The supplied fragments are genuine and the map determined the cuts. There was no free generation of lost text. Training by nearest examples excluded the target scan and four neighbours on either side. Each eligible guide supplied the first and last qualifying interval. Clearance measures the space between rectangles. It is not necessarily a gap between strokes. All original reservations were excluded, leaving 21 development scans without eligible trials.

|Amount compared|Use left to choose right|Use right to choose left|Prefer direct likeness|
|---|---:|---:|---:|
|55 pixels each|1234|1361|1203|
|35 pixels each|1276|1304|1186|
|Whole windows|1277|1314|1221|

Equal bets give 1,148 and width gives 1,205 including half credit for 778 ties. The primary left cue was above half on 90 scans, below on 53 and tied on 13. The reverse was above on 100, below on 45 and tied on 11. The asymmetry need not imply reading order. One side may simply be easier to recognize.

**A simpler clue beats the strokes.** In a follow-up we matched the vertical position of the bottom edges of the original windows. That alone got 1,895½. Matching top edges got 1,854. The native cut positions carry the slope of a row. The visual classifier has no original coordinates, yet it may still exploit aligned ink or clipping. Where the bottom cue actually lost, the reverse model still got 149 of 266, a modest lead. With training restricted to the same early or late position within a row, forward and reverse scored 1,315 and 1,358. Taking the other, distant flank of the same training row instead yielded 1,113 and 1,135. This suggests local information. Size, shared pen and segmentation remain alternatives. A stricter interior check yielded just one row because selecting the outermost eligible gaps usually excludes another eligible neighbour beyond them. Discard that comparison. These controls are exploratory.

## Does writing repeat immediately?

[Second prediction](repeat.md) · [Code](repeat.py) · [2,088 comparisons](repeats.csv) · [Independent inspection](../doubles/report.md)

Two apparent immediate repetitions on [54r](../index.html#map/107/G22.5) and [47v](../index.html#map/94/G21.4) motivated a check elsewhere. In the first suitable run of four windows per guide across 152 scans, neighbouring pairs were more similar on average than alternate pairs in 1,087 runs, less in 1,001. Their average similarity differed by only 0.003. Neighbours won 743 times among three pairings, against 650 and 695. Comparing just the inner pair with the two outer ends gave 1,148 wins against 940. The ends differ in position as well as distance. Width alone favoured neighbours more often than alternates too, 737 to 630 with 721 ties. Repetition exists, but an instruction to copy the last group would be a poor general reading rule.

The five strongest neighbouring matches were chosen by the greater of the two adjacent scores. Compare [154](154.png), [139](139.png), [19](19.png), [153](153.png) and [194](194.png). On 19 the first run ends in a round opening, the second has a falling curve. On 153 and 194 the repeated low bends and pinched loops survive a comparison across different layouts. On 154 three similar stretches lack a long leading drop. These differences argue for keeping more than one extent. They do not tell us whether we see repeated words, inflection, counts or variations during copying.

All source images are Yale University Library, Beinecke MS 408. [Local TIFF paths, Yale links and hashes](../coverage.csv) · [Yale collection](https://collections.library.yale.edu/catalog/2002046). Existing local scans, consulted 18 December 2026. No new external sources.
