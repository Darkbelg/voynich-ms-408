# Does the right foot belong to the ring?

On f17v both readers questioned G57 at 34006004 and 34014009. Both proposed G87. A small angular enclosure can look like either. An extra right leg changes how many free slants or hooks we can compare in the rest of the line.

## Check on eight further pages

On 19 December 2026 I picked two earlier G57, two G87, one G296 and one G75 on each of f18r through f21v. I excluded the three main packets and the area of the f18v guide example. [The selection script](../../feet.py) samples the remaining labelled, unrotated marks with seed 408. The two readers first recorded the right edge, closure and contacts in continuous lines, then compared the same photographic key. They did not see the labels in the table or plate. These 48 controls contribute **zero** to the count of question marks reviewed.

| Earlier group | Both proposed the earlier group | Other readings |
| --- | ---: | --- |
| G57 | 13 of 16 | Both proposed G87 three times |
| G87 | 16 of 16 | None |
| G296 | 6 of 8 | One reader included the crossing in two cases |
| G75 | 8 of 8 | None |

![Earlier G57 on the left and G87 on the right, one row per page](pairs.png)

The count ignores brackets. All three G87 proposals on earlier G57 have at least one reservation. At **38009013** the right edge hooks inward just below the floor. At **40005013** and **41008009** the clearest projecting stroke carries the high return of the next G63. I favour G87 for the low enclosure in those last two cases. It would take a separate projecting leg or a clear continuation of the arch into that slant to make G57 stronger.

The best counterexample to using closure alone is **42006018**. Its low pocket looks closed, but the right edge also projects in a distinct short toe. Both readers retained G57. Compare **39003027** and the clearer gap below the arch at **38010017**. Look for an independent right leg even if the left pocket seems closed, and trace the next hook to its foot before counting that stroke.

At **35016012** and **38001005** both readers described the left cup of a possible crossing. One scored the cup alone as G296 and the other scored the wider construction as G4. The comparison preserves this difference in scope.

The pattern crosses pages. The sample is small, selected using earlier labels, and the readers used the same guide. It does not measure overall accuracy or prove that either group represents a distinct letter. I kept all existing control labels. For a further test, select adjacent hooks first and compare the number of projecting legs on either side without filtering by the earlier ring label.

## Evidence

[Locations in original pixels](locations.tsv) · [First descriptions](1-raw.tsv) · [Second descriptions](2-raw.tsv) · [First readings](1-read.tsv) · [Second readings](2-read.tsv) · [Comparison](compare.tsv) · [Earlier labels](private.tsv) · [Local scans, Yale originals and source records](../../progress.md#ordinary-yale-colour-originals)

Run `python3 review/feet.py` from `analysis/parallel` to verify the sample, source hashes and comparison. Add `--write` to regenerate the comparison and plate. Orange bars indicate the earlier indexed widths.
