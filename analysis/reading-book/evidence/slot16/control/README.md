# Does one sign explain the recovery gain?

**Use the sign at the disputed boundary as the first control.** The whole-group rule loses to this control on the reused reserve. The three test faces show no advantage for whole groups either. Knowing which side usually takes a sign helps restore a hidden stretch. It does not yet tell us which units are words.

This is a follow-up to the [attachment test](../../../../../analysis/reading-book/evidence/slot16/plan.md), conceived after seeing the aggregate results. The test faces had earlier numerical and inventory work. None contributed training examples. The [training counts](../../../../../analysis/reading-book/evidence/slot16/control/train.tsv) come from 13,299 eligible cases on other leaves. These counts describe the selected cases with one nearby gap of at least 15 px, not the unconditional frequency of a form in the manuscript. G13 is expanded within a single location and tags are retained.

## Two different questions

**Where is the wider gap?** On 2,912 reserve cases, choosing the majority side for the mobile site X gives 2,739 correct. Comparing frequencies of the two complete groups gives 2,725.5. Comparing adjacent pairs on both sides gives 2,855.5. On 64 cases from f7r, f8v and f28r the respective scores are 61, 60.5 and 64. Both readers agreed with the gap classification on both sides for 48 of these. The other 16 lack that double confirmation. Here all forms are visible. A tie counts half.

**Can we restore the hidden side?** Hide all the sites to one side of X inside the chosen span. Supply the number of hidden sites and their combined width. Choose whether X belongs to the hidden group by its majority side alone, or by X and its immediate visible neighbour, falling back to X for ties. Count the most frequent eligible completion under that division. On a tie for X average the two scores. Exact completion receives reciprocal credit for ties at the top and zero for absent answers. Pooled frequency adds both counts. Joint maximizes the product of the visible group count plus one half and the completion count. The latter three columns all use the same candidate pools.

| Test | Masks | Pooled | X alone | X and one neighbour | Joint |
|---|---:|---:|---:|---:|---:|
| Reserve | 5824 | 535 | 982.51 | 993.91 | 922.88 |
| Reserve, one per hidden span | 4941 | 462 | 913.01 | 921.41 | 852.38 |
| Reserve, first per row | 480 | 50.5 | 62.5 | 64.5 | 64.5 |
| Reserve, first and last supplied | 4190 | 2064.75 | 1988.92 | 1992.92 | 2055.92 |
| Three test faces | 128 | 16 | 17 | 16 | 16 |
| Three faces, one per hidden span | 118 | 16 | 17 | 16 | 16 |
| Three faces, spans absent from the earlier mask list | 75 | 11 | 12 | 11 | 11 |
| Three faces, first and last supplied | 68 | 28.5 | 27.5 | 28.5 | 28.5 |

The first case per row always hides the right side when both directions are included. Separate leftward and rightward results are in the [scores](../../../../../analysis/reading-book/evidence/slot16/control/scores.tsv). Repeated masks and overlapping spans mean the rows above are dependent. On all reserve masks joint beats the single-neighbour control on zero of 13 leaf groups, loses on nine and ties on four. When X and the neighbour change the decision, the neighbour predicts 226 of 291 cuts against 65.5 for X. This shrinks to 5 against 4 on nine strip questions.

Two qualifications matter. With the ends supplied we require two different candidates in the combined pool. The fixed choice of side sometimes leaves no compatible candidate. Allowing X to switch to the other pool only when its preferred pool is empty raises its score to 2058.92, slightly above joint, still below pooled frequency. On the 282 reserve masks where all four whole units are attested, joint scores 71 against 68 for X. Immediate neighbours of the hidden stretch score 85.64 there. That subset is defined using the hidden answer, so it cannot direct a blind reading.

## Where the neighbour changes the answer

These examples were selected from the [trial results](../../../../../analysis/reading-book/evidence/slot16/control/trials.tsv) after scoring. Distances are the independent readers’ reported measurements from the [paired observations](../../../../../analysis/reading-book/evidence/slot16/observations.tsv). Form identities are edition 15 assignments.

* [f28r offline](../../../../../images/055_28r_1006128.tif) and [Yale original](https://collections.library.yale.edu/download/tiff/1006128), row 9, ink 55017010, box 815 1118 848 1169. G75 usually takes the gap after it, 3,305 against 223. When the preceding site also carries G75, all 81 training cases put the gap before the second. Readers gave 35–36 px before and 10–11 after. This reverses the simple prediction. Even so, the contextual model fails to recover either hidden stretch exactly.
* On the same face, row 5, ink 55009004, box 564 819 588 845, G87 usually has the gap before it, 1,425 against 135. After G5 this switches to two before against 11 after. Readers gave 12–13 px before and 32 after.
* [f8v offline](../../../../../images/018_8v_1006091.tif) and [Yale original](https://collections.library.yale.edu/download/tiff/1006091), row 6, ink 18013007, box 1838 906 1870 947. When G3 follows G75, training favours a gap before G75 by 171 to 126. Here readers gave 13–14 px before and 21 after, with one reader calling even the latter doubtful. X alone restores the two hidden sites on the left. The neighbour rule misses them.

## Reproduction

Run `python3 -B -m evidence.slot16.control.test` from [the reading book](../../../../../analysis/reading-book). The [script](../../../../../analysis/reading-book/evidence/slot16/control/test.py) reconstructs the edition 15 training pools and checks the published pooled, single-cut and joint scores for every external question with and without supplied ends. It uses the [original question set](../../../../../analysis/reading-book/evidence/slot16/answers.tsv) and [earlier masks](../../../../../analysis/reading-book/evidence/unused16/masks.tsv). See the [source manifest](../../../../../analysis/reading-book/evidence/slot16/sources.tsv) for retrieval dates and checksums. No new visual readings were made for this control.

Each attachment appears twice in the combined raw results, once per direction. The two full-context cut columns use both sides and cannot guide the masked test. The cut_joint column uses the highest-scoring candidate on each side under the joint rule. The oracle column ranks completions under the measured split. It can lose to an incorrect split if the same hidden signs are more frequent in a different grouping. The up, down and mean columns compare joint completion credit with the named control per leaf group, averaging within each group first.
