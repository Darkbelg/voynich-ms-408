# Does the running text look like Michael of Rhodes's Venetian?

**I would keep a known language in play. I would give little weight to a straight letter swap that preserves Michael's edited word divisions.** The Voynich groups have recognizable forms tied strongly to both ends. In the Venetian material the comparable pattern is strongest at the beginning. A convention for abbreviations, positional forms or where to leave gaps could produce the difference without changing the language.

On [f103r, line 4](windows/103r-4.png) ([Yale](https://collections.library.yale.edu/download/tiff/1006254), x540–1110, y375–453), look first at the crossed descending stem before a small oval and two high shafts. The next group lacks that stem. That alternation happens twice. Both [ZL](../../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt), line 6675) and [IT](../../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt), line 4343) give `qokedy.okedy.qokeey.okey`. The shape is real. Its status as a separate unit and the linguistic value of the gaps remain open.

## What held up, and what failed

I chose the commonest group starts and ends on f103r and f104v and the first four service pages, then tested them on f105r and f106v and the last three service pages. With lengths matched, the selected forms were more confined to their respective ends in MS 408. Reversal and joining doubtful gaps did not remove the discrepancy. Counting each spelling once weakened it. The two editions share conventions.

**The strongest counterexample is in Michael's own book.** The same procedure flagged a difference in both directions between his service record and his other material when each sample chose its own most frequent forms. Different topics changed the leaders. Keeping the same Italian letters on both sides removed the same-direction warning. This test can mistake a change of vocabulary for a change of writing system.

A narrower, retrospective check considered every form occurring at least 20 times. On the two reserved Yale leaves, ZL puts 112 of 114 q's first, 132 of 135 n's last and 321 of 371 y's last. In Michael's last three service pages even the most end-bound qualifying letter was final only 169 times in 338 occurrences. Two additional batches from the book also stayed below half. [Comparison](comparison.html) · [counts](extremes.csv). Treating final forms as separate symbols can produce this kind of contrast by construction. The result is a constraint on any proposed reading.

Without counting letters at all, repeated whole groups and repeated pairs were much more common in the service record. A single formulaic opening accounted for 153 of 422 matching pairs of two-group stretches. This tells us about these texts and the chosen cuts. It supplies no language key.

## The month labels are a separate case

The reader paired both April panels and both May panels before seeing the key. The reader already knew the zodiac carried month names, misread the June panel and left December unread. March and May fit the Amiens [gold headings](../north/check.png) ([Walters W.262](https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W262_tei.xml), ff3r and 5r) better than Michael's [heading row](windows/headed.png) ([Museo Galileo](https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_131b.html), p. 131b). April and August resist an exact match to Amiens. There is no demonstrated link from the labels to the language of the paragraphs.

**What would change my mind** is a fixed reading of recurring ink patterns that predicts unfamiliar combinations or a distant grammatical choice on new leaves better than comparable shuffled readings and a rule using only local shapes. It should first succeed on known writing. An [independent method proposal](challenge/method.md) describes the trial. We lack a defensible fixed reading, so that trial was not run.

## Evidence and reproduction

* [Running text, counterexamples and exact locations](running.md) · [all twelve labels and competing readings](months.md) · [source links](sources.md) · [metadata and SHA-256](sources.csv).
* [Initial design](design.md) · [extraction decisions](rules.md) · [additional genre challenge](genre-design.md) · [execution notes and limitations](run-notes.md). The genre challenge followed the primary result. The maxima and measured gap examples are descriptive.
* Two separate assignments, one visual and one methodological, with no nested agents. [First guesses](reader/first.md) · [continuous windows](reader/windows.md) · [context after the key](reader/context.md). The reader had no access to the earlier readings while recording these observations.
* [Window locations](windows.csv) · [edition-guided details](details.csv) · [extracted groups](extraction.csv) · [matched comparisons](matched.csv) · [whole-group repeats](repeats.csv) · [genre challenge](genre-matched.csv). Locations use original pixels from top left and exclude the right and bottom endpoints.
* Use the commands below from this folder. They regenerate derived files only. Python 3.9.6 and Pillow 11.3.0 were used. All sources are local. [Checksums of this investigation](SHA256SUMS) describe the delivered copies. Reproducing the random draws exactly may require the same Python version.

```sh
python3 windows.py
python3 details.py
python3 measure.py
python3 -B genre.py
python3 observations.py
python3 chart.py
python3 sources.py
python3 verify.py
```
