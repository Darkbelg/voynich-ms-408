# Current sign dictionary

[Open the gallery](index.html) · [Current key](current/key.tsv) · [Locations](current/locations.tsv) · [Runs](current/words.tsv) · [Open readings](current/held.tsv) · [Counts](current/counts.json)

The [visual book](../../../../parallel/index.html) supplies the current readings through its [shared inventory](../../../../parallel/inventory.cjs). See the [authority rule](../../../../../AGENTS.md#authority-for-the-dictionary-and-visual-book). The [register](../../../../parallel/groups.tsv) owns G numbers and font keys. The [export map](map.json) gives the display order, combination flags and reversible punctuation pairs. Only MS 408 Forms is used for display.

Use **Run lookup → Ink** for an original number. On f57v, [114017005](../../../../parallel/index.html#114/0/114017005) now contributes to G26. [114040003](../../../../parallel/index.html#114/0/114040003) remains open between G19 and G11. The dictionary retains the earlier G19 specimen with zero assignments. See the [review decision](../../../../parallel/review/decisions.tsv#L2333) and [open case](../../../../parallel/review/open.tsv#L1379).

## Counting current readings

Each row in [locations.tsv](current/locations.tsv) represents one book position with G13 kept whole. A split repeats the ink number with different part numbers and boxes. For example [466](../../../../parallel/index.html#3/0/466) has two G296 positions. A join keeps the primary and lists the other numbers as aliases. [156080017](../../../../parallel/index.html#156/0/156097011) is shared with 156097011 in another run. Searching either number finds the same position. [Outside-page locations](../../../../parallel/outside.csv) stay in the original run membership and have no book position.

The inventory includes all registers. Only rows with status `form` contribute to the key. A tentative flag preserves doubt. G13 with zero separately recorded slants keeps its parent code and displays a question mark in whole-form mode. Open readings include high links and diagram features. Keep them separate from folio digits and marks set aside by the scope review.

In [words.tsv](current/words.tsv), `original_ink` preserves all original members. The `ink` column aligns with the current assigned or open tokens, including repeated numbers for splits. The pipe-separated `details` records variants and tentative readings in token order. Brackets preserve a combination as one group. Dots in G13 count its internal guides. Counts pool tip and arm variants. Only manuscript-leaf rows marked `comparable` enter the exact-sequence comparison. This updates the evidence available for comparing repeated runs while leaving the word boundaries and meanings unresolved.

## Publishing

From the repository root run `python3 analysis/parallel/build.py` with Python, Pillow, Node.js and the local photographs. This publishes both views. The older gallery and symbol commands invoke this same build. Run `python3 analysis/parallel/check.py`, `node analysis/parallel/inventory.test.cjs` and `python3 analysis/dictionary/10-review/check_symbols.py`. The last check compares the current exports and gallery with an isolated rebuild, including group counts, aliases, variants, locations, embedded font and photographs.

## Historical 25-group comparison

The remainder describes the earlier manual edition. Its unchanged tables support reproduction of the original studies. Use the current links above for new work.

[Illustrated sign guide](../reader-guide/index.html) · [Reader instructions and examples](../reader-guide/README.md)

[Historical key](key.tsv) · [Run data](words.tsv) · [Unresolved ink](held.tsv) · [Counts](counts.json)

The 25 groups describe similar ink on manuscript leaves. A single group can conceal a distinction. Two different groups may represent the same character. The gallery embeds [MS 408 Forms](../../../../font/MS408Forms.ttf) for offline viewing beside the photographs. It uses the same group identifiers and counts as before. The key and run tables retain their original Unicode and ASCII columns for analysis. The change below comes from **counting exact sequences of the existing sign assignments in place of comparing whole-run labels**.

## Scope of this edition

The gallery contains all 25 single-sign groups and eight groups of connected forms. The [ledger](../totals.json) partitions all 166,492 locations on manuscript leaves into 148,368 individual sign candidates, 7,701 connected forms, 10,385 unresolved locations, 11 high links and 27 diagram marks. The other 813 records cover separate inscriptions, later numbering, inside covers and exposed edges.

The [reviewed locations](reviewed.tsv) include the 47 additional Group 7 examples, seven forks provisionally filed alongside 169008002, 17 long-stem forms under Marked, 25 ring ornaments, two striped dividers and the 11 high links. On [f99v](../../../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)), x686–948 y2451–2599, the first foot of 176033001 meets the ring at 176033002. The second meets the low pair at 176033008. The [reader notes](second-review.md) preserve reservations about other comparisons.

The [parallel viewer](../../../../parallel/index.html) now includes subsequent corrections. See [Group 4](../group-4/README.md), [Crossed return](../../../../parallel/115r/README.md#ink-203013051-on-line-13) and [the internal parts of Group 13](../../../../parallel/README.md#reading-group-13). The gallery and recount below preserve whole combinations.

Seven groups occur on just [f57v](../../../../../images/114_57v_1006187.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006187), [record](../../corpus/sources.csv#L115)). See the [ring review](../checks/114.md) and [segments 16–19, 40 and 44](../readings/114.txt). These could include specialised diagram marks. The three groups with only one recorded occurrence have covers 114040003, 114044001 and 124012045. The last is on [f68v](../../../../../images/124_68v_1006197.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006197), [record](../../corpus/sources.csv#L125)).

The gallery uses each existing cover when it belongs to the group, then up to two other locations, preferring other scans. Disputed forms have additional examples. The 149 embedded colour details are lossless WebP crops from the project's original TIFFs. The expanded views show the unturned page coordinates. [Source manifest](../../corpus/sources.csv) and [scan ledger](../progress.csv) supply local paths, retrieval information, checksums and Yale links. The original viewer can open any ink number or word number.

## What changes in the count

All 41,196 leaf runs are retained in the table with the original member order, location numbers, word group, angle, rectangle and both gap flags. Each question mark holds the place of one unresolved location. The tilde flags a separately recorded variant. Square brackets keep a connected form together. Dots within the brackets count the internal guides, which can reflect differing editorial judgments. No sound or number of letters is implied. The full guide geometry, notes and alternatives remain in the original [reader files](../readings/) and [decisions](../../decisions.json).

Start with 39,022 complete word candidates and keep the other 2,174 runs outside frequency counts. Of the complete candidates, 4,552 have unresolved ink, 16 are crossed by high links and one has a saved variant. The 27 separate diagram marks and 2,147 uncertain runs remain outside that set. Do not equate any of these by a shared placeholder. In each row of this table the original and new counts use **exactly the same observations**.

| Observations included | Runs | Original groups | Exact sequences | Original groups seen once | Sequences seen once |
| --- | ---: | ---: | ---: | ---: | ---: |
| Comparable | 34,453 | 15,831 | 6,290 | 14,341 | 4,176 |
| Also exclude combinations | 27,429 | 12,843 | 5,067 | 11,596 | 3,358 |
| Also exclude any doubtful adjacent gap | 8,156 | 4,740 | 2,743 | 4,307 | 1,941 |

A different question follows the original 18,339 singletons individually. Of those, 10,171 now have another occurrence of the same sequence, 4,156 remain single and 4,012 are deferred. Twenty other single sequences came from previously repeated groups, which is why the comparable table shows 4,176. These are comparison leads. None changed the saved group assignments.

In the [original random draw](sample.txt), 29 now have repeated sequences, 13 remain single and 8 are deferred. The earlier preliminary count of 30 repeats ignored internal guide counts. For #14 compare the three internal guides at the end of [f76v](../../../../../images/138_76v_1006211.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006211), x650–855 y589–655) with four on [f66r](../../../../../images/119_66r_1006192.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006192), x1917–2149 y657–730) and [f82r](../../../../../images/149_82r_1006222.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006222), x481–710 y758–829). A reader may divide the low strokes differently. Keep the distinction provisional.

## Check against the photographs

I selected these pairs using the first count, then checked the photographs. An [independent reader](independent-reader.txt) using [Opus medium](independent-reader.json) received only the four unmarked views, their target coordinates and a request to describe each before comparing the two pairs. The reader knew which pairs to compare.

- For #7, inspect [f56r](../../../../../images/111_56r_1006184.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006184), [record](../../corpus/sources.csv#L112)), x351–602 y546–643 and x1014–1272 y1126–1240. Both runs are filed as Bare, G87, G3, Bare, G296, G75. In the first example the high loop on the right is clear, and a stroke descending from above meets it. In the second the tall form has an eye on each side. The reader also questioned the second example's right boundary. The original entry classifies that gap as clear.
- For #3 compare [f77r](../../../../../images/139_77r_1006212.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006212), [record](../../corpus/sources.csv#L140)), x2201–2356 y354–428 with [f84v](../../../../../images/154_84v_1006227.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006227), [record](../../corpus/sources.csv#L155)), x1775–1947 y1142–1236. Both runs are filed as G64, G87, G3, G296, G64, G75. The first is isolated. The second lies between two tentative gaps in a text line. Again the left side of the tall pair differs. Testing whether that difference recurs systematically is more informative than merging the words on the strength of the code.
