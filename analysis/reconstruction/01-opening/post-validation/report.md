# Opening leaves after validation

**Eight newly released Yale faces were inspected in full-width strips by their original pairs.** All 16 accounts are filed. There is no known unviewed strip or outstanding visible primary run. Several contours remain undecidable. The [location register](limits.md) gives the boundaries, exclusions, five coverage checks and three cases requiring adjacent views. This release stands alone. The eight faces remain excluded from both prior development releases.

## What was recorded

[Reader records](spans.tsv) contains 1,877 short descriptions and intervals. Of these, 1,488 are ink, 154 isolated features, 115 drawing, 96 blank and 24 unreadable. There are no explicit unfinished flags. The [scan table](coverage.csv) gives counts for both readers per scan. These are repeated descriptions of the same pixels, not counts of distinct written units. Some readers use isolated for visible traces whose origin is uncertain. Other uncertainties are expressed in the alternatives and original notes.

[Original reports](readers.md) · [Ledger](ledger.csv) · [Actual assignments](assignment.csv) · [TIFFs, Yale URLs and crops](sources.md) · [Metadata and hashes](sources.csv) · [Method](method.md)

The lead worked at High. Eight existing Low readers resumed with their inherited model and contexts. Their scan orders were r01 007→008, r02 008→007, r03 021→022, r04 022→021, r05 033→034, r06 034→033, r09 059→060 and r10 060→059. The [filtered roster](pairs.csv) and [geometry](navigation.csv) are the only coordination data used. No replacement, outside research, validator data, previous reading or new role was used. Resumed contexts can retain memories, and the same TIFF is the evidence for every account. Readers were given no comparison notes or lead tracks. Pairs were compared after both accounts for a face were filed.

## Reading the evidence

[Eight comparisons](comparisons.md) give the spatial evidence and unresolved alternatives. On 022 the readers give different slant counts for exactly the same x995–1107 y518–566 box. The entry to the long returning arc explains the difference. On 033 the small [upper marginal line](details/11.png) has two breaks in legibility, around x1096–1203 and x1292–1410. It is recorded separately from the rows beside the three blue heads. On 059 an outlined leaf point divides two short levels already separated from the longer writing by the stem. On 060 the faint lower bands may show through from elsewhere. No marks were restored from another example.

The [lead descriptions](lead-bands.tsv) follow 134 visually located stretches in 687 short records. Their y bounds are context windows, as [documented](method.md). [Additional marks](lead-marks.tsv) and [lead observations](lead.md) are separate. No lead row enters the paired TSV. [Run extents](runs.csv), [track references](tracks.csv) and [registration by position](registration.csv) preserve alternate divisions. The screen reports 707 ink or isolated records with full horizontal support, 899 with partial support and 36 without a readable counterpart. The [manual check](limits.md) found corresponding ink for the two latter records classified as ink. The other 34 are isolated features. None of these scores certifies identification or completeness.

The eight readers left gap_px blank. Their convention was measured clear columns preceding the record in increasing x. [Separate luminance measurements](measurements.csv) give 29 targeted checks, with widths at both settings for 22. The selected interval around x982 in the upper margin on 033 changes from 17 to 38 pixels with contrast. Pixel clearance is no basis here for imposing a word division.

## Execution and integrity

The resumed sessions initially showed running without output. Status waits returned “Wait timed out.” I interrupted r04 once and resumed that same session. R04 confirmed that the interruption preceded all reading and filing. R01 reported a grouped display omitted H and I of 007 and G of 008. Those strips were inspected separately, including a repeat view of J on 007. No error string was reported for the display omissions. All eight readers finished. No requested scan or inspection step was skipped. The 24 [unreadable records](unresolved.csv) remain unresolved. The [three cross-strip bounds](crop-limits.csv) are unchanged and supported by neighboring strips within the same TIFF.

Source hashes, dimensions and byte sizes were checked against the local index. The 80 native strips and 27 unscaled details were compared to the TIFF pixels. The [release check](seal.py) verifies the filed record contents against the combined table, original-frame bounds, coverage entries and offline links. The separate `frozen.sha256` lists the release files and all eight original TIFFs by relative path, excluding the manifest itself. Verify from this directory with `shasum -a 256 -c frozen.sha256`. The two earlier releases were left untouched.
