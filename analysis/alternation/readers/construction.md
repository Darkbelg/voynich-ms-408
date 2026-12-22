# Can a neighbouring bridge predict the shaft count by construction?

I traced the code and checked selected examples from the existing readings. This was an audit with the labels visible.

The [dictionary parser](../../dictionary/10-review/indexing.py#L131-L172) accepts the reader’s sign and part boundaries. The [book](../../parallel/build.py#L61-L76) takes saved decisions or proposals, then [displays local joins and divisions](../../parallel/viewer.js#L119-L159). I found no rule that chooses G7 or G3 from the next cup. But the [guide](../../dictionary/10-review/visual/reader-guide/definitions.tsv#L3-L8) asks readers to check where the shaft ends relative to the low bar. A bar *through* the stem(s) can remove both the tall form and its neighbouring pair from an adjacency count as G6 or G4. [Expanding either crossing](../../parallel/viewer.js#L27) into a tall form followed by G2 would impose an order on intersecting strokes.

On [f114v](../../../images/202_114v_1006273.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006273), [manifest](../../dictionary/10-review/corpus/sources.csv#L203)), line 11, x1586–1790 y832–897, I see a high return over one full shaft, a cup to its left and a low bar beginning to its right. Ink 202011025 went from [one G4](../../dictionary/10-review/visual/readings/202.txt#L111) to [G296 G7 G2](../../parallel/114v/details.tsv#L4-L6) in [one decision](../../parallel/114v/decisions.tsv#L51-L52). The resulting neighbours share one source ID. A separate bar can also follow two shafts on [the same row](../../dictionary/10-review/visual/readings/202.txt#L106), x569–701 y885–950. Conversely [f103r](../../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254), [manifest](../../dictionary/10-review/corpus/sources.csv#L184)), [line 13](../../dictionary/10-review/visual/readings/183.txt#L199), x1760–1847 y810–874, has a single shaft and returning arm followed by two low cups with no clear shared top stroke.

## Negative control

Hold the tall form fixed. In the [earlier comparison](../../readings-g7/README.md#L73-L74) on [f111r](../../../images/195_111r_1006266.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006266), [manifest](../../dictionary/10-review/corpus/sources.csv#L196)), x872–1097 y2016–2251, the book gives all three the ending G2 G296 G64 G75.

| Start | Shafts | Low turns before the stacked loops |
|---|---:|---|
| [195036018](../../dictionary/10-review/visual/readings/195.txt#L481) | 1 | Three, first two clearly bridged |
| [195037018](../../dictionary/10-review/visual/readings/195.txt#L493) | 2 | Three, possible link over the last two |
| [195038014](../../dictionary/10-review/visual/readings/195.txt#L507) | 2 | Apparently four, strong bar over the middle two. The entry says “Three under low bar” within the run. |

Have readers count turns and locate bar endpoints with the tall form hidden. Compare the two G3 rows first. If even that pair differs, a matching coded ending across G7 and G3 cannot by itself show substitution. Keep physical matches for a reading test. These cases give no translation.
