# Lines outside the faces on f67r

**I would use four lines as strong candidates for separate captions, two as likely and one as possible.** The placements suggest an extra line in some sectors. They do not establish that it names the face or constitutes a complete passage. A final line deliberately set near the face is the principal alternative. All twelve faces already have a different short inscription on the **centre** side. This study asks about the **rim** side only.

[Right wheel](wheel.jpg) · [ordinary scan 121](../../../images/121_67r_1006194.tif) · [Yale original](https://collections.library.yale.edu/download/tiff/1006194)

## Independent inspection

Start just left of the top and proceed clockwise. Each [sector](01.jpg) is rotated with the rim above and centre below. The candidate is the last visible row outside the face, including controls where no extra line is apparent. The table gives its width, the pitch from the preceding row against the mean earlier pitch, and the distance from the candidate baseline to the face centre in the inward direction. Offsets compare horizontal midpoints of the candidate and the face, with negative to the left. All measurements are approximate original pixels on the rotated photograph. A sloping or curved baseline can shift an estimate by 10–20 pixels. The linked close views include stroke ends, so some neighbouring ink enters the frame.

| Sector | Candidate ink, scan 121 | Width | Pitch / earlier | To face | Offset | Judgment |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [1](01.jpg) | [121084001–004](line01.png) | 106 | 104 / 78 | 95 | −30 | Possible. Darker and near the face, but the left inset continues the paragraph. |
| [2](02.jpg) | [121088001–004](line02.png) | 145 | 88 / 91 | 178 | −81 | Likely paragraph ending. Short, left aligned, regular pitch. |
| [3](03.jpg) | [121092001–006](line03.png) | 219 | 218 / 74 | 82 | +11 | Strong. Centred after a large space, two visible parts. |
| [4](04.jpg) | [121096001–007](line04.png) | 197 | 226 / 67 | 88 | −8 | Strong. Centred, almost fills the narrow space over the face. |
| [5](05.jpg) | [121100001–010](line05.png) | 311 | 149 / 80 | 120 | +28 | Likely. Large space, but sufficiently wide to be an ordinary third row. |
| [6](06.jpg) | [121104001–004](line06.png) | 190 | 187 / 80 | 117 | −22 | Strong. Narrow and isolated. The first tail extends left. |
| [7](07.jpg) | [121108001–008](line07.png) | 303 | 82 / 80 | 218 | +3 | No separate line. Centred paragraph ending with regular pitch. |
| [8](08.jpg) | [121112001–007](line08.png) | 389 | 75 / 74 | 234 | +47 | No separate line. Full width, regular pitch and a large blank below. |
| [9](09.jpg) | [121117001–003](line09.png) | 118 | 138 / 80 | 79 | −37 | Likely. Very close to the face. Like 1, retains the increasing left inset. |
| [10](10.jpg) | [121122001–004](line10.png) | ~198 | 62 / 65 | 205 | −28 | Likely paragraph ending. A stain obscures its right part. A lost line below cannot be excluded. |
| [11](11.jpg) | [121126001–007](line11.png) | 213 | 210 / 75 | 92 | −7 | Strong. Centred, sloped like the upper rows but separated by a large gap. |
| [12](12.jpg) | [121130001–010](line12.png) | 367 | 79 / 108 | 198 | −12 | No separate line. Broad paragraph ending with clear space below. |

The seven candidates lie **79–120 px** from face centres, the other five **178–234 px**. In the first group the preceding pitch is 1.33–3.37 times the earlier pitch. In the second it is 0.73–1.02 times. These are descriptive comparisons on the same features used to choose the lines. The low bodies look about 18–20 px high throughout. Size, darkness and centring alone are unreliable. Sector 2 is the clearest warning against selecting by shortness, sector 7 against selecting by centring. Ease of comparison is greatest between sectors 3, 4, 6 and 11. Test 5, 9 and especially 1 separately before pooling. A convincing continuation of the upper rows across these gaps would weaken the caption reading.

## Where the independent strokes and book differ

The [independent record](independent.tsv), [row endpoints](rows.tsv) and [corner coordinates](corners.tsv) were [fixed](independent.sha256) before using any target transcription. Each row has an independent visual note, including gaps and uncertainty. The [mapping](matching.tsv) adds ink IDs for all 51 lines. The [position table](mapped.tsv) preserves original boxes, aliases, splits, tentative readings, open cases and current gap decisions. G13 stays whole in that table, with free slants recorded separately. Joined 121092005 and 121092006 are one location, while 121115007 has two parts. No reading was changed.

* On the [comparison sheet](comparison.jpg) the group numbers are the book's assignments. At 121084004, 121096005 and 121100008 the small upper eye meets a crossing with a down-left diagonal. I favour G54 over the book's G64, particularly at the latter two. At 121126003 the same distinction remains faint. Compare the lower lobes at 121088002 and 121100009. At 121100001 I cannot separate the proposed second lobe from the sweep crossing 121100002.
* At 121100004 the foot projects past a junction with a rise bending back left. I favour G63 over the book's G54. The same issue occurs in 121103004, 121099008 and 121107003. Compare 121108005. At 121126004 the hook could belong to the shared bar as in G5 or to the adjacent angled foot. The photograph leaves the junction open.
* At 121088004 an upper eye is visible but the length of the right descent is less secure than at 121092006. At 121092002 the blue area makes the second stem of G3 difficult to follow. The open ends 121108007–008, 121112007 and 121122003–004 remain uncertain. In 10 a dark dash below the stain has no visible line of companions.

## Sources and repeatability

Yale University Library, Beinecke MS 408, f67r, [scan 121](../../../images/121_67r_1006194.tif), [Yale 1006194](https://collections.library.yale.edu/download/tiff/1006194), 4972 × 3738. Existing local copy, retrieval date absent from the [index](../../../index.csv), inspected 2026-12-22 UTC. Verified SHA-256 `a4388bedf4a8466b8d7c62130caa93a7ba7ec6b86b021cb3182a8fd8fc8e220b`. This was a fresh layout pass. I had seen an overview of this wheel in a previous visual survey. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) from the start. No prior study or target readings informed the independent measurements.

Run `python3 panels.py`, `python3 details.py`, `python3 observe.py`, then `python3 match.py` here with Pillow. The view centre is (3670, 1475). Nominal sector angles start at 351° and increase by 30° clockwise. They set the viewing angle only. Actual divisions vary. The script maps line centres to [locations](../../dictionary/10-review/visual/symbols/current/locations.tsv), cross-checks [runs](../../dictionary/10-review/visual/symbols/current/words.tsv), [open cases](../../dictionary/10-review/visual/symbols/current/held.tsv), [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [out-of-page locations](../../parallel/outside.csv). [Source hashes](sources.sha256) identify the local files used.
