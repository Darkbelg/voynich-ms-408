# Do recurring pairs locate a split?

**Use the four closest positions to look for a division. Use the longer pair to find comparable passages where that division could fail.** On f17v the very same two facing sites have 56 px in one place and 4 px in another, and the longer copies point the wrong way at both intervals. A different case on f107r shows how to propose a space between groups never seen together. It works for one of two parallel groups there. This is a way to narrow the next comparison. It has not recovered an actual word or sentence.

These are numerical leads from edition 17. I made no new visual identifications. Widths measure the distance between the reading book's bounding boxes. Zero and negative widths include touching or overlapping boxes. A thin stroke, a descender or an illustration might change what the photographs show. All examples below were chosen after testing. The [photograph table](../../../../analysis/reading-book/evidence/join18/README.md#photographs) gives the underlying locations, using original pixel coordinates from the top left.

## An exact copy can favour the wrong split

* [f17v line 8](../../../../analysis/reading-book/index.html?divisions#34/34008011/0) has two occurrences of a descending loop followed by a double loop. The first is a tentative dot after 34008011, at 56 px. The four-site group around it has three complete copies in the training bands. All three are close, including 136068018 with a 1 px overlap. The next interval at 34008016 has just 4 px and the book leaves it open. Of the ten complete copies of those five positions, nine divide here. Keep the 56 px division. The two examples differ both before the descending loop and after the double loop.
* [f100r](../../../../analysis/reading-book/index.html?divisions#177/177005011/0) has the latter five positions twice, with the same preceding pocket. After 177005011 the boxes touch. After 177008014 the interval is 23 px. Compare 55 px at 47018008 on f24r. All three observations have the same location of the proposed cut relative to the five sites. Their disagreement could reflect registration, an omitted space or distinct groups. Compare the lower bodies in the photographs before resolving it.
* [f50v](../../../../analysis/reading-book/index.html?divisions#100/100001005/0). For another six sites, compare gaps after the second and third places. The readings give 22 then 2 px on f50v, −16 then 25 px on f81v and −1 then 29 px at 162043015–016. The copy on f43v has −24 then 3 px. A rule imposing the common 3 + 3 division would move the space on f50v by one position. This difference remains with book cuts and at 10 px. The four windows cease to qualify at 20 px because at least one exterior gap is then too narrow. [Examples](../../../../analysis/reading-book/evidence/join18/examples.tsv) · [Other copies, including those outside training](../../../../analysis/reading-book/evidence/join18/controls.tsv)
* The illustration comparison is sparse. At 15 px, 11 of 195 intervals between segments have a matching whole or corresponding split in training. Six favour a cut. [f47v](../../../../analysis/reading-book/index.html?divisions#94/94018019/0) has a seven-site sequence across a 163 px interruption. Its one uninterrupted training copy on f11v has 24 px in the corresponding position. Both sets of exterior neighbours differ. At 10 px an earlier interval of 13 px changes the left group. At 20 px the right exterior gap of 15 px on f11v falls short. Keep the tentative dot. See also the [earlier study of drawing interruptions](../../../../analysis/reading-book/evidence/fragments17/README.md).

## What the prediction measures

The [plan](../../../../analysis/reading-book/evidence/join18/plan.md) was written before extraction. I hid the central interval on each straight stretch, searching left and right for the first gap at least 15 px wide. Each side needed two sites or more, at most twelve sites together. I excluded uncertain signs including outside neighbours, intervals outside −25 to 150 px, detached, disrupted or uncertain rows, overlapping partial views and scans 129–130. I ignored the central width at a join of two segments. Those joins need separate inspection. All signs come from the reading book, including assigned tip variants, expanding G13 inside its one physical location and counting joined locations once. A missing tip assignment can still make two different forms appear alike.

I scored a split if the central interval reached the threshold. Alternative versions change all cuts together to 10 px, 20 px or the proposed book spaces. These versions have different sets of questions. Within each one, the prediction uses the majority over other bounded copies that are whole or split in this one place. I record shifted and multiple cuts separately. I also used the majority over the two or four facing signs without requiring the same exterior bounds, keeping the very same questions for scoring. Ties count half. Both faces and related views stay together under the [leaf rule](../../../../analysis/reading-book/evidence/switch14/predict.py). Each development band is tested against the other five development bands. The reused reserve is tested against all six.

| Reserve, 15 px | All eligible | Complete copies usable | Whole sequence correct | Two nearest correct | Four nearest correct |
|---|---:|---:|---:|---:|---:|
| Split | 1,679 | 289 | 226.5 | 220 | 234 |
| Close | 4,585 | 2,587 | 2,542 | 2,539 | 2,539.5 |

Only 17% of split targets had usable copies. The majority of answerable questions concern a close interval. When the two classes carry equal weight, the shares correct are as follows.

| Cut rule | Both classes combined, usable | Whole sequence | Two nearest | Four nearest |
|---|---:|---:|---:|---:|
| 15 px | 2,876 | 88.32% | 87.14% | 89.57% |
| Book | 3,769 | 94.21% | 93.70% | 95.12% |
| 10 px | 3,290 | 86.14% | 90.17% | 89.75% |
| 20 px | 2,200 | 84.00% | 84.72% | 87.24% |

The higher book agreement is partly circular because neighbouring forms already inform the proposed dots. In the 15 px comparison, restricting the exact copies to different neighbours on both outer sides gives 85.57% versus 87.40% for the four nearest. Excluding previous direct packet overlaps gives 87.37% versus 89.91%. Windows overlap, and common groups contribute many questions. Giving equal weight per distinct sequence and proposed split gives 93.44% versus 94.11% at 15 px. [All scores](../../../../analysis/reading-book/evidence/join18/scores.tsv) · [Alternative weights and subsets](../../../../analysis/reading-book/evidence/join18/adjusted.tsv)

## Exchanging the second group

Keep the lengths of both halves and both facing sites. Select two disjoint pairs on one scan with both halves differing. Ask whether training contains more original pairs than it does after exchanging the two right halves. The number of independent occurrences of each half is unchanged by construction. At 15 px the originals win 54 and lose 38 of 242 reserve comparisons, with 150 ties. Giving equal weight per scan gives just 50.35% credit. Requiring both inner sites on each side to match gives nine wins and nine losses. Excluding previous direct packets gives 22 wins and 22 losses. Counting all training occurrences gives 62 versus 63 overall. [Swaps](../../../../analysis/reading-book/evidence/join18/15-swap.tsv) · [Matched controls](../../../../analysis/reading-book/evidence/join18/checks.tsv)

[On f111v](../../../../analysis/reading-book/index.html?divisions#196/196013006/4) the left triples at 196013004 and 196027021 differ only at the assigned tall tip. The groups on the right differ beyond the first place. The pairs recur on f33v and f79r respectively, without either exchanged version in training. Inspect the unusual 113 px interval at 66005011. This was the only same-scan case at 15 px where a tip alone changed the left group and both actual pairs recurred to the exclusion of their alternatives. Among 55 such tip exchanges on different scans within the same development band there were 13 wins and 12 losses. [Full tip and reversal list](../../../../analysis/reading-book/evidence/join18/tips.tsv) · [Earlier check of tip readings](../../../../analysis/reading-book/evidence/carry17/tips/audit/README.md)

[On f107v](../../../../analysis/reading-book/index.html?divisions#192/192038007/0) the opposite happens at 192038007 and 192047029. Neither complete pair recurs in training, yet both exchanged pairs do, even while keeping the four nearest sites. Compare 190038014–024 and 204044011–021. The second actual pair also occurs at 146033023–033 on a reserve leaf. In [set 15-266](../../../../analysis/reading-book/evidence/join18/witnesses.tsv) each left half can be followed by either right half. Check the untyped heads and cup counts before treating these as repetitions.

## Can one infer an unobserved fourth pairing?

[Set 15-12](../../../../analysis/reading-book/evidence/join18/sets.tsv) holds the same four inside sites and the same preceding G54 in four passages. Only the first and sixth places vary. On f1v and f17v the first site is G2, on f108r and f82v it is G5. The last site alternates between G54 and G63 in each pair. The central widths are 35, 33, 35 and 21 px. All four cuts are tentative in the book. This supports inspecting a division between the third and fourth sites, and the preceding loop deserves a comparison of its own.

This search followed the first results. Among [all sets](../../../../analysis/reading-book/evidence/join18/sets.tsv) at 15 px that preserve the four nearest sites, 91 have all four combinations, 83 can be supported on four separate leaves, and 43 can also avoid sites in older direct packets. But [999 shuffles](../../../../analysis/reading-book/evidence/join18/random.tsv) exchanging right groups only within one scan while holding the lengths and the four facing sites fixed produced 98 complete sets on average, with the middle 95% from 82 to 114. At book spaces the corresponding totals are 290 versus 293. Overlapping rows mean this is a descriptive control. The number of complete sets gives no reason by itself to infer grammatical interchangeability.

For [missing combinations](../../../../analysis/reading-book/evidence/join18/missing.tsv) I required the two groups to occur separately in training with no complete pair or whole copy. A possible new division arises if each of the groups pairs with a substitute of the same length and same facing site, and the two substitutes also pair together. The completed set suggests a split in 68 reserve windows. Of those, 62 are wide. The four nearest signs score 58.5. In development the direction reverses, with 199 versus 205.5 out of 243. All of these trials follow selection. Of 23 reserve cases with the four inner signs kept constant, 21 have wide gaps, and all 23 already receive the same prediction from those four signs.

[On f107r](../../../../analysis/reading-book/index.html?divisions#191/191014013/0) the first six assigned sites agree across two groups of eight. At 191014013 there are 7 px. At 191039009 there are 35 px and the first four positions recur immediately. The nearest four predict a close interval both times. The alternatives predict both spaces. To check the second case compare 193025013–020, 194049013–020 and 150015010–017. For the first compare 193025013–020 with 198005012–019 and 140007017–024. The book has both dots tentative. This is a particularly useful opportunity to check if those 7 px reflect the lower strokes. There is no case here for a new sentence ending. [Tested windows](../../../../analysis/reading-book/evidence/join18/unmatched.tsv)

## Reproduction and limits

Earlier direct packet overlap includes the named locations in the [edition 15 audit](../../../../analysis/reading-book/evidence/unused16/rows.tsv), [edition 16 observations](../../../../analysis/reading-book/evidence/slot16/observations.tsv), [edition 17 observations](../../../../analysis/reading-book/evidence/carry17/observations.tsv) and the [five-page tip study](../../../../analysis/reading-book/evidence/carry17/tips/observations.tsv). The last flag uses the full indexed groups. A blank seen field means no shared location in those lists. It cannot exclude earlier masks, surrounding crops, the dictionary or other reviews. No leaf is claimed untouched.

The [source register](../../../../analysis/reading-book/evidence/join18/sources.tsv) records absolute offline locations, Yale URLs, institution, retrieval dates and checksums for all 188 scans used. The [second calculation](../../../../analysis/reading-book/evidence/join18/verify.py) reconstructs the eligible windows directly from the raw reading-book rows, confirms all widths, cuts, sequence totals, individual group frequencies and local votes on each rule and verifies the TIFF checksums. [Recount](../../../../analysis/reading-book/evidence/join18/verified.tsv) · [Question table](../../../../analysis/reading-book/evidence/join18/15-sites.tsv) · [Copies in compressed TSV](../../../../analysis/reading-book/evidence/join18/15-copies.tsv.gz) · [Book alternative](../../../../analysis/reading-book/evidence/join18/book-sites.tsv) · [Follow-up design](../../../../analysis/reading-book/evidence/join18/followup.md)

```sh
cd ./analysis/reading-book
python3 -B -m evidence.join18.test
python3 -B -m evidence.join18.followup
python3 -B -m evidence.join18.squares
python3 -B -m evidence.join18.randomize
python3 -B -m evidence.join18.missing
python3 -B -m evidence.join18.verify
```

## Photographs

Each row identifies both halves of an example. The rectangles use left, top, right, bottom coordinates. The full tables retain excluded training copies, shifts and previous direct exposures.

| Folio and Yale original | Ink range | Left rectangle | Right rectangle | Interval in px |
|---|---|---|---|---:|
| [f1v](../../../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077) | 938–943 | 948 2656 1085 2708 | 1120 2641 1218 2728 | 35 |
| [f11v](../../../../images/024_11v_1006097.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006097) | 24007014–24007020 | 1358 2268 1534 2378 | 1558 2275 1682 2362 | 24 |
| [f17v](../../../../images/034_17v_1006107.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006107) | 34008010–34008013 | 1205 1269 1264 1308 | 1320 1243 1392 1317 | 56 |
| [f17v](../../../../images/034_17v_1006107.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006107) | 34008014–34008018 | 1434 1246 1550 1297 | 1554 1216 1686 1280 | 4 |
| [f17v](../../../../images/034_17v_1006107.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006107) | 34018012–34018017 | 1248 2069 1357 2117 | 1390 2036 1486 2101 | 33 |
| [f24r](../../../../images/047_24r_1006120.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006120) | 47018006–47018010 | 700 1728 821 1768 | 876 1724 1024 1768 | 55 |
| [f33v](../../../../images/066_33v_1006139.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006139) | 66005009–66005014 | 1027 1062 1194 1133 | 1307 1069 1496 1171 | 113 |
| [f43v](../../../../images/086_43v_1006159.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006159) | 86010017–86010022 | 1496 926 1589 981 | 1592 902 1688 961 | 3 |
| [f47v](../../../../images/094_47v_1006167.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006167) | 94018016–94019003 | 1573 2723 1767 2822 | 1930 2736 2067 2794 | 163 |
| [f50v](../../../../images/100_50v_1006173.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006173) | 100001004–100001009 | 1002 376 1049 418 | 1071 362 1186 436 | 22 |
| [f75v](../../../../images/136_75v_1006209.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006209) | 136068017–136068020 | 2252 2843 2307 2894 | 2306 2833 2369 2894 | -1 |
| [f77v](../../../../images/140_77v_1006213.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006213) | 140007017–140007024 | 1466 1200 1596 1269 | 1617 1215 1760 1270 | 21 |
| [f79r](../../../../images/143_79r_1006216.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006216) | 143017023–143017028 | 1545 1270 1723 1332 | 1759 1276 1875 1324 | 36 |
| [f80v](../../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) | 146033023–146033033 | 1658 2433 1813 2518 | 1854 2439 2028 2526 | 41 |
| [f81v](../../../../images/148_81v_1006221.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006221) | 148001017–148001022 | 1459 422 1556 465 | 1581 385 1687 451 | 25 |
| [f82v](../../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223) | 150008004–150008009 | 1042 1060 1145 1121 | 1166 1058 1249 1109 | 21 |
| [f82v](../../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223) | 150015010–150015017 | 1265 1466 1382 1509 | 1410 1455 1530 1517 | 28 |
| [f88v and 89r](../../../../images/162_88v_and_89r_1006233.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006233) | 162043014–162043019 | 6568 2476 6678 2544 | 6707 2455 6836 2536 | 29 |
| [f100r](../../../../images/177_100r_1006248.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006248) | 177005009–177005013 | 650 2407 773 2465 | 773 2381 912 2454 | 0 |
| [f100r](../../../../images/177_100r_1006248.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006248) | 177008012–177008016 | 795 2628 910 2687 | 933 2616 1061 2670 | 23 |
| [f106v](../../../../images/190_106v_1006261.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006261) | 190038014–190038024 | 1031 2661 1209 2758 | 1238 2654 1414 2777 | 29 |
| [f107r](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262) | 191014010–191014017 | 730 988 853 1038 | 860 971 1000 1024 | 7 |
| [f107r](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262) | 191039006–191039013 | 572 2518 711 2575 | 746 2518 874 2571 | 35 |
| [f107v](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) | 192038003–192038013 | 690 2408 866 2511 | 906 2444 1098 2542 | 40 |
| [f107v](../../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) | 192047025–192047035 | 1428 3053 1597 3143 | 1612 3058 1808 3149 | 15 |
| [f108r](../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) | 193022006–193022011 | 545 1416 669 1500 | 704 1452 801 1523 | 35 |
| [f108r](../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) | 193025013–193025020 | 829 1640 950 1686 | 973 1640 1102 1700 | 23 |
| [f108v](../../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265) | 194049013–194049020 | 1235 2976 1370 3026 | 1390 2988 1511 3045 | 20 |
| [f111v](../../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267) | 196013004–196013009 | 811 842 976 893 | 993 854 1138 930 | 17 |
| [f111v](../../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267) | 196027021–196027026 | 1342 1615 1486 1676 | 1502 1645 1610 1683 | 16 |
| [f112v](../../../../images/198_112v_1006269.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006269) | 198005012–198005019 | 1593 472 1696 558 | 1713 501 1861 549 | 17 |
| [f115v](../../../../images/204_115v_1006275.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006275) | 204044011–204044021 | 1014 2960 1162 3060 | 1196 2959 1403 3046 | 34 |
