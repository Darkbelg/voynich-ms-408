# Four inside lines on f67r

**I count seven forms on the fourth line, where the book has six locations.** The extra form matters when comparing endings. Inspect [D, unrotated](D-native.png) and [D, turned upright](D.png) alongside the [four details at equal scale](contrast.png).

The upper and lower lobes at (3857, 1918) and (3853, 1898) already account for G64 at 121105005. Continuing clockwise, I see a further eye at (3835, 1914). Its base crosses near (3828, 1905) and a thin diagonal reaches back toward (3840, 1876). That combination favours G54. The final pocket at 121105006, about (3817, 1917), has its own right side curving down and back to (3813, 1876). The two current boxes overlap at the disputed eye. Neither has a separately recorded part there. Treating the eye as the top of a single G799 would leave the first diagonal unexplained. A continuous link to the last pocket and a different origin for the diagonal would change my reading.

## Observations

The four windows follow the [continuous arc](arc.png) clockwise from the upper right of the [wheel](wheel.jpg). Each setting includes adjoining inscriptions and the line outside the face. The local rulers count original pixel lengths after rotation. All coordinates in this report refer to the unrotated TIFF unless identified as local.

| Line and detail | Setting | Ink | What distinguishes this line |
| --- | --- | --- | --- |
| [A](A.png) | [Neighbours](A-context.jpg) | 121093001–121093005 | Two pale shafts and a high link. The faint left projection may return, so I keep G3u. After the small ring I see a crossed eye with a fine descending diagonal. About 12 px separate it from the two-lobed form. G13 closes the line. |
| [B](B.png) | [Neighbours](B-context.jpg) | 121097001–121097006 | A dark ring precedes two full stems with light upper eyes, G3b. The low arch has its own short leg. The next hook rises from the side of another angled foot. Then about 8–10 px before two lobes and a long-tailed pocket. |
| [C](C.png) | [Neighbours](C-context.jpg) | 121101001–121101006 | Plain bar over two cups, then a linked ring. About 10 px to a low lobe with a dark upper swelling. The small body after it could be G87 or G57. The crossed eye and its thin diagonal are separate from the final high eye with a long descent, G799. |
| [D](D.png) | [Neighbours](D-context.jpg) | 121105001–121105006 | Long-tailed pocket, G3b with a faint right outline, separate low bar over two cups, then a ring. The final three forms are described above. No large internal gap. |

[A at original sampling](A-pixel.png) shows the leg of G57 ending before two free slants, then a broad downward stroke continuous with the returning outer bowl. I favour an open G9a tip. I count 121093005 once as G13 in the [book mapping](mapped.tsv). Its four components are items A5–A8 in the [independent record](independent.tsv). B has no free slant or clear terminal bowl. No large spacing difference here alone establishes word divisions.

### Comparison with the current readings

* The book assigns G64 at 121093003 and 121101005. I favour G54 at both from the thin diagonal below a crossing, stronger in [C](C-pixel.png) than [A](A-native.png). Compare the unassigned eye on [D](D-pixel.png) and the two lobes without diagonals at 121093004 and 121097005.
* At 121097004 the book gives G54. In [B](B-pixel.png), the line rises from (4126, 1423) to a free tip about (4150, 1423). The angled foot projects to (4118, 1431). I see neither a closed eye nor a thin continuation below the junction. I prefer G63. Compare [B unrotated](B-native.png).
* At 121101004, the book's G57 is plausible if the lower line to the right is a leg. I cannot distinguish it securely from a link to the next eye in [C unrotated](C-native.png).
* The book leaves the three G3 variants unspecified. A's left eye and right return are least secure. B and D have two distinct light spaces above the bar. There are no held or tentative entries in the four ranges. The [crosswalk](crosswalk.tsv) preserves disagreements and identifies the additional form without assigning a new ink ID. I made no edits to the book.

These observations affect which endings can be compared as equal. They do not assign a meaning.

## Provenance and exposure

Yale University Library, Beinecke MS 408, f67r, scan 121. [Local ordinary colour TIFF](../../../images/121_67r_1006194.tif) and [Yale original 1006194](https://collections.library.yale.edu/download/tiff/1006194). The image measures 4972 × 3738. [Index](../../../index.csv) SHA-256 `a4388bedf4a8466b8d7c62130caa93a7ba7ec6b86b021cb3182a8fd8fc8e220b` verified for the TIFF. Existing local copy, original retrieval date absent from the index. Inspected 2026-12-22 UTC.

I had seen these lines as neighbours while reviewing the outer lines of this wheel, and previously mapped their current segment IDs and location totals. That pass also exposed the catalogue assignment of 121097004 in a list of potential comparisons. This is a fresh visual reading with prior exposure. I did not consult the earlier results in this pass. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) from the outset. I saved the [initial record and its hash](independent.sha256) before this pass's comparison with [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), [words](../../dictionary/10-review/visual/symbols/current/words.tsv), [held entries](../../dictionary/10-review/visual/symbols/current/held.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [outside list](../../parallel/outside.csv). [Verified source hashes](sources.sha256) identify the versions.

Run `python3 view.py`, `python3 observe.py`, `python3 match.py` and `python3 contrast.py` here with Pillow. [View settings](view.py) give window corners and clockwise angles. The original boxes in the independent table enclose manually estimated rotated rectangles, so they may overlap. The mapping keeps the book's own boxes. The images marked native and pixel use nearest pixels, respectively before and after rotation.
