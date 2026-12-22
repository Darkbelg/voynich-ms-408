# Ten readings on f115r

[Visual book](../index.html#203) · [Line edition](index.html) · [Short names](../groups.tsv) · [Earlier local readings](review.tsv) · [Current decisions](decisions.tsv) · [Independent observations](readers/ten.md)

All coordinates are original pixels on [f115r](../../../images/203_115r_1006274.tif) ([Yale 1006274](https://collections.library.yale.edu/download/tiff/1006274), [source record](README.md#source-and-reproduction)). The scan is the basis for the decisions. The index supplied the starting locations and leads to comparisons. Brackets mean tentative. The two unreadable passages and the unclassified join have distinct notes even though each displays as ?.

## The two endings

![The line 11 ending on the left and line 36 ending on the right, both at five times original size](endings.png)

**Use one group, G9 ▷, with optional suffixes.** In both examples the same sequence **●▼▼** precedes a curve rising from a low, heavy foot. The suffix records what happens at the upper left. Use **G9a** when a gap is visible and **G9b** when the contour appears closed. Leave the suffix off when the tip is unclear or has yet to be checked. These are the two tagged examples on f115r. See the [five comparisons tagged on other leaves](return-pairs.md). The brackets in the text refer to confidence in the G9 reading. They are independent of the suffix.

**Left, [203011047](index.html#20301110), G9a ▷.** A cup and two short slants precede a heavy foot. Its outer edge curves up, turns left and ends in the air near (1992,929). The [first index](../../dictionary/10-review/visual/readings/203.txt#L68) proposed G63 with a question mark. The [north reader](readers/north-check.md#L19) favoured G63 because of the short hook, while the [middle reader](readers/middle-check.md#L35) favoured G9. My earlier line edition already had tentative G9. The low join decides it for me. In G63 the arc meets the side of the foot above the bottom, as at 203008024.

**Right, [203036005](index.html#20303601), tentative G9b [▷].** A cup and two short slants again precede the rising curve. Near (336,2474) a fine line appears to complete the oval on the upper left. The second slant touches its base. The [earlier reading](../../dictionary/10-review/visual/readings/203.txt#L351) considered G63 or a round G87. A return carried to closure is my first choice, with a tall oval touching its neighbour still possible. The photograph cannot identify a writing error. Another passage where a gap separates the oval from those slants would strengthen the oval reading.

The [whole-run comparison](g9.md) locates two candidate repetitions for line 11 and twelve for line 36 under the combined G9 reading. The clearest comparison for line 36 is [an open return on f108v](g9-line36.png). Intermediate forms would support one variable return. A repeated gap before a distinct oval would count against that reading.

The crops start at (1902,890) and (254,2436). Each is 122 × 84 pixels, with a four-pixel gap before enlargement.

## Other decisions

| Ink | Location | Working reading and reason |
|---|---|---|
| [131218](index.html#24) | x918–958 y362–406 | **[★] G64**. Closed upper loop, lower bowl nearly meeting the stem. A separate touching cup is possible. |
| [203008024](index.html#20300805) | x1038–1077 y658–713 | **◈ G63**. The short curve meets the side near (1059,691). The fine diagonal continues up to the tail on line 7. |
| [203009002](index.html#20300901) | x294–350 y729–760 | **Unreadable.** Left cup and start of bar survive. The next complete cup begins near x345. Leave the intervening width open. |
| [203010002](index.html#20301001) | x299–356 y786–824 | **◆ G2 Bare**. Both feet survive along with the right end of the bar. The connection across the hole is unknown. |
| [203011002](index.html#20301101) | x285–330 y852–889 | **Unreadable.** No secure interior stroke. The first surviving slant is clipped. The placeholder does not imply a count of lost signs. |
| [203022038](index.html#20302209) | x1675–1713 y1570–1597 | **Unclassified.** A familiar open cup sits on a long bar extending left beneath the uprights to a triangular head. Only the left upright clearly projects below. I withdrew the separate ● reading. Keep this arrangement available for comparison before proposing a new sign or a scribal slip. |
| [203041008](index.html#20304102) | x496–538 y2828–2883 | **[✚] G75**, partly unreadable. The angular head and descending right curve survive to the rim. The tail's endpoint is uncertain. |
| [203042006](index.html#20304202) | x410–455 y2889–2947 | **□ G54**. The surviving heavy diagonal and thin lower-left branch match the fork on the line above. The upper loop is a reconstruction. |

## Rechecking 203009002

The [word table](../../dictionary/10-review/visual/symbols/words.tsv#L39815) includes 41,196 manuscript runs across 204 scans. It contains 39,022 complete candidates, of which 34,453 have comparable symbol sequences. Another 2,147 runs are held and 27 are diagram marks. The target is held. A complete inventory of runs still leaves uncertain signs and gaps.

![Line 9, f85r, f108r and line 4, in reading order](word-comparison.png)

I tested the recorded ends **★ … ●★✦▼▼▷** within each run, allowing any length in the hole. Only G13 was expanded using the recorded number of guides. No other run matches both ends. The closest same-page lead is [line 4](index.html#38), bottom right, with one fewer slant. The two off-page leads have an unresolved initial mark. Neither shows a secure matching pair of loops there. A visible bar after an uncertain initial cannot supply the missing ink on f115r.

Re-run `python3 recheck.py` when the [word table](../../dictionary/10-review/visual/symbols/README.md) changes. Inspect any new matches on the photographs before supplying a reading. The plate shows 296 × 154 pixel windows at twice their original size.

| Position | Source and run | Crop origin |
|---|---|---|
| Upper left | [115r, 20300901](index.html#20300901) | 234,674 |
| Upper right | [85r](../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006228) · [15502601](../../dictionary/10-review/visual/symbols/words.tsv#L23122) | 286,1940 |
| Lower left | [108r](../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) · [19300401](../../dictionary/10-review/visual/symbols/words.tsv#L34463) | 352,347 |
| Lower right | [115r, 38](index.html#38) | 229,351 |

## Further checks

The [comparison plate](review-comparisons.png) preserves context around the selected runs. Each window is 249 × 158 pixels, enlarged twice. The six-pixel gutters on both plates precede enlargement. [Source records](../../dictionary/10-review/corpus/sources.csv) list institution, file, URL, retrieval date, archive and SHA-256 on line scan number plus one. I verified the eleven TIFFs against that manifest.

| Row | Left | Centre | Right |
|---|---|---|---|
| 1 | [115r, line 22](index.html#20302209) at 1563,1502 | [80v](../../../images/146_80v_1006219.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006219) at 1937,2692 | [104r](../../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256) at 1027,2718 |
| 2 | [107v](../../../images/192_107v_1006263.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006263) at 1902,1875 | [115r, line 11](index.html#20301110) at 1811,857 | [105v](../../../images/188_105v_1006259.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006259) at 1469,207 |
| 3 | [107r](../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262) at 891,3060 | [115r, line 36](index.html#20303601) at 219,2398 | [108v](../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265) at 1376,671 |
| 4 | [116r](../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276) at 1810,814 | [115r, line 41](index.html#20304102) at 329,2759 | [116r](../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276) at 750,2825 |
| 5 | [115r, line 42](index.html#20304202) at 340,2841 | [114v](../../../images/202_114v_1006273.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006273) at 2296,242 | [115r, line 44](index.html#20304402) at 422,3012 |

The first four crops compare the long link with three indexed ◇◣✚ sequences. The latter retain more of a distinct left cup under the stems. A repeated triangular head with a continuous bar, only one projecting stem and the right cup would justify revisiting the unusual line 22 form. These decisions let us compare G9 endings while retaining the closure difference. They establish no letter or sound values.
