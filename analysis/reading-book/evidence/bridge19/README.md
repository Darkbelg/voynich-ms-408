# How far left does the barred pair belong?

**Try five places on f5v and f44v, six on f22r.** Align them at the gap after the descending loop. The ring and shafts usually fit closely before the barred pair. On f22r a dropping head fits before the first ring too. This gives us a practical search span. The beginning does not reliably recover a missing ending. A short group following a closely written neighbour remains possible. None of these gaps establishes a sentence.

These are edition 18 readings and horizontal box gaps, without independent inspection of the photographs. A negative value means that horizontal extents overlap. The boxes do not establish contact. The [previous comparison](../../../../analysis/reading-book/evidence/restart18/README.md) supplied the pattern. All five continuous forward matches with this extension appear below. The first three were supplied in advance.

| Reading book and photographs | Proposed span through the loop | Pixels before span, before bar, after loop | Original box around span |
|---|---|---|---|
| [f5v](../../../../analysis/reading-book/index.html?divisions#12/12005021/0) · [Local](../../../../images/012_5v_1006085.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006085) | 12005017–021 | 22, −19, 27 | 1400 973 1591 1065 |
| [f22r](../../../../analysis/reading-book/index.html?divisions#43/43002016/0) · [Local](../../../../images/043_22r_1006116.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006116) | 43002011–016 | 31, −10, 34 | 817 507 1017 616 |
| [f44v](../../../../analysis/reading-book/index.html?divisions#88/88002024/0) · [Local](../../../../images/088_44v_1006161.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006161) | 88002020–024 | 39, −18, 21 | 1741 516 1930 591 |
| [f30v](../../../../analysis/reading-book/index.html?divisions#60/60003006/0) · [Local](../../../../images/060_30v_1006133.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006133) | 60003001–006, another barred pair first | edge, 7, 25 | 753 707 1041 801 |
| [f32v](../../../../analysis/reading-book/index.html?divisions#64/64014005/0) · [Local](../../../../images/064_32v_1006137.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006137) | 64014001–005 | edge, −6, 33 | 734 1507 934 1587 |

**Strongest exception.** On [f100v and 101r](../../../../analysis/reading-book/index.html?divisions#178/178017031/0) · [Local](../../../../images/178_100v_and_101r_1006249.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006249), 178017029–037 (4519 2370 4943 2443), the first ring and shafts are followed by 25 px, then **two** three-place copies with 27 px between them and 45 px after. This is the clearest reason to keep the shorter comparison. On f30v compare 60004015–022 (1644 723 2084 888) with the row above. At 60004020 the book has a double loop in place of the descending loop, then 34 px before a second double loop and the same arch ending.

## What the distances add

We looked up every bare barred pair followed by a ring in eligible runs without cutting at spaces. Among 714 followed by the descending loop, 89 also have a ring then tall pair immediately to the left. Broad means at least 15 px. Missing flanks stay out of the denominator.

* In all 44 forward matches the gap before the bar is broad in 31/43, the middle gap after the descending loop in 37/44, and the gap beyond the bowl in 28/29. In all 14 reverse matches the gap before the double loop is broad in only 4/10, the middle gap in 14/14 and the one after the descending loop in 8/14. A strong middle break can accompany a weak outer one.
* Of those 89, **1/89** have a broad gap before the bar and **66/87** after the loop. The same counts are 1 and 76 at 10 px, 1 and 55 at 20 px. Other tall pairs with a different assigned predecessor give 0/49 before the bar. Other assigned forms immediately before the bar give 394/525. Of the latter, 245/515 have two broad flanks and two narrow internal intervals around the three-place group.
* The dropping head at f22r helps locate the left edge. In all 35 copies with that head, 0/35 are broad between head and ring and 31/31 available gaps before the head are broad. Of 30 with both outside neighbours, 24 have all five inner intervals narrow and both flanks broad. This holds for 24 at 10 px and 18 at 20 px. With a different assigned predecessor, 24/39 gaps before the first ring are broad.
* **Local spacing explains much of this.** Compare other occurrences of each facing pair on the same scan, excluding the target intervals. We see 1 broad gap before the bar in 88 matched cases against 0.20 expected. After the loop we see 56 in 73 against 46.23. Requiring the same three-place ending and next form but no full ring-and-shafts extension leaves 37 in 44 against 34.35. This last control can include an unknown or missing predecessor. The matched sets differ.

[All intervals](../../../../analysis/reading-book/evidence/bridge19/gaps.tsv) · [Both flanks](../../../../analysis/reading-book/evidence/bridge19/edges.tsv) · [Facing pairs](../../../../analysis/reading-book/evidence/bridge19/facing.tsv). Offsets count from the bar at 0. Each gap precedes its numbered position. In the last table −20 means −2 after a different assigned predecessor, 30 means +3 with the additional three-place control. The expected count sums the control rate for each matched occurrence, with tall tips pooled.

## Can we predict the ending?

The most promising answer depended on **which tips had been reviewed**. The [earlier study](../../../../analysis/grounding/left-loop/method.md) deliberately sampled one ending. Of 237 assigned continuations after ring, shafts, bar and ring, 54 shafts came from its [supplement](../../../../analysis/grounding/left-loop/sites.tsv). All 54 continue with G63. Plain G3 usually means unreviewed. A model using the two preceding sites and every tip label scores 142/237 correct guesses against 89/237 with the bar and ring alone. Hiding **only** the supplementary tip labels reduces this to 87/237. Hiding all input G3 tip labels gives 89/237. Among reviewed cases, free tips and returns give the descending loop 2/32 and 2/36 times respectively.

Across scans with both kinds of opening, the descending loop appears more often after ring and shafts on 45 scans, less on 49, equally on five. Against other openings also ending in shafts, the counts are 25, 14 and 15. With the extra dropping head versus other known predecessors, the descending loop occurs 35/91 versus 39/108 times. [Matched contrasts](../../../../analysis/reading-book/evidence/bridge19/comparisons.tsv).

| Site hidden, all G3 input tips pooled | Cases | Correct with fixed context | Also one earlier site | Also two earlier sites | Reserve, fixed → two earlier |
|---|---:|---:|---:|---:|---:|
| Following the bar and ring | 1,821 | 615 | 583 | 593 | 96 → 99 of 314 |
| Following those two and the descending loop | 601 | 98 | 113 | 137 | 15 → 19 of 95 |
| Following those three and the double loop | 113 | 41 | 37 | 28 | 4 → 4 of 11 |

All three two-site extensions lost probability on the actual answers under the planned scoring rule. The middle row gains first choices but loses 242 bits overall. An [exploratory check with stronger smoothing](../../../../analysis/reading-book/evidence/bridge19/sensitivity.tsv) brings its first choices down to 103. For the first row, the first extra site gains 14.99 bits over 1,821 answers, both together gain 9.28 and neither changes the count correct. A fresh continuous assessment of upper tips irrespective of the ending would test the distinction more fairly. No sign or meaning can be restored on these results.

## Reproduce

[Plan](../../../../analysis/reading-book/evidence/bridge19/plan.md) · [Sites, boxes, exposures and both photo links](../../../../analysis/reading-book/evidence/bridge19/cases.tsv) · [Verified Yale source register](../../../../analysis/reading-book/evidence/bridge19/sources.tsv) · [Scores](../../../../analysis/reading-book/evidence/bridge19/scores.tsv)

```sh
cd ./analysis/reading-book
for step in collect extent facing predict shrink sources
do
    python3 -B -m "evidence.bridge19.$step" || exit 1
done
```

Edition 18 SHA-256 `bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d` or [restored edition 18](../../../../analysis/reading-book/evidence/carry/previous.py). Use [the previous eligibility and scan bands](../../../../analysis/reading-book/evidence/restart18/base.py). Count joins once, G13 expanded inside one site. Exclude unknown and tentative sites from required windows. Inputs stop at segment ends. The 2,239 anchors come from 178 scans. Prior exposure is extensive. Flagged rows have a narrative, packet, review, direct mention or crop in the [earlier screen](../../../../analysis/reading-book/evidence/fresh18/rows.tsv). Mask, buffer, adjacency, the edition 18 review strips and prior trials are recorded separately. No reserve is pristine. In particular, all six rows offered for new inspection had earlier masks. The second tall pair on f56r, [111008009](../../../../images/111_56r_1006184.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006184), 736 928 803 1010), belonged to the targeted supplement. The new comparison cannot count its tip label as an independent forecast.

[Predictions](../../../../analysis/reading-book/evidence/bridge19/predictions2.tsv) leave out the target band and reserve, including paired leaves. Score each exact answer with counts plus five observations distributed as the shorter prediction, initially uniform over 4,096 slots. Break ties by code. Column exact is 1 for full G3 tips, 0 for pooled, 2 for masking only the supplement. Compare gains with 999 answer shuffles within scan and shorter context at fixed out-of-band predictions. These are descriptive controls because folds share training examples and windows overlap. The pooled second predecessor beats only 650 of 999 rearrangements at the first target. The [third predecessor](../../../../analysis/reading-book/evidence/bridge19/predictions3.tsv), tip masking, facing controls and [smoothing check](../../../../analysis/reading-book/evidence/bridge19/shrink.py) are follow-ups. For smoothing, inner held-out bands select among 5, 25, 125, 625, 3,125 and effectively ignoring extra forms.
