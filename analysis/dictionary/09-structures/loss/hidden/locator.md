# Locator for the six Yale scans

I read the bottom five physical rows of writing on each leaf, following the slope of each line and including short rows. Row 1 is the lowest. The table counts the selected pairs from geometric left, capped at five per row. All 30 rows contained at least one candidate.

| Scan | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---:|---:|---:|---:|---:|
| 184 | 3 | 5 | 5 | 5 | 1 |
| 185 | 4 | 5 | 5 | 1 | 5 |
| 189 | 4 | 5 | 5 | 5 | 5 |
| 190 | 1 | 5 | 5 | 5 | 5 |
| 192 | 2 | 5 | 5 | 5 | 5 |
| 201 | 2 | 4 | 3 | 5 | 5 |

[Locations](locations.tsv) gives native pixels from the top left, increasing right and down. I estimated x at the centre of the first shaft at its foot and y at the nearby lower edge of the low writing, ignoring descending tails. I kept pairs crossed by a horizontal stroke. The coordinates are visual estimates. I used the original TIFFs listed in [the Yale index](../../../../../index.csv), with unrotated crops, grid lines and magnification for placement.

- On 185 the short fourth row ends near (900,2915). At x 1397 on row 3 only one upright appears to reach the lower writing.
- On 189 row 4 near x 915 two uprights below separate loops appear to run together. I included this as a possible pair.
- On 192 the bottom row runs from around (535,3150) to (1760,3230) as it slopes down to the right.
- On 201 row 2 around (2052,2945) only one shaft reaches the low writing. The right side turns back well above it. I left this out, as with the similar form at the left of row 4.

| Scan | Local Yale TIFF | Yale |
|---|---|---|
| 184 | [103v](../../../../../images/184_103v_1006255.tif) | [1006255](https://collections.library.yale.edu/download/tiff/1006255) |
| 185 | [104r](../../../../../images/185_104r_1006256.tif) | [1006256](https://collections.library.yale.edu/download/tiff/1006256) |
| 189 | [106r](../../../../../images/189_106r_1006260.tif) | [1006260](https://collections.library.yale.edu/download/tiff/1006260) |
| 190 | [106v](../../../../../images/190_106v_1006261.tif) | [1006261](https://collections.library.yale.edu/download/tiff/1006261) |
| 192 | [107v](../../../../../images/192_107v_1006263.tif) | [1006263](https://collections.library.yale.edu/download/tiff/1006263) |
| 201 | [114r](../../../../../images/201_114r_1006272.tif) | [1006272](https://collections.library.yale.edu/download/tiff/1006272) |
