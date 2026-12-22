# Does “checks cough” survive the change to poppy?

**No expression passed the test.** On f44v, 20 of 24 matched botanical controls and 100 of all 121 controls did at least as well. This leaves “cough,” “root powder” and “honey” unread. It also suggests a practical restriction for further work. Check whether a repeated fragment comes from the meeting of two common run edges before treating it as one expression.

[Inspect the photographs and MS 408 Forms](index.html) · [Prediction](prediction.md) · [Scoring](scoring.md) · [Checksums of both plans](prediction.sha256) · [Results](tests.tsv)

## The prediction and result

[Macer’s Latin](../../claim-review/sources/macer-choulant-1832/deviribusherbaru00mace_djvu.txt) ([original](https://archive.org/download/deviribusherbaru00mace/deviribusherbaru00mace_djvu.txt), lines 5640–41, 6283–84, 4676–79) repeats *tussim compescit* after root powder with honey for elecampane and dragon arum. Black poppy has that expression in a seed and wine passage. The root and honey need not repeat with the cough. See the [five parallel excerpts](../history3/frames.tsv). No shared source or language with MS 408 is assumed.

The test kept all 19 certain sequences of 4–12 positions shared by f28r and f31r inside reading-book rows. Some are nested. The best on each test page is the one found on the fewest eligible botanical scans, breaking ties by length. The ranks count ties, include the target, and repeat the entire candidate search in every control. They are descriptive comparisons. No assumption of equal page lengths or independent phrases is needed to read the counts.

| Test passage | Distinct matches | Best candidate | Botanical scans containing it | All rank | Matched rank |
|---|---:|---|---:|---:|---:|
| [f44v](../../../images/088_44v_1006161.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006161) | 5 | 1.013 | 34 | 101/122 | 21/25 |
| [f6r](../../../images/013_6r_1006086.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006086) | 0 | — | — | 122/122 | 25/25 |
| [f90r1](../../../images/164_89v_part_and_90r_1006235.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006235) | 4 | 1.010 | 28 | 84/122 | 16/25 |

None meets the fixed top 5% condition. No pair of distinct candidates appears in the predicted order in both source rows within eight intervening positions. [Thistle and eryngo](pages.tsv) each beat f44v, while burdock and houseleek score lower. These comparison plants have overlapping historical uses. Their entries could still mention cough. On [scan 178](../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)), F153 and F162 share the f101r prose block, rows 10–19. The current book assigns no individual labels to them. Its eight matching fragments supply one pooled check. None can be allocated to either drawing from that alone.

## The ink and the competing explanation

On [f28r, 55011005–008](index.html#i55011005) ([Yale](https://collections.library.yale.edu/download/tiff/1006128), x588–744 y880–941) and [f31r, 61007019–022](index.html#i61007019) ([Yale](https://collections.library.yale.edu/download/tiff/1006134), x1074–1240 y904–980), a low oval and crossed loop precede a gap, then a pointed descending head and another oval. The same arrangement occurs three times each on f44v and f90r1. See [88002028–031](index.html#i88002028) and [164017006–009](index.html#i164017006). The diagonal below the eye varies in visibility. The central box gaps are 32 and 39 pixels on the source pages and 18–37 on those two poppies. Box gaps refer to editorial rectangles.

Across the current book, **254 of 256** instances divide solely after position two in both indexed runs and the trial divisions. The counterexample [f82r, 149011012–015](index.html#i149011012) ([Yale](https://collections.library.yale.edu/download/tiff/1006222)) has a central gap of only two pixels and no cut. [f107r](index.html#i191011008) ([Yale](https://collections.library.yale.edu/download/tiff/1006262)) also divides before the eye. A cross-gap phrase is possible. However, the proposed peony on [f93v](index.html#i168005018) ([Yale](https://collections.library.yale.edu/download/tiff/1006239)) also has three instances, and the shorter whole run 2.003 can start several lines on [f54v](index.html#i108006001) ([Yale](https://collections.library.yale.edu/download/tiff/1006181)) just as on f44v.

Two **exploratory** checks address the threefold repetition. Permuting complete indexed runs within their own lines produces 4.69 expected meetings of those two edges over the three poppies, with probability 0.306 of at least the observed six under that artificial ordering. Among 13,020 ordered triples of distinct scans drawn from the three matched control sets, 2,924 reach the poppy score for repetition. This takes the highest second-largest count across candidates, breaking ties by rarity. It allows any two pages to match. Neither check assumes manuscript run order is actually random. The overlap of the control sets precludes treating triples as independent trials.

## A weaker lead about the preparation

Two uncommon complete runs [occur together only on the source pair](pair-hits.tsv) among the eligible botanical scans. Neither reaches a large poppy. Their order reverses. Compare [f28r rows 8–9](index.html#i55015018) with [f31r rows 11 and 14](index.html#i61014012). This is compatible with a change of preparation, but no independently identified ingredient fixes either meaning. In a post hoc comparison, 15/576 matched page pairs and 512/7,260 unrestricted control pairs also share two whole runs each found on eight or fewer scans. Local clustering matters. Four of the six pages with the shorter run lie within scans 53–61.

The second run has a low cup and three short slants before the returning bowl. If the first slant belongs to a pocket, compare [55015008–009](index.html#i55015008) on that very row and [88002025–026](index.html#i88002025). Their registered form has a pocket, two free slants and bowl. It occurs as a whole run on 116/126 botanical scans. The first junction on f28r is ambiguous. I preserved the inventory. An independent comparison of these junctions and a successful prediction on a different powdered-root preparation would be needed to advance this lead.

## Reproduction

Run these commands from the repository root with Python, libvips and Pillow.

```sh
python3 analysis/translation/cough/search.py
python3 analysis/translation/cough/pair.py
python3 analysis/translation/cough/edges.py
python3 analysis/translation/cough/verify.py
python3 analysis/translation/cough/check.py
```

[Corpus](../corpus.py) · [Candidate list](candidates.tsv) · [All primary hits](occurrences.tsv) · [Controls](controls.tsv) · [Ordered pairs](order.tsv) · [Repetition](repeat.tsv) · [Edge permutations](edges.tsv) · [Pair test](pair.tsv) · [Pair controls](pair-controls.tsv) · [Families](families.tsv) · [Ink observations](observations.tsv) · [Locations](sample-locations.tsv) · [Counting audit](audit.tsv) · [Counts](audit-counts.tsv) · [Originals and hashes](scans.tsv)

The two plans preceded sequence comparisons. The project had already inspected these pages for other reasons. Strict means current distinctions retained, including G13 as a whole with recorded slants. A plain G3 can still lack a reviewed left-tip assignment. The exploratory modes separately use whole indexed or trial runs of at least three, expand G13, pool recorded variants to base codes, allow known tentative positions, or mask any one position in lengths 5–12, including a possible unresolved mark only at that slot. No exploratory mode places f44v first in its matched set. The matched distance controls length and group proportions approximately, without a separate scribe attribution. The [photograph register](scans.tsv) inherits the date notation from the [project source register](../../reproductive-tests/01-plants/sources.csv). No book data was changed.
