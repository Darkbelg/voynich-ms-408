# Do G3 ■ and G7 △ distinguish two readings?

**Keep the two shapes distinct in the transcription.** The next low shape helps predict where △ occurs. The evidence still fits two letters with different spelling constraints, two ways of writing the same unit, or a longer combination that includes the low shape. Neither a sound nor a meaning has passed the test.

[Compare the ink](index.html) · [All 98 complete runs](index.html#exact////0) · [Occurrence list](occurrences.tsv) · [Check the gaps](audit/README.md)

## What changes in the ink

On **f113r** two uprights reach the low writing on line 4. On line 16 one reaches it, with a branch returning partway down. The pair of low cups with a shared top follows both. The book records the rest alike. Both runs have clear gaps on both sides. On **f115r** the two shapes occur on the same row, with a doubtful gap between the runs.

![The two forms on f113r and f115r with their recorded signs underneath](pair.png)

- **f113r** [line 4](examples/upper.png) x1055–1264 y346–442 and [line 16](examples/lower.png) x1024–1220 y1040–1160. [Local TIFF](../../images/199_113r_1006270.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006270).
- **f115r** [line 19 in context](../symbol-patterns/row19.png) x1765–2192 y1330–1455. [Local TIFF](../../images/203_115r_1006274.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006274).

These examples came from the visual book. The two readers who checked unlabelled details counted uprights without seeing the proposed groups. On 21 of 22 sampled target runs both counts agree with the book. One reader left the shaft count open in [window 02](ink/packet/02.png). The other was unsure about the following bar in [05](ink/packet/05.png). Six other windows served as controls. [Reader A](ink/a.tsv) · [Reader B](ink/b.tsv) · [Joined results with ink numbers](ink/checked.tsv).

## The pattern that held up

Each blank below is one position in the book. ◆ is G2, the low pair with a shared top. ● is G296, a single cup. A complete run uses the book's proposed divisions. A firm edge is a clear gap or the end of a segment.

| Recorded pattern | ■ G3 | △ G7 | ■ with firm edges | △ with firm edges |
|---|---:|---:|---:|---:|
| [◇▲＿●★✚](index.html#short////0) | 347 | 0 | 89 | 0 |
| [◇▲＿◆●★✚](index.html#exact////0) | 62 | 36 | 16 | 16 |
| [◇▲＿●●★✚](index.html#double////0) | 369 | 2 | 99 | 1 |

The two seven-sign forms from f115r occur across 34 scans representing 22 folio groups. Fifteen scans have both. The apparent 62 to 36 advantage disappears when both edges must be firm. **66 of the 98 runs have a doubtful outer gap.** With strictly clear gaps on both sides the counts are 14 and 16. One further △ sequence has an extra ★ on f115r. Reordering overlapping marks could add a doubtful case on f114v. See the [independent enumeration](audit/matches.tsv) for original coordinates, source links, turns, repeated views and alternate orders.

The strongest contrast is the missing △ in the first row. Even ignoring gaps inside each segment yields no instance. The last row keeps the length fixed while changing the low shape. [Two exceptions](index.html#double/△///0) show why a general ban on △ before ● would go too far. See [f107v](examples/rare1.png) and [f113r](examples/rare2.png). [Counts and controls](controls.tsv).

### A prediction made before opening the reserved results

One agent chose five related patterns using the development pages. We excluded the motivating pair and its shorter version. The agent predicted at least 20% △ with ◆ and at most 5% without it. The five patterns differ in the beginning or ending of the run. The percentages apply to the combined sample.

| Reserved pattern | △ without ◆ | △ with ◆ after the blank |
|---|---:|---:|
| ＿●✚ | 0/16 | 4/24 |
| ＿●★✚ | 0/49 | 16/41 |
| ▲＿●✚ | 0/59 | 7/35 |
| ▲＿●★✚ | 0/159 | 18/41 |
| ◇▲＿●✚ | 0/81 | 4/26 |
| **All five** | **[0/364](index.html#without////0)** | **[49/167](index.html#with////0)** |
| Both edges firm | 0/83 | 14/51 |

All five comparisons point the same way. The development pages contain [three exceptions without ◆](index.html#rare////0). In a further length check on the reserved pages, replacing ◆ with another ● yielded 6 △ in 398 runs. [Initial prediction](variants/README.md) · [Counts](variants.tsv) · [Individual runs](predicted-runs.tsv) · [Extra comparisons](controls.txt).

**What about available space?** Restricting the comparison to writing below the preceding row still gives 27/133 versus 0/307. Matching scan, pattern and position relative to the preceding row leaves 17 comparisons with a higher △ rate beside ◆ and 25 ties. Requiring the very same row leaves just three comparisons. [f78v line 10](examples/reverse.png) changes from ■ to △◆. [f80r line 12](examples/both.png) keeps ■ in both versions, as does the third pair. The presence of ◆ leaves both choices possible. [Layout checks](layout.txt) · [f78v local](../../images/142_78v_1006215.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006215) · [f80r local](../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218).

## What the surrounding writing predicts

A second agent used the next run of writing to predict the tall shape in the original seven-sign pair. The [rule](text/forecast.md) scored 29/37 in development. On reserved pages it scored **22/42**, with 11/24 ■ and 11/18 △ correct. Guessing ■ throughout gets 24/42. The agent's score averaged over the two forms tied a simple preceding-gap rule at 53.5%. On firm edges alone it scored 7/15. The preceding run also showed little separation. [Breakdown by sample and folio group](results.txt).

We also trained on 3,952 positions in 222 other patterns, excluding the motivating pair. A model using the inside of the run and section guessed all 42 as ■. Adding placement and gaps raised correct guesses to 28/42 and lowered mean squared probability error from .286 to .222. Adding surrounding writing as well gave 29/42 but found only 6 of 18 △ instead of 9, with error .225. It improved probability error in four of ten folio groups and slightly improved it on the 15 firm cases. There is no dependable gain from neighbouring runs here. [Model plan](model-plan.md) · [Results](model.txt) · [Predictions](probabilities.tsv).

All five reserved top-row examples were △, three on f104r alone. Compare [f104r line 1](examples/opening.png) with [line 12](examples/inside.png), where ■ appears. [Local TIFF](../../images/185_104r_1006256.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006256). Both forms also occur on [rows assigned to stars](margin.txt). A margin or a line opening does not settle the reading. [Earlier tests and Bouchard's work](prior.md) document the shared layout assumptions, including the 60-pixel margin.

### Does the writer use the two as a pair?

[Compare the two orders](index.html#examples////4). On [f78r line 1](examples/together.png), x778–1193 y461–577, the book reads ◇▲△◆●★✚ followed by ◇▲■●★✚ with a clear gap. [Local TIFF](../../images/141_78r_1006214.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006214). On [f108r line 21](examples/f108r.png), x1418–1838 y1398–1525, the order reverses with a possible gap. [Local TIFF](../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264).

Here **two things change**. The second version lacks ◆ as well as having a different tall form. This particular pair shares a segment five times and is adjacent twice. Randomly reordering those segments would give about one adjacent pair on average. These examples emerged during exploration. They provide little evidence for a fixed expression. [Adjacent runs](neighbours.txt) · [All matched pairs](side-by-side.tsv).

## What the pictures tell us

Two readers independently inspected 167 anonymous points on 34 reduced colour views. Both placed all 98 complete runs and the embedded sequence in continuous writing. The two points they judged to be picture labels were controls, [P21 point 1](visual/pages/P21.jpg) and [P29 point 2](visual/pages/P29.jpg). The other 66 controls also fell in continuous writing. The controls came from the same pages and were rarely labels. The exercise found no object to name. It has little power to exclude an association inside the text.

The late starred pages contain 70 of the 98, the figure section 19, the foldout five, early pages two, transition pages one and plants and jars one. None occurs as a whole run in the wheel section. These are broad scan ranges. Both forms occur in the two largest groups. [Reader A](visual/a.md) · [Reader B](visual/b.md) · [Coordinates and classifications](visual/checked.tsv) · [Counts by region](controls.txt).

## Consequences for reading

Treat the two shapes as distinct when searching. For a damaged example with the first pattern above, check for a missed bar before accepting △. Preserve the uncertainty if the scan cannot decide it. No group assignments changed.

The h/k analogy remains plausible. Two letters could each have preferred neighbours. A single sign written differently depending on available space and the following strokes would also explain much of this. The strongest challenge to a simple handwriting rule is the persistence of both forms with the same surrounding signs and similar room on f115r. They could also belong to larger units. We cannot identify a word or assign sounds from these tests.

The next discriminating evidence would be **separate, repeatable associations with identifiable referents** after matching placement and following strokes. The [catalogue](families.tsv) lists 357 patterns of four or more known signs that take either tall form with everything else fixed. In 137, each form recurs in at least two folio groups. These provide search targets for such a test. Any proposed reading should predict fresh occurrences before their illustrations are inspected.

## Scope and reproducibility

Eight agents divided the work among two ink readers, two page readers, two prediction tasks, an independent inventory check and a prior-work review. Separate passes share the same underlying scans, project index and model family. The reader agreement measures reproducibility within those limits.

The [plan](plan.md) and [split](data/split.tsv) keep both faces and overlapping views together. Odd groups supplied 102 development scans, even groups 99 reserved scans. f115r/v supplied the other 19 complete examples on two scans and were kept separate. The reserved passages were withheld from the two agents making predictions. The project had studied these pages earlier, and overall substring counts were already known. The independent audit covered all 213 scans. See the [data guide](data/guide.md) for masked marks and divisions. The family agent also reported counts for shorter strings. The main catalogue uses a four-sign minimum.

All images derive from ordinary Yale colour photographs. The [source register](../grounding/sources.tsv) records local paths, Yale links, retrieval dates and checksums. The [gallery](index.html) links every detail to the source file, Yale and the corresponding ink in the visual book. [Crop coordinates](plates.py) use x, y, width and height in original pixels. The two forecast files, model plan and data are covered by [prediction](predictions.sha256) and [input](inputs.sha256) checksums. The viewer script changed during the study. Repeating the projection with the later version reproduced every input table and the audit table byte for byte. See the [verification log](verification.txt) and [checksums](verified.sha256). The log includes the later audit input digest. The viewer can change independently of the data. Use the projection check to test whether an interface update affected the recorded runs.

Run these commands from this directory with Python 3, Node, libvips and Chrome. The recorded human-readable agent observations remain fixed inputs to the scoring scripts.

```sh
sha256sum --quiet -c predictions.sha256 verified.sha256
python3 check.py
python3 make.py
python3 packets.py
node audit/audit.cjs
bash audit/details.sh
python3 text/forecast.py
python3 variants/variants.py
python3 study.py > results.txt
python3 model.py > model.txt
python3 controls.py > controls.txt
python3 layout.py > layout.txt
python3 neighbours.py > neighbours.txt
python3 margin_compare.py > margin.txt
python3 plates.py
python3 gallery.py
python3 verify.py
```

