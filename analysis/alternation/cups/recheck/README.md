# Do the illustrated definitions settle the 148 open cases?

[Continue to the whole-book comparison](../../../cup-audit/index.html) across 203 scans.

[Inspect the 148](../index.html#recheck) · [17 corrections](../index.html#latest) · [42 still open in the original set](../index.html#pending) · [44 comparisons](../index.html#controls) · [Source photographs](design/sources.tsv)

**The visual book now has 16 corrections in the 148 cases, plus one in the comparison set.** For 90 of the 148, both new readers matched the earlier guides with at least likely confidence. This gives us 106 usable working readings. Keep the 42 open stretches identifiable in tests of repeated passages. They retain their prior guides. No unreadable status or question mark changed.

| Set | Match with confidence | Both propose a change | Same answer with reservations | Different answers | Revised after inspection | Still open |
|---|---:|---:|---:|---:|---:|---:|
| Previously open | 90 | 20 | 28 | 10 | 16 | 42 |
| Other locations | 40 | 1 | 3 | 0 | 1 | 3 |

The first four columns partition each sample. The final two give outcomes after checking the photographs. I left four shared proposals open because the top looked worn or the right boundary remained unclear. The [complete paired record](results/paired.tsv) retains all 384 readings including reservations. The [editorial record](results/verdicts.tsv) identifies each decision. NONE means a stroke belongs entirely to a neighbouring guide. The [display changes](../../../parallel/guided-cups.tsv) record the actual group and pixel bounds. Eight splits, seven mergers and adjustments to the bounds at two more locations add one symbol overall. The two locations with adjusted bounds each have two separately numbered guides. The earlier index and every original number remain intact.

## What changed the most

**All 19 disagreements by exactly two cups next to G5 now have matching proposals.** Sixteen support the old reading, two reveal a missing cup and one remains tentative. At [195007003](../../../parallel/index.html?lines#195/0/195007003/1) on f111r the raised mark and joined pair belong to G5. There is one extra cup before the stack. Compare [195001032](../../../parallel/index.html?lines#195/0/195001032/1) at x1364–1397 y185–211 and [195021040](../../../parallel/index.html?lines#195/0/195021040/1) at x1776–1810 y1240–1264. Each has two additional cups before upright shafts. Counting only one had concealed a repeat of ◉ ● ● ■. [See the 19](../index.html#raised) · [Local f111r](../../../../images/195_111r_1006266.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006266)

**Line 37 is the clearest limit.** On [f111r line 37](../../../parallel/index.html?lines#195/0/195037020/1), the three feet at x992–1045 y2142–2161 remain visible. Both new readers tentatively preferred ● ◆. The upper contact near x1025–1028 y2145 is thinner than the bar on line 38 and the last two tops curve towards each other. I cannot distinguish a light bar from touching tips. Retain the prior ● ● ● with the alternative visible. Both readings should be tested. See the [enlargements](results/evidence.png), last row, centre, and the [whole strip](../../../readings-g7/details/195.png).

**A G7 comparison changed too.** At [f107r line 13](../../../parallel/index.html?lines#191/0/191013001/1), x331–460 y844–934, the long return of the single shaft runs directly into the curl on the left. Both readers saw no independent top to a cup. I joined 191013002 to 191013001. A separate cup abutting the return remains possible. An analysis starting immediately after △ should test that alternative. [Wider context](results/start191.png) · [Local scan](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262)

## What this comparison establishes

The [plan](design/plan.md) fixed all 148 targets and added 44 previously untested examples from scans 183–194. Eight pairs of AI readers received the [definitions, labelled examples and location instructions](design/assignment.md) from the outset. The coloured ticks on the edges of the [sheets](sheets/) mark one requested span regardless of how many earlier guides it contained. They do not encode a proposed boundary inside it. The [locations](design/private.tsv) preserve exact coordinates. We checked for overlap with guide examples. All readers share model and guide biases.

The previous study used a less precise starting point, asked for counts and links and supplied no illustrated guide to readers. This time readers received exact outside limits and gave G numbers. Those changes occurred together. The improvement cannot be attributed to the dictionary alone. The extra 44 are comparisons with a fallible book. They cannot establish accuracy throughout the manuscript.

The full [source register](design/sources.tsv) covers all 203 colour scans with G2 or G296 in the starting projection, including the subsets here. File paths in that register are relative to this directory. Each TIFF was checked against its stored SHA-256. The files [book.tsv](design/book.tsv) and [whole.tsv](design/whole.tsv) record the pre-recheck projection and runs. An indexed run is a locator. It need not be a word.

## Reproduce

From this directory, verify the input and reader records with the commands below. The saved reader files stay fixed. For the gallery, run the publisher and browser tests in the parent directory after rebuilding the book. Context sheets 1 through 12 show the numbered decisions in rows of four. The top left of each enlargement is 46 pixels right and 24 below the wider crop origin in the paired record. The evidence sheet uses the custom order in [details.py](details.py). [traces.py](traces.py) prints local colour contrast for selected ambiguous tips. It does not choose the reading.

```sh
sha256sum --quiet -c design/input.sha256 design/readers.sha256
python3 compare.py
python3 decisions.py
(cd ../../../parallel && python3 build.py && python3 check.py && node lines/audit.cjs)
(cd .. && python3 publish.py && python3 verify.py)
```
