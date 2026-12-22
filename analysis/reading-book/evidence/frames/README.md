# Which side of the gap takes the extra sign?

Try a cut **after G75** in these families. Keep G1 with the following G87 and G3, and keep the extra low cups with the preceding G3, G2 or G5 through the ending. A long recurring sequence can cross this cut. These are candidates for aligning passages. No word or meaning is established.

## Two passages to compare

* [f81v, line 11](../../../../analysis/reading-book/index.html#148), ink 148011003–014, x1023–1418 y1073–1175. The same two locations on each side permit both openings. The indexed interval after G75 is 41 px before G1 and 36 px before unprefixed G87. [Audit](../../../../analysis/reading-book/evidence/frames/audit.tsv#L425) · [Local](../../../../images/148_81v_1006221.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006221)
* [f66r, line 2](../../../../analysis/reading-book/index.html#119), 119002023–027, 029–034 and 040–044, x1125–1939 y377–483. The book puts one, two and one G296 between G3 and G64. Intervals after G75 are 35, 27 and 22 px. **Exception** on line 15, 119015024–028, x1309–1561 y1322–1390. Here G64 precedes a 47 px interval and G75 sits 2 px from what follows. Leave the cut open. [Audit](../../../../analysis/reading-book/evidence/frames/audit.tsv#L1116) · [Exception](../../../../analysis/reading-book/evidence/frames/audit.tsv#L1136) · [Local](../../../../images/119_66r_1006192.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006192)

Examples found through the book after testing. Distances use indexed box edges. No independent ink judgment here. [Scan index and checksums](../../../../index.csv).

## Masked choice on the reserved scans

Given the [two alternatives](../../../../analysis/reading-book/evidence/frames/plan.md), predict the longer one without using gaps, page identity or line position. Counts are correct decisions.

| Choice | Pooled | One before | Two after | One before and two after | Two each side |
|---|---:|---:|---:|---:|---:|
| G1 present or absent before G87 and G3 | 539/1064 | **757** | 580 | 734 | 679 |
| Two G296 or one | 550/833 | 623 | 556 | **626** | 621 |

G1 occurs after G75 in 410/588 cases and after the other selected endings in 129/476. Restrict to at least 20 px before the opening, then match the scan and both locations following G3. Among 600 matched sites the difference is still +37.2 percentage points. Thirteen scans favour the prediction, two reverse it and three tie. No interval from the opening through the first location after G3 reaches 20 px in any of the 1,064 cases.

Two cups occur 195/317 times after G3 and 88/516 after G2 or G5. The difference is +46.0 points matching scan and ending. Before G75 alone versus G64 then G75 it is +19.4 points matching scan and two preceding locations. Just 1/833 cases has an interval of at least 20 px anywhere from the preceding sign through G75, versus 610/808 with that much room afterwards. The longer prediction model adds only three correct decisions over the immediate left neighbour.

A spacing convention, local copying or a regularly spaced compound could produce this. Recheck the two cuts on independent photographs before assigning grammatical roles. In particular, a reading requiring G1 after every G75 already fails in the working text.

## Reproduce

Run `python3 frames.py > results.txt` here. [Code](../../../../analysis/reading-book/evidence/frames/frames.py) · [Scores](../../../../analysis/reading-book/evidence/frames/results.txt) · [All test sites](../../../../analysis/reading-book/evidence/frames/audit.tsv) · [Input](../../../../analysis/reading-book/readings.js). Use straight fragments of the [common split](../../../../analysis/reading-book/evidence/design.md), omitting potential overlapping views 128, 132, 156, 164, 165, 171, 179 and 181. Pool variants and exclude uncertain or tentative windows. G13 stays expanded inside one location. Split parts and aliases do not create extra sites. Cup pairs require distinct locations. Only cuts within the same fragment qualify. Different questions can share ink.

Audit numbers in left, middle and right are G identifiers. The first interval precedes the immediately preceding sign, the second precedes the alternative. The final cup interval can reach beyond the listed window to the next known location. Gaps and boxes inherit editorial assumptions. Predictions shrink toward the development rate with ten observations of weight. Matched differences weight each stratum by the product of both sample sizes divided by their sum. None of 4,999 within-stratum shuffles equalled the main differences. Overlapping windows limit this check. A supplementary check retaining the first qualifying opening per line with single-part locations gives +38.2 points (182 matched sites).
