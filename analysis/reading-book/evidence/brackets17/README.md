# Do distant signs change at a second apparent beginning?

**Photographic review.** At 196006036 both see 26 px between the loops and 19–20 after them. [Decision and photographs](../../../../analysis/reading-book/evidence/carry17/README.md)

**Keep the second descending loop with the tall pair as the first reading on f111v. Check for a break between the two loops.** An apparent change in the writing farther along the line is insufficient for ¶. This comparison helps align a six-place stretch on two leaves. We still cannot say how many statements either line contains.

## A promising break one place too late

At [196006037 on f111v](../../../../analysis/reading-book/index.html?divisions#196/196006037/0), the box gap is 14 px between two descending loops and 15 after the second. The eight distant signs on the right look much more like those in first rows of entries than those on the left do, by 2.84 bits in the test below. Even moving the cut one, two, three or five places to either side reduces the score. But at **196026041** the same two facing sites with a 6 px overlap show a greater rise, 2.94 bits. Check 196006027–048 at x1384–2262 y436–520 and 196026030–053 at x1703–2416 y1580–1697. [Local f111v](../../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267)

**Look one place earlier.** The book assignments at 196006035–040, x1657–1941 y436–516, also occur on [f107r at 191021030–035](../../../../analysis/reading-book/index.html?divisions#191/191021030/0), x1630–1922 y1322–1412. Here the two loops have 20 px between and zero after. In a separate [search after scoring](../../../../analysis/reading-book/evidence/brackets17/double.tsv) there are 76 eligible runs of two G54 followed by untagged G3 with two more sites on the right and one on the left. The gap between loops exceeds the one after them in 64, is smaller in 11 and ties once. The counts at 15 px or more are 38 between and two after. Where a ring precedes the two loops the comparison favours dividing between them in 32 of 35. The book puts a dot there in all 35. These are related observations because the trial used the distances. Untagged shafts may differ in the photographs. [Local f107r](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262)

The best competing division in the book is on [f116r at 205030033–038](../../../../analysis/reading-book/index.html?divisions#205/205030035/0), x1540–1752 y1821–1893. Here the book has 6 px between and 16 after and puts its only dot after the second loop. A different form precedes the loops. If the two loops repeatedly stand between wider intervals in this setting, try them together. [Local f116r](../../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276)

## The change across a break

The [plan](../../../../analysis/reading-book/evidence/brackets17/plan.md) tests an alternative to looking for repeated openings. Compare eight sites on each side after skipping the three closest on each side. Score each using the frequency ratio in places 4–11 of starred and unmarked lines, adding one per form in the observed training vocabulary. Sum the base-two logarithms. A large rise means that the right side is more typical of opening rows than the left. It is a ranking score. Dependence among signs precludes reading it as odds for a sentence.

| Which break ranks higher? | Targets | Scans | Rise | Right only | Left only | Rise ignoring four tall forms |
|---|---:|---:|---:|---:|---:|---:|
| Starred turn over ordinary wrap | 178 | 21 | 65.5% | 63.7% | 41.6% | 61.4% |
| Same first site at the turn | 99 | 21 | 55.0% | 55.9% | 50.0% | 50.7% |
| Inside, wider before same G3 or G7 | 123 | 21 | 51.1% | 56.8% | 56.2% | 52.8% |
| Also same left site | 98 | 21 | 50.5% | 53.6% | 58.3% | 52.3% |
| Also within five places and no open divisions | 56 | 18 | 44.5% | 48.2% | 56.7% | 49.0% |
| Same left site, within five places and 3 px, different initial family | 74 | 21 | 52.2% | 50.3% | 51.3% | 49.7% |

Ties receive half credit. Average controls per target, targets per scan, then scans equally. A result near half means the rise rarely helps choose a break. At real turns the rise scores 62.7% on development scans and 77.1% on the four reused reserve scans. Matching the first site gives 47.3% versus 87.5%, with just 15 targets and 21 comparisons on reserve. For internal gaps of at least 15 px the comparable first-site scores are 50.2% and 54.9%. Changing 15 to 10 or 20 gives 55.5% in both pooled tests. Using book spaces gives 51.6%. Only five G7 targets had eligible controls at 15 px. High overhangs limit this test. [Scores](../../../../analysis/reading-book/evidence/brackets17/summary.tsv) · [All comparisons](../../../../analysis/reading-book/evidence/brackets17/matched.tsv)

On [f105v](../../../../analysis/reading-book/index.html?divisions#188/188019031/0) compare 188019021–042, x1216–2196 y1411–1515, with 188023022–043, x1573–2450 y1662–1830. Both rows have stars under the alignment rule. The facing forms match, only one place apart in the two lines. The rise is 3.86 bits at the 20 px opening after 188019031 but 4.34 at just 5 px after 188023032. A [further check](../../../../analysis/reading-book/evidence/brackets17/offsets.tsv) puts the break one site earlier and later within each row. The original placement wins 52.7% on 122 targets, falling to 49.0% on 116 targets with a two-site shift. [Local f105v](../../../../images/188_105v_1006259.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006259)

## Scope and reproducibility

These are numerical leads from edition 16. I made no new visual identifications. [All 22-site windows](../../../../analysis/reading-book/evidence/brackets17/windows.tsv) preserve exact tags and G13 expanded inside one counted physical site. Open divisions may remain except in the restricted comparisons. Exclude unknown or tentative forms within each window, uncertain rows, internal layout stops and interrupted lines. The [star table](../../../../analysis/reading-book/evidence/succession/alignment.tsv) supplies rows agreed under three reference choices with more than 15 px advantage under the original one. Drop disputed assignments and close alternatives. Compare turns on disjoint lines and interior windows on different rows of the same scan with matched star status. In the last interior comparison change the first form to any outside G3 and G7 and match the gap instead of requiring a smaller one. The masked score sets contributions of single G3, G4, G6 or G7 to zero. Leave out both faces and the entire reserve from each fit. These pages have prior exposure and comparison windows overlap.

[Source metadata and checksums](../../../../analysis/reading-book/evidence/brackets17/sources.tsv) · [All scans](../../../../analysis/dictionary/10-review/corpus/sources.csv). The [separate double-loop test](../../../../analysis/reading-book/evidence/brackets17/doubled.py) uses six-site windows across straight writing regardless of stars. It requires the six places to be assigned and in one segment and omits partial views and scans 129–130.

```sh
cd ./analysis/reading-book
python3 -B -m evidence.brackets17.test
python3 -B -m evidence.brackets17.score
python3 -B -m evidence.brackets17.shift
python3 -B -m evidence.brackets17.doubled
```
