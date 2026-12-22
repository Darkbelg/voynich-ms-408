# Source record

Both files were already present. The [filtered provenance table](provenance.csv) records the institutional source, original download URL, local path, dimensions, byte count and indexed SHA-256. The filesystem creation times on 17 December 2026 are local metadata. No independent acquisition times or edition numbers were available from the two index entries. No external retrieval was needed.

| Yale scan | Local image | Original | Overview |
|---|---|---|---|
| 173 | [96r TIFF](../../../../images/173_96r_1006244.tif) | [Yale 1006244](https://collections.library.yale.edu/download/tiff/1006244) | [JPEG](context/173.jpg) |
| 174 | [96v TIFF](../../../../images/174_96v_1006245.tif) | [Yale 1006245](https://collections.library.yale.edu/download/tiff/1006245) | [JPEG](context/174.jpg) |

The permitted rows of the local [image index](../../../../index.csv) are keyed by order 173 and 174. The two team 05 entries in post-validation-pairs.csv and corresponding geometry in post-validation-navigation.csv are preserved in [assignment.csv](assignment.csv) and [navigation.csv](navigation.csv). The latter are navigation data only. No free-text notes were used. The TIFFs remain in their original locations. Run `shasum -a 256 -c inputs.sha256` here to check those files offline.

[prepare.py](prepare.py) checks the source hashes and dimensions and generates overview JPEGs bounded by 1200 × 1550. [tiles.py](tiles.py) extracts the native PNGs in [guide.tsv](guide.tsv) directly from the TIFFs. [focus.py](focus.py) records separate enlarged details for the lead. Derivatives were made with Pillow 11.3.0 without rotation or contrast changes. Coordinates refer to the unscaled TIFF, x increasing rightward, y downward, origin at the upper left and exclusive ends. Subtract the crop's first two coordinates to locate the same pixel inside a native tile. Multiply that difference by two in the lead details. Overviews are for orientation only.
