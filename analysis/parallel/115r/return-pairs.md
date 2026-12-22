# The open and apparently closed endings on other leaves

**Both outlines recur.** On [104r](../index.html#185) the two endings occur on the same line. At each a short, low link leads from the last slant into the foot. The upper tip stands free in one example and reaches the foot in the other. On [107v](../index.html#192) a second strong example also has a fine link into the side of the foot. In both of these closed examples the small shape before the slants looks enclosed. On [115r](../index.html#203) it is a right-facing cup. I would compare the endings together and keep those earlier shapes distinct.

![Open endings on the left and apparently closed ones on the right, at the same scale](return-pairs.png)

These seven tags describe just the return. The [later example on f114v](../114v/index.html#20202605) also has an open tip. Select **G9a** or **G9b** using the folio menu. On f104r and f107v expose the parts of G13 with **Separate slants** or **Group the slants**. The earlier G13 grouping is unchanged. The first five [component observations](../return-tips.tsv) and the [two f115r entries](review.tsv) are a comparison set. Their relative counts cannot tell us how often the tip closes.

| Location | Open tip | Apparently closed tip |
|---|---|---|
| f115r | [203011047](index.html#20301110), line 11. The tip curls down near (1992,929). | [203036005](index.html#20303601), line 36. A hairline meets the thick side near (336,2472). A separate touching oval is possible. |
| f104r | [185030018](../../dictionary/10-review/visual/readings/185.txt#L351), line 30, x1114–1146 y2144–2194. A gap above the linked foot. | [185030054](../../dictionary/10-review/visual/readings/185.txt#L357), line 30, x2367–2395 y2152–2203. A thin link near (2368,2186) and a tall oval with a weak right edge. |
| f107v | [192021025](../../dictionary/10-review/visual/readings/192.txt#L222), x1777–1811 y1407–1450. A separate foot and a free high tip. | [192043042](../../dictionary/10-review/visual/readings/192.txt#L439), line 43, x2079–2123 y2849–2889. A narrow rising link and an upper join near (2089,2863). |

## What this tells us about fatigue

A single occurrence on one page could reflect a slip, ordinary variation, a different sign or damage. Repetition elsewhere also fits more than one explanation. On 104r the open example comes earlier in the line. On 107v the compact closed outline at x642–673 y1337–1368 lies above an open one, with a second closed outline farther down. The open and closed forms need not succeed one another in a fixed order. The early candidate on 107v line 5 is too faint to settle.

A fatigue test would need a denominator. For each passage, count **all** comparable endings early and late, separating writing hands where possible and recording faint or overlapping tips as uncertain. Page position is a poor measure of elapsed writing time because we cannot see where the writer paused. The present examples establish recurrence. They give no reliable cause, distinct letter value or translation.

## Counterexamples and uncertain tips

![Six further checks with the original ink numbers](return-checks.png)

* **Upper left.** [192005033](../../dictionary/10-review/visual/readings/192.txt#L57) fades near (1784,397). Leave the contact open to review.
* **Upper right.** [192021002](../../dictionary/10-review/visual/readings/192.txt#L215) closes clearly, with a separate preceding foot. Its outline is shorter and more triangular. Compare [19202101](../../dictionary/10-review/visual/symbols/words.tsv#L34161) with [19202108](../../dictionary/10-review/visual/symbols/words.tsv#L34168). Both expand to ■✦▼▼▷, yet the heads of the tall pair also differ. A reader placed them on consecutive rows while the index groups them in one. Both divisions have doubtful spaces. I would not infer an identical word from the index.
* **Middle.** On f107v [192038043](../../dictionary/10-review/visual/readings/192.txt#L396) has a small break on the upper left. On f106v [190008010](../../dictionary/10-review/visual/readings/190.txt#L90) has a low link, a much lower loop and a very pale upper-left neck. Either could be misread at a smaller scale.
* **Bottom.** On f113v [200016025](../../dictionary/10-review/visual/readings/200.txt#L180) a diagonal continues from the line above. On f104v [186034023](../../dictionary/10-review/visual/readings/186.txt#L402) the thin tip stops just short. Both show why one should inspect the neighbouring lines.

## Selection and reproduction

[Independent observations](readers/return-pairs.md) include continuous passages on 114v, 115v and 116r. The [earlier whole-run comparison](g9.md) required the same beginning. Here I looked more widely. The [search](return-search.py) uses the visual book's original on-page rectangles in recorded order. It finds 4,467 locations on 200 scans with exactly two slants in the same indexed run immediately before a further shape, including 3,837 four-part G13 guides. No filter requires the last shape to have been called a return. A stroke against the first small arch is counted as part of the arch when the guide puts it there. Counting it separately changes some results.

I checked the 188 candidates after an indexed cup and two slants visually, including eleven unresolved ones. I found no second equally convincing example combining the open cup, two short slants, low contact and closure. The clearest parallels emerged when I allowed other preceding shapes, including G13. A search of older notes and a separate ranking of light areas enclosed by darker pixels provided leads from the broader set. Those methods share the index boundaries. I inspected selected leads on the originals. I did not classify every tip in the broader set.

Run `python3 return-search.py` to print the ranked table. It checks each TIFF against [the index](../../../index.csv). The score uses area and local contrast in the green channel of an ordinary colour scan. A dark blot or a crossing from above can rank highly. The ranking supplies no reading. Run `python3 return-plates.py` with libvips to recreate both plates. The [crop list](return-plates.py) gives the upper-left coordinates of each 172 × 104 pixel window, enlarged threefold. No strokes have been redrawn.

| Original TIFF | Yale | Source, date and SHA-256 |
|---|---|---|
| [104r](../../../images/185_104r_1006256.tif) | [1006256](https://collections.library.yale.edu/download/tiff/1006256) | [185](../../dictionary/10-review/corpus/sources.csv#L186) |
| [104v](../../../images/186_104v_1006257.tif) | [1006257](https://collections.library.yale.edu/download/tiff/1006257) | [186](../../dictionary/10-review/corpus/sources.csv#L187) |
| [106v](../../../images/190_106v_1006261.tif) | [1006261](https://collections.library.yale.edu/download/tiff/1006261) | [190](../../dictionary/10-review/corpus/sources.csv#L191) |
| [107v](../../../images/192_107v_1006263.tif) | [1006263](https://collections.library.yale.edu/download/tiff/1006263) | [192](../../dictionary/10-review/corpus/sources.csv#L193) |
| [113v](../../../images/200_113v_1006271.tif) | [1006271](https://collections.library.yale.edu/download/tiff/1006271) | [200](../../dictionary/10-review/corpus/sources.csv#L201) |
| [115r](../../../images/203_115r_1006274.tif) | [1006274](https://collections.library.yale.edu/download/tiff/1006274) | [203](../../dictionary/10-review/corpus/sources.csv#L204) |
