# The short inscription beside the upright on f99r

**Leave 175132003 open.** Its low stroke and upper eye resemble an ending on f54r. The long tail that makes the f54r reading persuasive is missing or too faint to follow on f99r. This is a useful candidate for a repeat. I would exclude it from counts of confirmed matches. It supplies no plant name or word value.

| Scan 175, f99r, x2298–2421 y1694–1799 | Scan 107, f54r, x1693–1813 y622–727 |
| --- | --- |
| ![Faint writing beside the stem](close175.png) | ![Clearer line ending](close107.png) |
| [Yale 1006246](https://collections.library.yale.edu/download/tiff/1006246) · [Local TIFF](../../../images/175_99r_1006246.tif) · [Page](page175.png) · [Neighbours](context175.png) | [Yale 1006180](https://collections.library.yale.edu/download/tiff/1006180) · [Local TIFF](../../../images/107_54r_1006180.tif) · [Page](page107.png) · [First five lines](context107.png) |

Both details are enlarged 6× in each direction. The two passages were assigned for comparison. I recorded [f99r strokes](raw.tsv) and [readings](read.tsv) before viewing f54r. I then inspected the right ends across the upper block of f54r and saved [separate observations](independent107.md) before consulting the book. The five lines on the left face four strips between the flower heads. The closest parallel ends the third strip.

## What can be matched

* **175132001 and 107006006.** Both show two offset lobes meeting at a waist, G64. The lower left rim on f99r is less secure.
* **175132002 and 107006007.** Both have a low curl followed by a short slant. I tentatively read G57 on f99r. On f54r the top tips near x1740 and x1744 at y651 have about 4 px of light ground between them. A separate G296 and G8 is plausible there. The book has G57 in both places.
* **175132003 and 107006008–009.** Both show another short down-right stroke with an upturned toe and a higher eye to the right. The f54r toe around (1778,668) falls below the spur of the loop. The book treats the slant as G8 and the following eye and descent as G799. The tail reaches about (1765,718), roughly 45 px below the toe. On f99r the low stroke near (2379,1743) and eye near (2392,1714) are visible. Only a pale broken trace suggests a descent to about (2383,1756). I cannot separate a second spur from texture with confidence. The dark upright at x2415 belongs to the drawing.

A single G64 with a damaged lower lobe is the strongest rival on f99r. Compare 175132001 itself. The faint right side does not decide whether the lower stroke closed, remained separate or stood beside a tail. A continuous descending edge below the low forms, with the toe clear of the upper spur, would strengthen the comparison with 107006008–009. A return to the toe at body height would favour G64. The [book](../../parallel/index.html#175) still records one open location there.

## Reproduction

I used the [late definitions](../../parallel/review/late-guide/definitions.tsv) and [late key](../../parallel/review/late-guide/key.png) for scan 175, the [normal definitions](../../dictionary/10-review/visual/reader-guide/definitions.tsv) and [key](../../dictionary/10-review/visual/reader-guide/key.png) for scan 107, and [variants](../../dictionary/10-review/visual/reader-guide/variants.png) for both.

Run `sh evidence.sh` here to check the [indexed Yale files](../../../index.csv) by SHA-256 and reproduce the crops with libvips. Both originals were already local. I verified them on 22 December 2026 UTC. Run `python3 check.py` to verify the guide and note hashes, local links and [book comparison](book.tsv). No joined, split, tentative or G13 entries occur in the seven locations compared.
