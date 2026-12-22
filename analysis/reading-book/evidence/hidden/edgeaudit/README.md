# Do position errors explain the boundary scores?

Longer context recovers a few more clear gaps than the immediate pair, even under tighter alignment. It gives no consistent improvement in recovering both ends and every interior interval of a group. This helps locate possible separations but establishes no word or reading.

The [independent recount](../../../../../analysis/reading-book/evidence/hidden/edgeaudit/audit.py) reproduces the 448 primary [observations](../../../../../analysis/reading-book/evidence/hidden/observations.tsv), including the adjacency flags, the primary [unmatched reports](../../../../../analysis/reading-book/evidence/hidden/unmatched.tsv) and all 15 [score rows](../../../../../analysis/reading-book/evidence/hidden/edges.tsv). It uses the two reports for each of 16 lines and [frozen predictions](../../../../../analysis/reading-book/evidence/hidden/sites.tsv). No photographs were reread. G13 is expanded for alignment, counted once per physical site. The gap after a composite uses its final part and the first part of the next site.

Of 432 internal gaps, the readers agreed on 84 clear and 282 close. At least one alignment failed at 37. Another 26 involved doubt. The only direct clear versus close conflicts follow inks 87009014, 101007013 and 101008019. The old and trial cuts coincide at all 432 positions.

The first filter keeps an aligned gap only if each reader's body start is within 15 px of the book box start for **both** adjacent parts. The second also requires the same individual base as the book on each side, accepting bracketed assignments and ignoring tip variants. Unknown and combined readings fail this test. These filters select easier comparisons and can exclude genuine overhangs.

Each cell gives clear gaps found, false cuts, and exact groups, in that order. Groups require two consecutive agreed clear gaps with only agreed close intervals between.

| Filter | Clear / close / groups | Pair | Longer context | Old and trial | Width ≥20 px |
|---|---|---|---|---|---|
| Original | 84 / 282 / 44 | 66 / 8 / 28 | 70 / 6 / 28 | 74 / 0 / 32 | 56 / 0 / 15 |
| 15 px | 67 / 236 / 25 | 56 / 3 / 17 | 59 / 3 / 16 | 60 / 0 / 18 | 47 / 0 / 9 |
| 15 px and base | 60 / 224 / 24 | 49 / 3 / 16 | 52 / 3 / 15 | 53 / 0 / 17 | 40 / 0 / 8 |

The strict difference of one group comes from two passages. On f51r row 7, longer context alone among the two models finds both cuts after 101007004 and 101007006. On f68v row 20 after 124023026 (x 4866–4908, y 520–565), the readers report clear gaps of 23 and 22 px. The pair barely passes the 0.5 cutoff at 0.502312 and longer context falls to 0.079799. This single miss loses both neighbouring groups. See rows 227–229 and 390–395 of the linked observations and predictions.
