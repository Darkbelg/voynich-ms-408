# Canister inscriptions on the plant pages

22 December 2026 · [Illustrated comparisons](index.html#words-V44) · [Ink numbers, coordinates and links](plant-words.tsv) · [Source photographs, original URLs and checksums](../../grounding/sources.tsv) · [L3, L6, L9, I11 and I14](../../../HYPOTHESES.md#ranked-assumptions)

The ten V44 matches locate passages for reading. They do not yet identify a plant, ingredient or preparation. A label following the same drawing with changed neighbours would support a plant name. A return with the same combination despite a change of vessel would favour a preparation. The [nine reviewed picture pairs](../../claim-review/REPORT.md#L105) give no full inscription repeated on the page of the paired drawing. Some lack a usable inscription altogether.

| Source beside the drawing | Whole occurrences on plant panels | Qualification |
|---|---:|---|
| [V02](index.html#words-V02) | 6 on 6 | The line nearly touches F006. |
| [V11](index.html#words-V11) | 4 on 4 | The lower line beside the green point. All four targets have uncertain spacing. |
| [V13](index.html#words-V13) | 1 on f5r | Upper line only. Zero separate slants within G13. Both gaps on f5r are uncertain. |
| [V44](index.html#words-V44) | 10 on 8 | Working name under L9. Three have clear spaces on both sides. |

The four are exterior inscriptions. No completely classified line inside a canister yielded a whole run on these panels. [V22](index.html#words-V22) could match f51r if its first position is G75. [Its plant comparison points to f96v](../../translation/vessels/README.md#L16). The other incomplete candidates are V24, V27 and V41. Only one or two groups constrain each V41 line. [V18](index.html#words-V18) contributes only its final composite group, so its 13 hits cannot identify the complete inscription.

## V02 second sign

[What might the word mean? Compare the Vienna and Rome manuscripts and the second passage on f88r.](v02-meaning.md)

![Second signs from f48v, f95v1 and f88r in that order](v02-second.png)

From left to right, the same enlargement of three ordinary Yale photographs. The [two plant passages](plant-words.tsv#L6) were selected from the broad matches. The [dictionary](../../dictionary/10-review/visual/g3/README.md) judges the left loop separately from the right.

* [f48v line 9](../../reading-book/index.html#96/96020007/0), ink 96020007, [scan 96](../../../images/096_48v_1006169.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006169)), x2074–2128 y1122–1173. The left loop surrounds a pale centre. A thin line approaches from above. The right arch ends in a short hook.
* [f95v1 line 4](../../reading-book/index.html#172/172004021/0), ink 172004021, [scan 172](../../../images/172_95v_1006243.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006243)), x1326–1398 y658–717. The left loop is thicker and more angular. The right hook curls further inward, leaving a gap.
* [Beside V02 on f88r](../../reading-book/index.html#161/161107002/0), ink 161107002, [scan 161](../../../images/161_88r_1037112.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1037112)), x540–599 y1318–1391. I see a large pale centre on the right. The left projection is filled, so I cannot confirm the same left loop.

Two independent readers checked the two plant passages with the illustrated guide. Reader A saw a free right tip on f48v and an inward curl on f95v1. Reader B saw a possible fine return on f48v and a gap on f95v1. Both saw two separate feet, a high connecting bar and a left loop on each. I favour G3b for both plant examples. Uncertainty about the right edge remains. The visual book retains G3 at all three locations. A repeated contrast in otherwise comparable passages could justify separating the right tips. Neither plant passage establishes an exact copy of the inscription beside V02.

## V44 in the photographs

The [working name](../../reading-book/index.html#182/182101001/0) on [f102v1](../../../images/182_102v_part_1006253.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006253)), x637–785 y684–777, has a short projection above the left shaft. My closest clearly separated comparison is [f48r line 5](../../reading-book/index.html#95/95005010/0), [scan 95](../../../images/095_48r_1006168.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006168)), x599–741 y556–638. The angled tip appears free. Compare [f87r line 9](../../reading-book/index.html#159/159009009/0), x915–1115 y1050–1168, with a triangular left loop. These agree as broad groups. Whether that difference matters is open.

Two readers worked separately on different portions of the [earlier list](../../rescan/shared/occurrences.tsv#L7036) from ordinary Yale scans with the illustrated guides. They did not receive the proposed sign sequence. Their observations do not change the visual book.

* Reader A saw the same six broad groups on f31v, f41v twice and f43v twice. The tall sign had a free tip on f31v, a loop and then a probable free tip on f41v, and a free tip then a loop on f43v. The lower f41v opening is partly open. G64 has an open upper curve on f43v line 2. No clear large gap preceded G64.
* Reader B saw a short free tip on f48r and f50r, a triangular left eye on f48v and f87r, and an uncertain tip on f65v. On f65v the left shaft, cup and final descent are faint. Gaps before G64 were estimated at 5–13 pixels. Clear outer spacing on f65v does not resolve its ink.

On [f43v line 2](../../reading-book/index.html#86/86002027/0), the V44 sequence and [V02 sequence](../../reading-book/index.html#86/86002036/0) stand one indexed run apart. The page carries two plant drawings. None of V44’s five first choices for the [main plant part](../../visualize-roots/top-five.tsv#L1418) occurs among its eight text matches. F234’s fourth choice, H087 on f43v, is weak. The [F234 and F235 labels](../../translation/labels/register.tsv#L232) also illustrate the risk of assigning this shared sequence to one plant by position alone.

## Reproduction

Run `python3 analysis/vessel-comparison/labels/build.py` from the project root. [The panel selection](../../rescan/shared/panels.tsv) identifies 129 folios or panels with 134 large drawings. The [comparison](plant_words.py) filters [the whole-run search](occurrences.py) by the book’s panel membership, including only the plant side of mixed scan 164. G13 expands here as in the [vessel search](../../translation/vessels/methods.md). Variants are pooled. Unknown source positions can match one classified group. The table retains supplementary plant-side and prose candidates for audit. The filters count only the lines displayed beside canisters. The position links start at the first ink of each run, and the boxes are in original photograph pixels.
