# Independent count of pairs at segment ends

Across all scans, each of the 4,921 pairs on straight lines has a following site within its segment. That site starts at least 20 horizontal pixels beyond the second box in 26 cases. This makes a straight segment ending with the pair unusual in this edition. The count alone cannot identify word ends, establish the direction of writing or supply a translation.

[All counts by kind](../../../../../analysis/reading-book/evidence/cupend/independent/counts.tsv) · [Every pair and its address](../../../../../analysis/reading-book/evidence/cupend/independent/pairs.tsv) · [All wide gaps and edges](../../../../../analysis/reading-book/evidence/cupend/independent/exceptions.tsv)

The three pairs with no following site in the segment are listed below. The next two ring fragments each begin on the same indexed row as the preceding pair.

| Page and book position | Pair of ink IDs | Next site in row |
|---|---|---|
| [Scan 126, ring 23, segment 156](../../../../../analysis/reading-book/index.html#126/126156012/0) | 126156011 and 126156012 | 126157001 |
| [Scan 130, ring 8, segment 123](../../../../../analysis/reading-book/index.html#130/130123008/0) | 130123007 and 130123008 | 130124001 |
| [Scan 134, f73v, label 35](../../../../../analysis/reading-book/index.html#134/134035005/0) | 134035004 and 134035005 | None |

The five-site subset requires G1, G87 and G3 immediately before the two G296 sites. Of 900 such sequences across all kinds, 899 have a horizontal difference below 20 px and one has a difference of 42 px. See [f24v, line 12, inks 48012013 through 48012017 followed by 48012018](../../../../../analysis/reading-book/index.html#48/48012017/0). No five-site sequence ends a segment.

## Method

Run [count.py](../../../../../analysis/reading-book/evidence/cupend/independent/count.py) with Python 3. It reads [readings.js](../../../../../analysis/reading-book/readings.js), SHA-256 `8d15cb4047294c89ca938f712fd2dbffd7b22c17e7d9d67bb0b7d34622f6981a` at this count. It uses no source gap labels, imposed word boundaries or trial marks.

Within each segment, group the published readings by physical ink ID in book order, counting joined aliases once. G13 is expanded in the source and parts of a site stay together. Each required site must have one firm assignment, pooling variants. Count every pair of adjacent G296 sites, including overlaps. The following site can be open, tentative or multipart. The box of a multipart site encloses its parts. The table gives original pixel boxes in left, top, right, bottom order.

The column `dx` subtracts the right edge of the second site from the left edge of the next site. Values of 20 px and above count as wide. The column `internal_dx` applies the same subtraction within the pair. Negative values are possible. Horizontal differences can be misleading on turned writing, rings and labels. These numbers measure boxes only. No photographs were judged here.

The retained sample omits scans 128, 129, 130, 132, 156, 164, 165, 171, 179 and 181. The same addresses were checked by independently regrouping sites by segment and ink ID, confirming the outcomes and book links. Using only the first part of the next site also gives the same gap classes.
