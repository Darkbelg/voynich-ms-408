# Fourteen short inscriptions in the rings on scans 121 and 130

[Oriented photographs and surrounding rings](photos.html) · [First readings with stroke evidence](initial.tsv) · [Original inspection windows and proposed splits](windows.tsv) · [Separate mapping to current ink IDs](mapping.tsv)

The most useful distinction is **a diagonal from the base of an upright eye versus a second low lobe**. I favour G54 at B, D and E in the positions below where the book gives G64. At E one can compare both forms side by side. Whether these are distinct in use remains open. Counting them together would conceal a possible difference between repeated endings.

| Target | Current ink | Photographic judgment |
|---|---|---|
| [A](photos.html#A) | 121126001–007 | Palest early strokes. At 002–003 a small rim and a crossed thickening might be G87 and G54, while the book has G57 and G64. At 004 the broad raised arc seems to reach a further angular foot. One marked G5 is also possible. Retain both divisions. |
| [B](photos.html#B) | 121084001–004 | Two free feet and a plain left tip on G3. Last eye has a crossed spur and a broken diagonal back left. I favour G54 at 004. |
| [C](photos.html#C) | 121092001–004, 006 | One slant between arch and returning bowl. Visible gap before 004. The short foot of 006 seems to join its high eye and long fall. Alias 005 counted once. |
| [D](photos.html#D) | 121096001–007 | One tall shaft with a return above the oval, linked low pair beside it. At 005 a diagonal goes back beneath the oval, supporting G54. At 006 a small lower pocket is possible. Weak space between them. |
| [E](photos.html#E) | 121100001–010 | The initial loop shares the tall form's arm. At 004 I see an open high hook on a foot, favouring G63 over G54. Clearer break before 005. At 008 a long diagonal points back under the oval. At 009 two lobes meet at a neck. No free slant in 010. |
| [F](photos.html#F) | 121104001–004 | Long initial descent. Two tall shafts with probable left eye. Two independent short slants before the faded return. |
| [G](photos.html#G) | 121117001–003 | Long initial descent. One full shaft with a return over it. One independent slant before the bowl. |
| [H](photos.html#H) | 130224001–006 | Two low pockets followed in each case by an eye with long descending diagonal. The second tail is longer. No clear internal break. |
| [I](photos.html#I) | 130218001–005 | Two long descents frame the crossed stem, low arch and high hook. No extra slant. |
| [J](photos.html#J) | 130219001–005 | Two possible slants in 003. I favour a high hook off the side of the foot as at 002, hence G63 instead of the G9 ending of the book’s G13. Fine strokes are weak here. Little separation before 004. |
| [K](photos.html#K) | 130220001–009 | Possible gap before the two cups under the high curl at 006. At 008–009 I see only one clear angled stroke with a thin high turn. A separate G8 remains doubtful. |
| [L](photos.html#L) | 130221001–003 | A probable crossing G4 flanked by low ovals. Faint right shaft below the low bar. A tall pair between separate cups remains possible. |
| [M](photos.html#M) | 130222001–004 | A slight projecting leg prompted G57 at 001. G87 as in the book is credible. The last eye has a long fine diagonal under the preceding pocket. |
| [N](photos.html#N) | 130223001–006 | Small upright eye, then a short cup. Two stems and a triangular left tip. Last crossing sends a long fine line under the arch. |

C and E have the strongest visible internal gaps, around twenty pixels between my inspection rectangles. K has a smaller possible gap. The book also divides D before 006, E before 009 and J before 004. Those divisions look weaker to me. A repeated ending alone cannot establish identity of whole inscriptions. For example B and H may share a final low pocket and crossed eye. H has only one full tall shaft and repeats the ending, whereas B has two shafts. No meaning follows from these readings.

## Audit

I had no remembered earlier visual reading of these targets. Earlier unrelated work involved manuscript-wide counts. I opened the [definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key](../../dictionary/10-review/visual/reader-guide/key.png) and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) at the outset. A–G are the seven supplied points on f67r near small faces around the central star. H–N are the seven supplied points between figures in the inner ring around two clawed animals on f72r. These are selected inscriptions, with no inference about the ownership of a given label.

The [checksums](initial.sha256) fix the first-pass files saved before receiving the segment numbers and consulting [current locations](../../dictionary/10-review/visual/symbols/current/locations.tsv). Each first reading uses a hand-selected inspection rectangle, with no claim to determine the exact boundary of faded ink. Oriented coordinates are relative to the supplied centre after the stated clockwise turn. TIFF boxes enclose their inverse rotation, rounded out to whole pixels. Projected gaps compare successive rectangle edges along the reading direction. They can be negative where tips and tails overlap horizontally. They are approximate and do not establish joins. The separate mapping retains exact book boxes and counts all 78 locations once. G13 stays whole there. My 89 component observations describe arches, intervening slants and bowl or hook separately. K's last observation spans two book locations. Its two mapping rows share the same first line reference.

[Scan 121 TIFF](../../../images/121_67r_1006194.tif) · [Yale image 1006194](https://collections.library.yale.edu/download/tiff/1006194)  
[Scan 130 TIFF](../../../images/130_71v_and_72r_1006203.tif) · [Yale image 1006203](https://collections.library.yale.edu/download/tiff/1006203)

[Verified checksums and provenance](sources.tsv) follow the [index](../../../index.csv) and [archive record](../../dictionary/10-review/corpus/sources.csv). Rebuild the comparison and photos from the project root with `python3 -B analysis/translation/venus-a/compare.py` and FFmpeg.
