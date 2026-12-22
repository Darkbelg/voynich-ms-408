# What varies within a line?

Two ordinary Yale colour passages from earlier dictionary work. I chose f2r to revisit Group 13 and f115r to compare a more crowded passage. These are familiar examples. They cannot establish how common a feature is across the book. Coordinates refer to the full photographs, measured from the top left. The two details have different display scales.

## Separate observations

The two readers examined the passages independently. Their observations are recorded separately here in summary.

**Reader A** saw paired looped uprights, small stacked loops and low curves joined by a bar in both passages. On f115r a descending line appears to touch the stacked loops below near (277, 401). On f2r a comparable stroke near (447, 760) ends clear of the row below. Grouping by contact alone could combine ink from two rows.

**Reader B** described f115r as darker and more tightly packed than f2r. On f115r at x460–550, y310–345 a horizontal joins low hooks and the next curve touches a loop. On f2r at x1055–1140, y635–705 a low bar crosses both tall uprights and ends in a hook. The reader left the sign boundaries open in both cases.

## My comparison

Both passages have a narrow band of low writing. Rounded cups, small loops and short slants occupy that band. One or two upright strokes can reach well above it. Fine tails run below it. The f115r rows are closer together and the strokes appear darker. Ink condition and photography could affect that contrast. Neither spacing nor darkness identifies a writer.

### f2r

![First rows on either side of the plant, with original pixel rulers](style-2r.png)

[Local photograph](../../images/005_2r_1006078.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006078) · [Recorded positions](../dictionary/10-review/visual/readings/005.txt#L2)

In the first row, both examples immediately follow small stacked loops. Between the right leg of the low arch and the broad returning curve I see one short slant at x546–630, y515–555 and two at x922–1014, y502–547. The first return has another curve directly to its right. The second faces a gap. A general change in page style cannot explain the difference by itself. The available room and the next stroke could still matter.

The [reader guide](../dictionary/10-review/handover/READER.md#L19) specifies where to count and the [verification guide](../dictionary/10-review/handover/VERIFY.md#L7) repeats the convention. Agreement on that count cannot establish how many written signs the sequence represents.

### f115r

![Close rows with differing lengths of high bars](style-115r.png)

[Local photograph](../../images/203_115r_1006274.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006274)

Compare x236–312 and x503–692, y170–275. In both, one long upright reaches the low writing and a lower arm bends to the left. The upper portion of the second stretches much farther right over the neighbouring forms. Recording the extension separately lets us compare the uprights without losing the difference.

## A test for future comparisons

Before consulting sign groups, describe the low writing height, tilt, stroke thickness, spacing and joins across a few continuous rows. Look for changes shared by several different shapes. For a particular contrast, keep the neighbours, space available and position in the line as similar as possible. On a fresh passage, check whether the contrast survives those controls. For Group 13, look for both slant counts before a gap and both before a close following curve. Keep the counts visible while the interpretation remains open.

The [source index](../../index.csv) gives file checksums and Yale identifiers for scans 5 and 203. To reproduce the details from the project root, run

```sh
python3 analysis/dictionary/10-review/show_ink.py analysis/writing-movements/style-2r.png 5 400 414 1300 804 --zoom 1.4
python3 analysis/dictionary/10-review/show_ink.py analysis/writing-movements/style-115r.png 203 200 150 1300 505 --zoom 1.25
```
