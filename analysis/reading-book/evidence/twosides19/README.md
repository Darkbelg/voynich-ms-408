# Does one group tell us which line comes next?

**I would leave the sentence divisions open.** The neighbour test can recover some authentic pairings within lines. It cannot reliably distinguish ordinary turns from those facing margin stars. The stars remain useful candidates for entry openings. An entry could contain several sentences.

## Two turns to inspect

On [f104r · local](../../../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256) · [record](../../../../analysis/reading-book/evidence/twosides19/sources.tsv#L174), keep the two endings fixed and exchange the openings. The site numbers and box coordinates below come from the book. This numerical study made no new visual identifications.

| Turn | Closing group and original box | Opening group and original box | Mean star centre |
|---|---|---|---|
| [4–5](../../../../analysis/reading-book/index.html?divisions#185/185004035/0) | 185004033–035 (1568,360)–(1680,423) | 185005001–005 (378,465)–(552,555) | (279,515) |
| [21–22](../../../../analysis/reading-book/index.html?divisions#185/185021025/0) | 185021022–025 (1286,1566)–(1499,1620) | 185022001–006 (404,1582)–(617,1685) | (315,1656) |

Both ways of cutting groups give the same four groups here. Yet the preference learned at [15 px](../../../../analysis/reading-book/evidence/twosides19/px-turns.tsv#L325) favours exchanging the openings (actual minus exchanged −0.240). The [book-trained score](../../../../analysis/reading-book/evidence/twosides19/book-turns.tsv#L806) favours keeping them (+0.451). Hide the sites facing the turn and both scores tie by construction. The two endings have matching assignments in the only remaining positions used on the left, first and penultimate. I selected these turns before scoring, after screening which rows had been in earlier photograph packets. All 18 sites had already appeared in numerical masking tests.

## How often did the authentic order win?

Each scan has equal weight. Ties count half. Both kinds of turn must have an exchange on that scan. The intervals resample physical leaves together 5,000 times and do not account for uncertainty in segmentation or fitting.

| Divisions | Scans / leaves | Unmarked | Starred | Unmarked minus starred, points (95% interval) |
|---|---|---|---|---|
| 15 px | 12 / 8 | 48.5% in 428 exchanges | 53.6% in 33 | −5.1 (−28.6 to +19.7) |
| Book | 17 / 11 | 47.4% in 1,278 | 43.4% in 88 | +3.9 (−11.5 to +19.8) |

* **Inside a line** actual pairs win 56.1% at 15 px and 57.4% with book divisions across 185 scans. On [identically matched row pairs](../../../../analysis/reading-book/evidence/twosides19/interior.tsv), compare immediate neighbours against skipping one eligible group. The result is 54.5% against 50.6% on 172 scans and 57.3% against 48.6% on 182. Removing both facing sites reduces those leads to 2.1 and 3.1 points. Both intervals then include zero. The book spaces themselves use adjacency evidence, so the apparent improvement has no independent status.
* **Outside the 21 star-study scans** all eligible turns together give 49.9% across 151 scans at 15 px and 50.7% across 154 with book divisions. This set can include entry boundaries. On the 21 scans, even the strongest interior result (60.7% with book divisions) fails to transfer reliably to unmarked turns. Position-specific writing conventions could erase an otherwise real link.
* **The strongest contrary result** comes from omitting the two facing sites. With book divisions, authentic pairs score 50.3% at unmarked turns and 30.7% at stars. Seven of the 17 scans have just one star exchange. Six lose it. In the [follow-up](../../../../analysis/reading-book/evidence/twosides19/sensitivity.tsv) requiring three star exchanges, this becomes 52.1% against 46.5% (difference −1.2 to +16.6 points). At 15 px the original hidden contrast is 49.8% against 43.2% (−12.6 to +24.2 points). Some sensitivity checks favour the contrast, including the 15 px minimum-three check. Only 16 starred exchanges retain the exact four groups across both rules. They give opposite preferences with the full features. I would need a stable difference and successful recovery of ordinary continuations before using this to mark sentences.
* **Scarcity matters.** Among 299 recorded stars, 192 survive [alignment](../../../../analysis/reading-book/evidence/twosides19/alignment.tsv). Usable groups remain at 53 and 75 turns respectively, including 22 and 35 following rows with less than 15% blank. Only 36 and 62 starred turns contribute to the main comparisons. Requiring exactly matching lengths on both sides leaves two and nine starred exchanges. The [full-line control](../../../../analysis/reading-book/evidence/twosides19/scores.tsv) has five and 31.

## What was measured

The [earlier exchange study](../../../../analysis/reading-book/evidence/linkage/README.md) already found weak transfer across turns. Here the [plan](../../../../analysis/reading-book/evidence/twosides19/plan.md) changes both the source of training pairs and the test for an entry. Within four consecutive groups A B C D, learn which features favour B–C and A–D over A–C and B–D. Both alternatives keep identical left and right material in forward order and cover four steps in total. A preference could reflect alternation or avoidance two groups apart as well as a local connection. At test time trade openings at disjoint turns of the same kind on one scan, with differences of at most two physical sites per group. These exchanges reuse groups. The interior comparison performs the same trade across two different rows.

Use the [two readers’ margin coordinates](../../../../analysis/blocks/tests/stars.tsv) separately. Require all six row estimates to agree within the distance and lead limits. Each reader column in the alignment table gives nearest row, distance, runner-up row and lead in pixels. An ambiguous star removes both nearest alternatives under every method. Unmarked means no retained or ambiguous candidate there. A missed star could remain. As the [earlier correction](../../../../analysis/reading-book/evidence/succession/README.md) explains, selecting stars by previous line length would prejudice this test. No trial stop or short line is required. All selections still depend on the book’s straight-line layout and site assignments.

Use edition 18, count joined locations once and retain tags and expanded G13 within one physical site. Unknown and tentative assignments are excluded in scored groups. A proposed join stays joined in book mode even if marked open. The skipped group must also meet eligibility. Exclude the tested [leaf band](../../../../analysis/reading-book/evidence/switch14/predict.py) and the reused reserve from learning. Every eligible starred pair touches a [previously masked site](../../../../analysis/reading-book/evidence/fresh18/sites.tsv). The recorded packet screen includes that audit, [restart18](../../../../analysis/reading-book/evidence/restart18/observations.tsv) and [doublerow18](../../../../analysis/reading-book/evidence/doublerow18/observations.tsv). It flags 16 of 53 and 21 of 75 starred turns. It cannot capture everything earlier readers saw.

## Reproduce

Run in order. The first command after changing folders verifies [local Yale originals with URLs, dates and checksums](../../../../analysis/reading-book/evidence/twosides19/sources.tsv). If the [book](../../../../analysis/reading-book/readings.js) changes, [input loading](../../../../analysis/reading-book/evidence/twosides19/base.py) requests edition 18 from the [archive](../../../../analysis/reading-book/evidence/carry/previous.py).

```sh
cd ./analysis/reading-book
python3 -m evidence.twosides19.base
python3 -m evidence.twosides19.test
python3 -m evidence.twosides19.follow
```

[15 px cases](../../../../analysis/reading-book/evidence/twosides19/px-cases.tsv) · [Book cases](../../../../analysis/reading-book/evidence/twosides19/book-cases.tsv) · [Scoring](../../../../analysis/reading-book/evidence/twosides19/test.py) · [Per scan](../../../../analysis/reading-book/evidence/twosides19/scans.tsv) · [Follow-up design](../../../../analysis/reading-book/evidence/twosides19/follow.md) · [Follow-up code](../../../../analysis/reading-book/evidence/twosides19/follow.py)
