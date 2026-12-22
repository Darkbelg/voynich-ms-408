# Does an opening and a closing together locate an internal sentence?

**Keep the space after four sites in the three copies below. Leave its grammatical scope open.** The same next five sites recur in each. We can align two successive groups across passages. The test did not recover a single known star-marked turn from other leaves.

## Three passages to inspect

The [copies](../../../../analysis/reading-book/evidence/chain20/copies.tsv) come from edition 19 assignments, without new visual readings. Coordinates are original Yale pixels. The intervals are horizontal distances between assigned boxes, before the four sites, at the central break and after the next five.

| Photograph | Ink range and box | Break after | Intervals |
|---|---|---|---|
| [f94r](../../../../images/169_94r_1006240.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006240) | 169002018–029 (967,517)–(1431,595) | 169002023 | 26, 56, 23 |
| [f116r](../../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276) | 205021028–039 (1148,1259)–(1578,1340) | 205021033 | 17, 23, 25 |
| [f40v](../../../../images/080_40v_1006153.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006153) | 80018009–017 (1200,1594)–(1560,1677) | 80018012 | 49, 43, 8 |

The first two copies share twelve consecutive assignments. Searching the same scans as the main study for their inner nine, within any one continuous line segment regardless of divisions, added only f40v. The 8 px after 80018017 leaves the outer edge uncertain. The central gap on f116r is smaller than the following gap.

Both twelve-site copies match the six sites at the end of one entry and the six opening another. The closing on [f107r](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262), 191033030–035 (1980,2058)–(2318,2143), includes 133 px after 031. The opening on [f112r](../../../../images/197_112r_1006268.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006268), 197005001–006 (314,452)–(499,526), depends on a tentative space after 005 where boxes overlap 4 px. Neither star shows both halves together. A recurring phrase within a sentence could give this result.

## The strongest apparent exception

[One match](../../../../analysis/reading-book/evidence/chain20/matches.tsv#L36) has both sides at the **same** star. Compare [f76r](../../../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210), 137014036–047 (1479,1026)–(1912,1101), with [f113r](../../../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270), 199036009–014 (537,2252)–(829,2315) and 199037001–006 (261,2274)–(504,2389). Both hidden sites differ. On f76r the boxes overlap 3 px at 041–042. The four assignments at 034–037 repeat at 038–041 and 043–046. The masked opening also occurs at 137015001–006 (322,1075)–(533,1155), and at 22 turns elsewhere with no aligned star in the star sample or no proposed end outside it. A local repetition can mimic a break.

## Test and controls

The [earlier exchange](../../../../analysis/reading-book/evidence/twosides19/README.md) tested neighbouring groups. The [restoration test](../../../../analysis/reading-book/evidence/restart18/README.md) supplied group lengths. Here hide the two sites touching a break, then require five successive assigned sites on each side and identical placements of spaces, including intervals next to the hidden sites. Each visible stretch must itself cross a space. Count joined locations once with expanded G13 and tip tags within a site. Limit all sites to firm assignments, consecutive within a segment on each side, gaps −25 to 150 px. Book mode counts open joins as joined. Repeat at 15 px, still using the same boxes and layout. Omit suspect and detached rows, multipart scans and 129–130. Require five sites available each way inside rows.

Use the [previous star alignment](../../../../analysis/reading-book/evidence/twosides19/alignment.tsv), excluding ambiguous turns. Require witnesses outside the target leaf. A witness may supply only one side. For the control, redistribute star labels among turns on each source scan preserving which sides can supply a stretch. Compute the chance of at least one match on each side by inclusion and exclusion, then sum across targets. This preserves textual repetition but ignores line fullness.

| Five visible sites each way | Eligible | Both sides found | Expected | Same star |
|---|---:|---:|---:|---:|
| Inside, book | 8,605 | 5 | 7.59 | 1 |
| Inside, 15 px | 5,208 | 1 | 1.88 | 0 |
| Known stars, book | 41 | 0 | 0.26 | 0 |
| Known stars, 15 px | 13 | 0 | 0.00 | 0 |

Showing the facing sites leaves just the two copies above in book mode and zero at 15 px. With six visible sites instead, nine book interiors pass against 5.63 expected, none from a single star. Different lengths admit different cases. With so few known stars recoverable, these searches cannot exclude internal sentence breaks. I would require recovery at stars and repeated paired evidence away from the margins before proposing one.

From the reading book directory run `python3 -B -m evidence.chain20.test`. [Script](../../../../analysis/reading-book/evidence/chain20/test.py) · [Scores](../../../../analysis/reading-book/evidence/chain20/scores.tsv) · [Witnesses](../../../../analysis/reading-book/evidence/chain20/references.tsv) · [Originals with retrieval dates and checksums](../../../../analysis/reading-book/evidence/twosides19/sources.tsv)
