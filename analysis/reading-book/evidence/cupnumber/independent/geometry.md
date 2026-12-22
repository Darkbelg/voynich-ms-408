# Which two points distinguish one cup from two?

**Measure horizontally from three quarters across the G3 box to the centre of G64.** In this edition, try two when the distance exceeds 46.625 px and one otherwise. This predicts 59 of 62 reserve assignments. It helps check a reading when both neighbours survive. The boxes themselves reflect editorial segmentation, so this cannot establish what the writer intended or what a cup means.

On [f81r line 9](../../../../../analysis/reading-book/index.html#147/147009008/0), ink 147009008–019 at x719–1154 y1230–1337, the two left-edge distances are 70 and 75 px. Both suggest two. Measuring inside the adjacent boxes gives **44.25 and 54.75 px**, correctly distinguishing one and two. The book assigns both of the latter cups to ink 147009017. [Local photograph](../../../../../images/147_81r_1006220.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006220)

The strongest counterexample is [f80r line 16](../../../../../analysis/reading-book/index.html#145/145006008/0), ink 145006008–014 at x494–656 y790–854. The book gives two at 40.5 px. The other reserve misses are a single at 46.75 (192008038) and a double at 46.25 (199034038). These examples come from a numerical search of the book. I did not reassess the ink. [Local f80r](../../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218)

| Horizontal measure | Development | Reserve | Reserve cutoff |
|---|---:|---:|---:|
| G3 left to G64 left | 537/658 | 49/62 | 64.25 px |
| Same divided by scan median G87 width | 517/658 | 52/62 | 2.143452 |
| Same divided by G87 left to G3 right | 524/658 | 53/62 | 0.840375 |
| Three quarters across G3 to centre of G64 | 597/658 | 59/62 | 46.625 px |

The last measure recovers 30/31 singles and 29/31 doubles, improving over left edges on six reserve scans, losing on one and tying on three. It ranks the double higher in 85/85 unlike pairs on the same scan, with the single above in 50, below in 32 and on the same row in three. The pairs reuse sites from just eight scans. In development it scores 3,195/3,238, counting two ties as half each.

Use the [strict count](../../../../../analysis/reading-book/evidence/cupnumber/independent/README.md) with one or two G296, adding two G296 sharing a physical ID (18 development and three reserve). G13 is expanded. The scan median includes all firm single-site G87, including labels. Use only outer boxes for prediction. Fit the midpoint between class medians on development scans outside each target fold. Reserve uses all development scans. I saw the three baseline scores before screening 15 fixed and six fitted measurements on development alone. I chose the highest scoring fixed measure before evaluating it on reserve. The reserve is exploratory.

Run `python3 -B analysis/reading-book/evidence/cupnumber/independent/geometry.py` from the root. [Code](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry.py) · [Selection note](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-plan.md) · [Screen](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-screen.tsv) · [Fold cutoffs](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-scores.tsv) · [All cases](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-cases.tsv) · [Row orders](../../../../../analysis/reading-book/evidence/cupnumber/independent/geometry-order.tsv)
