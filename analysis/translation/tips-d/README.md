# Independent reading of five windows

**On f22r I count one free slant at 43020019 and two at 43002021.** The current book counts two at both. In [the lower row at original pixel boundaries](C-pixels.png), the low G57 pocket joins its projecting right leg (roughly x1170–1184). One other short stroke begins near x1192. The stroke at x1210 continues into the heavy bottom of the G9 bowl. The thin diagonal above comes from 43018017 in the row above. Counting a second independent slant would require detaching the leg from the pocket or the first stroke from the bowl. I see neither break. In [the higher row](B-pixels.png) two separate slants start around x1331 and x1348 before the bowl at x1363. These two examples also differ at the high left tip. They are unsuitable as a comparison changing only that tip.

| Window and context | Current ink on the target row | What I see |
| --- | --- | --- |
| [A](A.png) · [row](A-row.jpg) | 6001014–6001016 | First row left of flower. Light triangular left eye of G3b, round right eye, two slants. The tiny black slash below the bowl is separate. |
| [B](B.png) · [row](B-row.jpg) | 43002019–43002021 | Second row above flowers. Light eye on each side, G3b, two slants. Slight nick in first ring. |
| [C](C.png) · [row](C-row.jpg) | 43020017–43020019 | Last row before the leaf. The left tip bends a little right above the high bar without enclosing a light space, G3a. A distinct right eye. One free slant. |
| [D](D.png) · [row](D-row.jpg) | 49006005–49006008 | Last short row on the left. Two plain cups share a bar before the ring. Left eye of G3b very near a stroke in the row above, right eye round. Two slants. |
| [E](E.png) · [row](E-row.jpg) | 178016016–178016018 and 178016019–178016021 | First row of lower block. About 57 px of space between the two runs. First tall form has triangular left eye and dark filled right head. Second has a fainter left eye, probably G3b but G3u possible, and a distinct light right eye. Two slants apiece. |

In each case the outer curve of the final scoop bends back toward the left and stops above the baseline, favouring G9a. The [independent record](independent.tsv) expands G13 and gives the estimated original x limits, neighbouring gaps, contacts and alternatives. The y limits delimit the supplied window. The [subsequent book mapping](mapped.tsv) preserves G13 whole with its slant count and gives individual original boxes. It includes the intersecting mark from the row above C. No working reading was changed. The repeated outlines do not establish a meaning.

## Sources and order of work

These were supplied locations. I do not recall a previous reading of these exact targets. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../dictionary/10-review/visual/reader-guide/variants.png), [late key](../../parallel/review/late-guide/key.png) and [late definitions](../../parallel/review/late-guide/definitions.tsv) before the photographs. I [fixed the observations](independent.sha256) before looking at [current locations](../../dictionary/10-review/visual/symbols/current/locations.tsv). The enlarged nearest-pixel details for B and C were added to check the discrepancy after mapping.

Yale University Library, Beinecke MS 408, ordinary colour TIFFs. [Coordinates, URLs and verified SHA-256 values](sources.tsv) follow the [index](../../../index.csv). Existing copies inspected 2026-12-22 UTC, retrieval dates unavailable in the index.

| Overview | Local original | Yale |
| --- | --- | --- |
| [6](6.jpg) | [2v](../../../images/006_2v_1006079.tif) | [1006079](https://collections.library.yale.edu/download/tiff/1006079) |
| [43](43.jpg) | [22r](../../../images/043_22r_1006116.tif) | [1006116](https://collections.library.yale.edu/download/tiff/1006116) |
| [49](49.jpg) | [25r](../../../images/049_25r_1006122.tif) | [1006122](https://collections.library.yale.edu/download/tiff/1006122) |
| [178](178.jpg) | [100v and 101r](../../../images/178_100v_and_101r_1006249.tif) | [1006249](https://collections.library.yale.edu/download/tiff/1006249) |

Run `python3 photos.py`, `python3 record.py`, then `python3 ink.py` from this folder. The red ticks above each close view indicate supplied horizontal limits. The ruler uses original pixels.
