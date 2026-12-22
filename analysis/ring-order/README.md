# Does the order on f57v predict the next written shape?

17 December 2026 · Beinecke MS 408

## A match worth checking and a counterexample

Follow the [second written band from outside](../bystroushaak/overview.png) on [f57v at Yale](https://collections.library.yale.edu/download/tiff/1006187) ([local TIFF](../../images/114_57v_1006187.tif)). In [the unrolled band](chart.png), first row near 783–950, a small round enclosure sits beside a crossing with a loop above and then a double loop. The first two are near (2423,813) and (2469,867) in the original. The same first two shapes appear next to each other on [f47r, line 1](47r.png), original x475–550 y638–700 ([Yale](https://collections.library.yale.edu/download/tiff/1006166) · [TIFF](../../images/093_47r_1006166.tif)). This is the best case for the hypothesis. On f47r alone the two readers found seven and six such pairs in just three lines. The gap between the two bodies on the ring is larger than in the text.

Now inspect [f104r, first line](104r.png), x630–697 y215–300 and x1035–1100 y200–281 ([Yale](https://collections.library.yale.edu/download/tiff/1006256) · [TIFF](../../images/185_104r_1006256.tif)). A small double loop is followed by a round hook descending on the right. [Cards O and D](cards.png) capture the comparison. Five places separate them along the shorter route on the ring. In the first eight windows this order recurs 30 or 34 times, depending on reader. The ring's immediate neighbours miss every instance. These two examples were chosen after scoring to illustrate the results.

## How I tested the idea

[Design recorded before scoring](design.md) · [reader task](read.txt) · [locations, originals and links](locations.md) · [source hashes](sources.csv)

I unrolled a band of the Yale scan around the approximate [construction centre](../f57-mount/README.md#surface-evidence), using 6,000 angular samples per turn, clockwise from the top. In [strip.png](strip.png), column u and row v sample the nearest original pixel to (1728 + r sin θ, 1461 − r cos θ), with r = 1150 − v and θ = 2πu/6000. The drawing is uneven. The [four rows](chart.png) are equal quadrants, so the repeat boundaries drift. The [card cuts](setup.py) follow visible spacing, starting at an elaborate branching form. Seventeen slots are a working division. A slot can contain multiple strokes or bodies, and two slots can look alike.

The earlier [visual records](../bystroushaak/readings.md) suggested the repeated band. I knew about competing divisions from [Bouchard, phase 41](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase41/RAPPORT.md) ([offline, Sources et unités](../bouchard-overlap/originals/voynich_phase41/RAPPORT.md)). Bouchard compared divisions and repeated positions across six readings. The starting choice of this band and a 17-slot layout is informed by that work. [Bystroushaak and RemoteFox](https://voynich.rfox.eu/site/d/remotefox/remotefox_analyza_kola.html#neighbouring-items-of-the-wheel-as-a-seam) ([offline](../bystroushaak/wheel-offline.html#neighbouring-items-of-the-wheel-as-a-seam), [text lines 647–654](../bystroushaak/wheel.txt)) compare the end of one group with the beginning of another across the rings. Our main test concerns successive shapes **within** groups on other pages. It does not adjudicate their specific claim. No outside transcription entered the matching or scoring.

I shuffled [three examples of each position](cards.png) and supplied no sequence or proposed interpretation to the running-text readers. Each of two separate AI readers per window marked visible matches, gaps and alternatives. The two sets are readings of the same pixels by the same model family. Their totals must never be added as independent observations. A further two readers got [the fourth repeat](sample.png). They recovered all 16 or 15 assessable links in clockwise order. [Reader 1](readings/sample1.txt) and [reader 2](readings/sample2.txt) differed over faint traces near x395. The control demonstrates recognisability in the same diagram. It cannot certify matches in connected writing.

Card labels are shuffled identifiers with no sound values. The observed sequence is [BDAMEHOINPFQCJKGL](order.txt). G and I overlap, so the main score accepts either slot for either reading. Slashes and vertical bars both break a run, as do missing or doubtful bodies. Repetitions of the same body are ineligible. In the first windows only 431 of 763 and 418 of 750 reader-marked bodies were confidently mapped, including the pooled shape. A question mark can cover a span. These fractions describe the records, not a census of signs.

## First eight pages, 24 line segments

[Unaltered readings](readings/) · [image windows](windows.png) · [calculations](results.txt)

|Reading|Eligible pairs|Ring neighbours|Mean for 100,000 shuffled orders|Shuffles tying or beating the ring|
|---|---:|---:|---:|---:|
|1|187|25|24.29|42.8%|
|2|169|21|22.25|45.0%|

Only three unordered pair types matched either way. The round plus crossed loop (E then H) accounted for 16 matches in each reading. Removing that pair left 9 or 5 hits, below shuffled means of 22.27 and 20.24. Across both readings the broad conclusion held when I ignored gaps, omitted G/I, kept them separate, accepted singly doubtful matches or measured distance around the ring. Shuffling followers within each page with start and end frequencies fixed gave 25.92 or 24.70 matches on average. The shuffles preserve frequent shapes. They cannot represent every possible alternative medieval design.

After scoring, I asked whether two guesses learned from the other seven pages would do better. For each page I trained on the opposite reader set on the remaining pages. Guessing by the preceding shape gave 125/187 or 116/169, against 82/187 or 71/169 for guesses based on overall frequency. The ring did particularly well on f47r, beating the learned guesses there. When all three early plant pages were withheld together it tied or trailed the learned guesses. [Exploratory design](followup.md) · [every fold](prediction.csv)

## Six new pages, 18 line segments

[Second design](fresh/design.md) · [window instructions](fresh/instructions.txt) · [image windows](fresh/windows.png) · [raw records](fresh/) · [page scores](fresh/prediction.csv) · [counts and shuffled comparisons](fresh/results.txt)

Using only the first eight pages to select guesses, I tested later lines on six more pages. The new passages still start at the left of the writing. Both sets of original readings contributed votes for training. A test case is a pair of distinguishable card shapes in a continuous run. The two guesses based on the preceding shape are the two most frequent followers of that shape in the training pairs, with ties broken by overall frequency and then shuffled card label. The frequency comparison guesses by overall follower frequency, excluding a repeat of the starting body. The ring gets both directions and sometimes up to four guesses because of the pooled G/I slots.

|Reading|Eligible|One step|Five steps|Overall frequency|Inactive slots removed|Based on preceding shape|
|---|---:|---:|---:|---:|---:|---:|
|1|182|38|28|51|66|112|
|2|170|35|27|43|55|102|

In both readings the preceding shape helped on every new page compared with overall frequency. The eligible pairs were selected after the readers saw both shapes. This is a lookup test on their records. Nobody reconstructed unseen strokes from a masked image. The readers assigned cards to 425 of 633 and 389 of 616 recorded bodies before requiring distinct neighbours and unbroken runs. They may also segment a common combination more consistently because they can see it in full.

- The intact order did better on these pages than the average shuffled order. Still, 19.6% and 22.0% of shuffled orders tied or beat it. All matches came from just two unordered pairs, A/D and E/H. On f79r the ring got 17 in both readings and beat frequency (13) but trailed the preceding-shape rule (21 and 20). On f40r it got none.
- Five steps in either direction was the best constant distance in training. Letting each shuffled order pick its own best distance on the same training pages yielded a tie or better test score for 78.2% and 80.0% of shuffles. The double loop followed by a descending hook is real enough to illustrate why this step looked interesting. In [f106v, line 6](fresh/106v.png), x730–805 and x919–990, y570–650 in the [original](../../images/190_106v_1006261.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006261)), compare the ends of two successive groups. Both readers recorded this pair six times across the three lines. A rule learnt directly from the first eight pages includes this follower.
- Dropping inactive slots gave the most favourable result for an alternative ring. It retained ten positions for nine shapes, DAEHOGFCKG, counting G/I twice. It beat the frequency rule overall, especially on f99r. Relative to shuffled orders shortened in the same way, 6.7% and 16.4% tied or beat it ([calculation](compression.py), [output](fresh/compression.txt)). This check was added after the scores. Neither reading clears the planned 5% threshold. Reader differences over joined low hooks affect this comparison.

**Judgment.** The text contains recurring local combinations. The order of this particular band is a poor general predictor of them. A stationary list of alternatives, a rule involving several bands, and other purposes remain possible. Reusable adjacent forms could also result from pen habits, components of a single sign, or a copying procedure. There is no evidence here for specific sounds, meaning, language or a cipher. A useful next test would hide complete groups in new passages before anyone labels them and compare the immediate context with information from several groups back.

## Reproduction and limits

The packet contains all readings, code and local links to [original images](locations.md). [SHA-256 register](sources.csv) covers the original sources. The comparative work already has project archives with [Bouchard’s source history](../bouchard-overlap/sources.csv) and [Bystroushaak’s source history](../bystroushaak/sources.csv). [Initial design hashes](design.sha256) and [new-page hashes](holdout.sha256) are local records, not external time stamps. The latter records the pre-import version of followup.py, preserved as [followup-locked.txt](followup-locked.txt). I added a main guard to followup.py so importing it for validation would not overwrite the exploratory output.

From this directory use Python 3 with NumPy and Pillow. The generated images are provided. To recreate them run strip.py, setup.py (capture standard output to origins.txt), then holdout.py. The font path in setup.py is macOS-specific. The angular map is a viewing aid, so check the TIFFs for individual marks. To reproduce the scores run score.py for results.txt, followup.py for prediction.csv, validate.py for fresh/results.txt and fresh/prediction.csv, and compression.py for fresh/compression.txt. In the text output a summary triple gives the observed score, shuffled mean and upper-tail fraction including ties (lower tail for distance), with the observed order included once among 100,000 draws. No new outside transcription, image service or network connection is needed.
