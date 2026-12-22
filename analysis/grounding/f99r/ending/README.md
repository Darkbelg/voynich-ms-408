# The end of run 8101004 on f41r

[Compare the three endings](index.html) · [Visual book](../../../parallel/index.html#81/0/81010022/2) · [Original context](target.png) · [Enlarged run](zoom.png) · [Root comparison](../index.html)

I read the ending as **✦ [▼] ▷**. This is the one-slant form of G13. Its parts describe the shape and leave the number of letters open. The [first reading](../../../dictionary/10-review/visual/readings/081.txt) put the last patch under G63. The [original check of segment 10, run 4](../../../dictionary/10-review/visual/checks/081.md) already left the count of free slopes unresolved. I carried G63 into the earlier comparison while focusing on the third position. That made f41r look too close to f99r.

The run occupies x2034–2208 y535–593 in the ordinary Yale scan. The crop includes the full right edge of the curve and clear space beyond it. The [arch](../../../parallel/index.html#81/0/81010021/1) at x2128–2162 has a descending right leg. Past that leg a small dark mark slopes down to the right at x2165–2180 y555–569. The following dip appears continuous with a shallow bottom and the rising right side. The [return](../../../parallel/index.html#81/0/81010022/3) reaches back to the left above both dips, open at the tip. I count the first dip as a likely slant and the second as the foot of the return. The low contact is faint enough that both might belong to one uneven base. That would give zero intervening slants. A G63 reading would require a rising link high on the foot, as on f99r. I cannot see that here.

Two fresh readers described the same ten unlabelled windows before comparison with the key. [Reader A](reader-a.md) favoured one slant in window 05. [Reader B](reader-b.md) allowed one or zero. Both distinguished the high link in 04. These independent descriptions use the same photographs. Window 08 shows why a long overhang alone cannot decide the count. The right leg of the preceding arch can look like a slant.

| Window | Original colour scan | Area in original pixels | Use |
|---|---|---|---|
| [05](packet/05.png) | [f41r](../../../../images/081_41r_1006154.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006154) | x2046–2326 y466–638 | 81010021 and 81010022 |
| [09](packet/09.png) | [f16r](../../../../images/031_16r_1006104.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006104) | x678–958 y974–1146 | [31010008](../../../parallel/index.html#31/0/31010008/2), one slant in the book key |
| [04](packet/04.png) | [f99r](../../../../images/175_99r_1006246.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006246) | x675–955 y90–262 | [175103005](../../../parallel/index.html#175/0/175103005), high link |
| [08](packet/08.png) | [f42r](../../../../images/083_42r_1006156.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006156) | x1290–1570 y1333–1505 | [83009018](../../../parallel/index.html#83/0/83009018), no separate slant |

[Source records and checksums](../../sources.tsv) · [All window centres and crop command](packet.sh)

## Checking the change

The book preserves the raw index and both ink numbers. In the separate view, the tentative flag applies only to ▼. In the combined view it applies to ⚀. The [updated search](../words.tsv) masks tentative components. Compared with the archived search, the only removed row is f41r for seed 17510301. The other seven one-substitution rows and the exact indexed match on f33v remain. The root resemblance is still worth checking independently of the inscription.

Run `bash packet.sh` here to reproduce the ten windows. Run `python3 check_words.py` and `python3 verify.py` one directory up to refresh the cards and check the links. From analysis/parallel, `sha256sum --quiet -c ../grounding/f99r/ending/source-files.sha256` checks the unchanged underlying data.

The earlier [locked study](../../method.md) used the pre-correction book and viewer. Its original checksums still refer to that version. Run `python3 replay.py` here to verify the two archived files in [previous](previous/) and reproduce the locked scores in a temporary directory. The [archived search and comparison files](previous/f99r.tar.gz) retain their original paths relative to the f99r directory.
