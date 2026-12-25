# Where the 9-shaped curl falls in the starred passages

24 December 2026 · [47 photographs](index.html) · [Independent observations](readers.md) · [Plan](../README.md) · [S8, S9, S10, D30 and D33](../../../HYPOTHESES.md#ranked-assumptions)

**Read up to the curl first.** In this particular sequence the space after the descending curl is consistently larger than the space before it. This gives us a practical place to align short stretches of writing. We still cannot predict a turn from one part of an entry to another, or say what the curl supplies.

![Middle row of f103r, with two lobes, a descending curl, a space and a pair of low cups](ink/103r.png)

On the middle line of [f103r](../../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254)), follow the two lobes into the small pocket with the long descending right edge. Then look for two low cups with a bar across them. At **183030024–026**, x1326–1469 y1798–1865, the two readers saw about 4 pixels between the low bodies on the left and 39–40 pixels before the barred pair. The thin diagonal above the bar comes from the preceding line.

## The local break

The selection considered consecutive physical positions, ignoring the book’s word divisions. Two sequences tied at 26 qualifying earlier entries. The [earlier ink number](candidates.tsv#L2) chose G64, G75 and G2. Nothing in that tie favoured an abbreviation. The other sequence began at 184005033. We left it out of the later comparison.

After the coverage check, I investigated the spacing separately. The [book divides all 47 qualifying examples](boundary.tsv) immediately after the curl. It calls 21 divisions clear and 26 possible. In 46 the two lobes and the curl end a longer run. In all 47 the barred pair begins a run that continues. These are editorial divisions. We therefore inspected every site on the photographs.

| Independently reviewed sites | Both readers found more room after the curl | Median gap before, A and B | Median gap after, A and B |
|---|---:|---:|---:|
| Earlier | 26 of 26 | 5 and 5.5 px | 38.5 and 39 px |
| Later | 21 of 21 | 5 and 6 px | 34 and 34 px |
| Combined | 47 of 47 | 5 and 6 px | 36 and 36 px |

[Measurements and coordinates](spacing.tsv) · [All images with the two accounts](index.html) · [First three observations](readers.md#starred-passages). Different pairs of readers examined batches of sites. Each compared low bodies on the same row, leaving high loops and tails from other lines out of the horizontal estimates. Estimates are approximate. The [script](spacing.py) uses the middle of any reported range. The 47 sites are the examples with one occurrence and sufficient surrounding text. They were selected through the current book. This is a follow-up description, **not an independent prediction on 47 new entries**.

* At the [narrowest contrast on f111r](spacing/29.png), 195021032–034, one reader estimated 2 pixels then 20, the other 6 then 21. A descending stroke from above reaches the low bar. [Local f111r](../../../images/195_111r_1006266.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006266).
* [f107r](spacing/17.png), 191019022–024, x1447–1583 y1300–1368, is the exception to the longer left run. The two lobes and curl sit together with clear space on **both** sides in the book. [Local f107r](../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262).
* At [200038020–022](spacing/40.png) a tiny gap could split the pocket from its descent. At [193045032–034](spacing/21.png) the bar is faint enough to consider two separate cups. The larger space is visible under either reading. [Sources and hashes](../sources.tsv) · [Coordinates](packet.tsv).

This is a narrower result than [D30 on horizontal writing](../../sign-analogues/nine/README.md) and the [earlier tally of double lobes before the curl](../../sign-analogues/orders.tsv#L13). It checks the ink where the next shape is the barred pair. The shapes themselves could require different amounts of room. The matched photographs establish a spacing preference in the selected material, without establishing word boundaries or how much language the curl represents.

## Why this cannot yet divide an entry

![Two instances in the middle row on f112r](ink/112r-last.png)

**Two on the same line.** The book finds four occurrences on three successive rows of [one passage on f112r](ink/112r.png), [physical lines 28–30](occurrences.tsv#L38). Compare 197031016–018 and 197031031–033 on line 30. In the middle row above, look after the first double lobe on the left and again just right of the tall pair on the right. Both spaces after the curl measure roughly 35–36 pixels. No marginal star intervenes. The [two bounding stars](../../reading-book/evidence/succession/alignment.tsv#L215) are assigned to lines 27 and 31. One reader placed the first a line lower. The last two examples still share a line.

The [second of the four](readers.md#f112r-first-reader) is uncertain because the upper lobe is filled and the lower cup open. Even removing it leaves three plausible occurrences. That challenges a once-per-entry interpretation. Repeated substeps or a common ending followed by a common opening both fit. [Local original](../../../images/197_112r_1006268.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006268).

## First matched pair

| f111v line 9, 196009019–021 | f111v line 27, 196027014–016 |
|---|---|
| ![First actual site in context](ink/111v-a.png) | ![First comparison site in context](ink/111v-b.png) |
| x1224–1364 y638–706 | x1083–1176 y1591–1647 |

Both lie on the second line of a 102-position entry, 64.2% through it. The left contains the selected sequence. Both [readers](readers.md#starred-passages) questioned the single indexed position 196027015 on the right. They saw a narrow gap between a cup and a slant. These are uncovered audit photographs. No predictions were made. [Local f111v](../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267). The last pair was [f112v line 17](ink/112v-a.png) and [line 28](ink/112v-b.png) ([local](../../../images/198_112v_1006269.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006269)).

## Coverage and stopping decision

[Protocol](../protocol.md#1-find-a-division-inside-a-passage) · [Implementation decisions made before selection](choices.md) · [Frozen files](frozen.tsv). We kept G13 whole, treated joined locations once, retained variant details and kept split parts in one physical position. The expression and evidence windows must be resolved. Each window uses eight locations beyond a four-location buffer on the same physical line, clear of the line edge. These rules deliberately exclude the striking features at entry openings.

| Outcome | Earlier entries | Later entries |
|---|---:|---:|
| No match | 85 | 47 |
| More than one match | 19 | 26 |
| One match too near an edge | 17 | 12 |
| One match with unresolved evidence | 0 | 2 |
| One usable match | 26 | 21 |
| Total considered | 147 | 108 |

* On the earlier pages, 1,331 sequences qualified for selection. The chosen sequence appeared 88 times in 62 entries. [26 selected sites](fit.tsv) cover four relative row numbers, 15 before the midpoint and 11 after. We fixed the [two frequency tables](tables.tsv) before checking the later pages.
* Of 109 later entries, we set the [previously noticed f113r entry](../../session-review/patterns.md#L7) aside, rows 10–12. The two pilot faces were already excluded. The remaining 108 entries gave 97 hits in 61 entries. The two blocked windows on f116r contain 205012021 and 205024023. [All entries](entries.tsv) · [Every hit](occurrences.tsv).
* Of 263 possible matches, only **11 pairs** use separate entries under the fixed rule. They span leaves 111, 112, 113 and 115, with five earlier and six later in their entries. Even a perfect matching could use at most 21 real sites. The required minimum was 30. [Pairing](pairs.tsv) · [Both sites and windows](sites.tsv).
* **Stop before scoring S8.** No accuracy, shuffles, sensitivity scores or S9 plant comparisons. The [separate picture comparison](../pictures/README.md) also stopped in development. No writing on f102 was used for prediction.

## What this lets us try to read

Use the gap after the curl as an alignment point in this construction. Keep the two lobes and curl with what precedes them provisionally. A large abbreviation is possible. To give it content we need a fuller parallel that predicts what follows when the curl disappears. A short ordinary ending makes the same spacing prediction. [Earlier comparisons of short and long forms](../../sign-analogues/writer/README.md) already tested whether writers routinely give a longer version first. Repeating that order check would not distinguish these readings.

Earlier [line comparisons](../../reading-book/evidence/syntax/README.md#L7) and [fixed sequence tests](../../sentences/README.md#L95) left the internal structure unsettled. The [project review of Bouchard’s ordered groups](../../blocks/readers/prior.md#L11) concerns recurrence in order. Our comparison asks whether surrounding writing could locate one hidden expression. Two implementations agreeing on the cases verify arithmetic on shared inputs. They provide no independent support for an interpretation.

## Reproduction

From the repository root run `python3 -B analysis/reference-plan/prepare.py --check`, then `python3 -B analysis/reference-plan/structure/screen.py fit` and the same script with `check`. The latter verifies the seal before reading later entries. The [independent script](replication/run.py) used the same inventory exported separately. [Original selection](replication/freeze.json) · [earlier entries](replication/fit-entries.json) · [later entries](replication/check-entries.json) · [matched sites](replication/pairs.json) · [output](replication/results.txt). The [replication check](boundary.py) regenerates the earlier inventory stream in memory, verifies the [original hashes](replication/frozen.sha256) and compares the selected sites, both tables after smoothing, all later entry classifications, all hit starts and both members of every pair. They agree.

Run the remaining scripts in this directory using Python 3 with `-B` in order. [boundary.py](boundary.py) checks the current runs against the ink IDs. [photos.py](photos.py) and [packet.py](packet.py) extract unmodified rectangles using libvips. [spacing.py](spacing.py) combines the readings. [gallery.py](gallery.py) writes the offline index. [Additional inputs relative to analysis](audit-inputs.tsv) · [First images](crops.tsv) · [Further images](packet.tsv) · [All originals and Yale URLs](../sources.tsv).
