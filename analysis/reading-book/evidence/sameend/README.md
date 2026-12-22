# Can we supply the second ending from the first?

**Keep 186006056 open. Compare G296 and G2 there.** The [f104v opening in the book](../../../../analysis/reading-book/index.html#186/186006056/0) is on row 6 at x2450–2471 y495–522. The [existing review](../../../../analysis/dictionary/10-review/visual/symbols/current/held.tsv#L2624) leaves an open bowl unclassified and cautions against restoring G87. These counts give two additional comparisons, without resolving the ink. [Local f104v](../../../../images/186_104v_1006257.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006257)

Of 14 [open or tentative sites](../../../../analysis/reading-book/evidence/sameend/open.tsv) passing the alignment filter, only this one had at least two other training scans with the complete pair of recorded runs agreeing on a restoration and none disagreeing. The three training witnesses all have G296 here, as at 186006050 six sites earlier. The right run alone in eligible training pairs has that reading 116 times in 142. **The reserve supplies the counterexample.**

[Search the twelve locations without using recorded divisions](../../../../analysis/reading-book/evidence/sameend/witnesses.tsv) within eligible straight fragments. Five other copies have G296, one has G2. All six have their largest internal box interval after the sixth location, as on f104v. The sixth interval on f104v is 21 px. The following two comparison windows match all eleven remaining sites including variant tags.

* [f78v row 1](../../../../analysis/reading-book/index.html#142/142001043/0), window 142001034–045. The book has G296 at 142001043, x2499–2521 y347–367. [Local](../../../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215)
* [f113v row 45](../../../../analysis/reading-book/index.html#200/200045040/0), window 200045031–042. The book has G2 at 200045040, x1936–1987 y2867–2893. [Local](../../../../images/200_113v_1006271.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006271)

Even within a single scan, [f83r rows 16 and 23](../../../../analysis/reading-book/evidence/sameend/contrasts.tsv#L4-L5) begin with the same ten of eleven locations, including tags, when the ninth is masked. [151016009](../../../../analysis/reading-book/index.html#151/151016009/0) is assigned G2. [151023009](../../../../analysis/reading-book/index.html#151/151023009/0) is assigned G296, echoing the previous ending. These are index comparisons only. [Local f83r](../../../../images/151_83r_1006224.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006224)

## Does agreement transfer?

The [thirteen selected parallels](../../../../analysis/reading-book/evidence/insideentry/parallel.tsv) inspired the test. Exclude every window touching any of those locations. Take adjacent recorded runs of at least four sites apiece with different fourth sites from the end. For each target preserve the entire left group. Exchange right groups only among disjoint pairs on that scan with the same final left site by sign identity and the exact same right beginning except its last three sites. The exchange retains right length and the frequency of common endings within that context. Count exact three-site matches. Give each alternative equal weight per target, then each target equal weight within a scan, then scans equal weight. Percentages therefore differ from pooled totals.

| Sample | Scans | Actual matches | Expected count | Actual rate | Exchange rate | Difference in percentage points, 95% scan bootstrap |
|---|---:|---:|---:|---:|---:|---:|
| Development | 115 | 486/4,136 | 447.0 | 9.59% | 10.16% | −0.56 [−3.11, 1.61] |
| Reused reserve | 21 | 53/831 | 45.9 | 6.48% | 5.24% | 1.24 [−0.54, 3.00] |
| Development outside the 11 example scans | 106 | 393/3,462 | 359.7 | 9.11% | 9.77% | −0.67 [−3.50, 1.84] |
| Reserve outside the 11 example scans | 19 | 42/758 | 32.9 | 5.58% | 3.90% | 1.67 [−0.03, 3.43] |

A small excess in pooled counts does not reproduce under equal scan weighting. Restricting controls to five rows, keeping exact tags, removing repeated sites within each ending or dropping all examples of the original final pair still gives opposite signs between development and reserve. Six sites on each side regardless of gaps give +0.31 and −0.10 points. Restricting these to wide cuts gives +0.43 and −0.32. Requiring each group to be bounded by wide gaps gives −2.11 and +4.38. The original effect cannot safely supply a missing ending.

When the last two sites already agree and controls have the same two final sites on each side, agreement at the third site back shows +2.05 and +3.33 points. Only seven of the 44 reserve cases change the comparison with exchange. Copying succeeds 25 times against 37 for the most common matched alternative. In the main reserve comparison copying the whole ending gives 6.48% against 21.01% for that alternative. Split credit across tied modes.

For an [exploratory test on other scans](../../../../analysis/reading-book/evidence/sameend/masks.tsv), hide one site at a time from the final three positions when the two remaining sites agree. Within eligible pairs use other development bands for training, excluding all reserve scans. The most frequent completion of the right run alone scores 325.67/433 on reserve masks with a match, copying scores 261/433. Where they disagree and copying falls outside the most frequent alternatives, the comparison is 96 to 30 among 154. Even the stricter criterion used to nominate f104v succeeds just 24 times in 31 reserve masks, exactly matched by the simpler predictor. Masks reuse pairs. A photographic check of the target alongside the conflicting assignments is worthwhile. The counts give no translation or sign correction.

## Reproduce

Run these scripts with Python 3.10 or later in order.

```
python3 -B ./analysis/reading-book/evidence/sameend/test.py
python3 -B ./analysis/reading-book/evidence/sameend/follow.py
python3 -B ./analysis/reading-book/evidence/sameend/witnesses.py
```

[Initial plan](../../../../analysis/reading-book/evidence/sameend/plan.md) · [Follow-up](../../../../analysis/reading-book/evidence/sameend/follow-plan.md) · [Sites](../../../../analysis/reading-book/evidence/sameend/sites.tsv) · [Scans](../../../../analysis/reading-book/evidence/sameend/scans.tsv) · [Totals](../../../../analysis/reading-book/evidence/sameend/totals.tsv) · [Source records](../../../../analysis/dictionary/10-review/corpus/sources.csv)

The [tenth edition](../../../../analysis/reading-book/readings.js) SHA-256 is `cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210`. Follow the [common split](../../../../analysis/reading-book/evidence/design.md) omitting parts and 129–130. Use [book order](../../../../analysis/reading-book/evidence/model.py), count joined locations once with all parts, G13 expanded inside locations. Pool tags except where indicated. Restrict firm comparisons to straight lines within one fragment without flagged internal joins. Preserve doubtful spaces as run limits. For box tests use 20–150 px for wide and −25 to 19 px for internal intervals. Additional checks match row-edge position (margins), left length and its final two sites (inset) or both beginnings (bothheads). Resample scan differences 4,000 times. Overlapping comparisons and prior use of the reserve limit inference. In the mask table, zero means pooling the three positions, and absent predictions earn zero. The right-run baseline draws from eligible pairs, so the pool still requires an eligible left neighbour. No new visual judgments.
