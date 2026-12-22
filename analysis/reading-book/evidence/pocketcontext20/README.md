# Does adding material on the left preserve both neighbours?

**Keep both lengths in searches.** The three places G2, G296 and G75 recur together between large gaps. One pair with the same complete neighbours gains a G63 on the left in edition 19. Its right divisions are both tentative. Nothing here determines whether the addition is a prefix, a separate group written close, or part of a different word.

## What to check in the photographs

These are numerical leads from the [reading book](../../../../analysis/reading-book/index.html), with no new visual identifications. Coordinates cover the passage in original pixels. The gaps are between boxes and can disagree with the spacing at writing height.

* **One extra curl.** [f111v](../../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267), ink 196047006–016, x902–1351 y2800–2896. Around 012–014 the gaps are 23 and 6 px. On [f80r](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218), 145026001–012, x299–754 y2002–2098, row 36, the gaps around 007–010 are 20 and 7. Both have the same six places before and two after in the book. Try carrying on across the small right gaps in both. The [previous study](../../../../analysis/reading-book/evidence/link19/README.md) already singled out 145026007.
* **A wider comparison.** On [f103r](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254), compare 183050013–025, x987–1452 y2926–3014, with 183029009–026, x665–1187 y1722–1810. The gaps around 017–019 are 31 and 23 px. Around 015–020 they are 27 and 21. The latter includes a triangle and ring at the left, and 018 is an alias of 017. The same six follow each time. Only the last three places of the preceding groups agree. Starting the left group at a 15 px gap adds three more places on line 50. [f106v](../../../../images/190_106v_1006261.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006261), 190038008–024, x815–1414 y2647–2777, has the same partial match with different additions at 014–015.
* **What a complete match looks like.** Ten places agree at [f82v](../../../../images/150_82v_1006223.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006223), 150025001–010, x854–1289 y2028–2115, and [f116r](../../../../images/205_116r_1006276.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006276), 205028001–010, x277–686 y1683–1761. Both keep the short three at 003–005, with gaps 29 and 22 versus 20 and 22. The book and the 15 px cuts agree. Both start at a fragment edge. The 17 px after 205028010 means the complete right match disappears at 20 px.

## How much matching should we expect?

Each longer centre counts once if there is any short centre on a different row with both complete neighbours identical. Wide requires 20–150 px on each side of the centre and under 15 px inside. The [full scores](../../../../analysis/reading-book/evidence/pocketcontext20/scores.tsv) include partial matches and the numbers of pairs.

| Cuts | Short | Longer | Both neighbours | Expected |
|---|---:|---:|---:|---:|
| 15 px, wide | 107 | 134 | 0 | 0.10 |
| Book, wide | 108 | 107 | 0 | 0.14 |
| 15 px | 147 | 175 | 0 | 0.50 |
| 20 px | 107 | 151 | 0 | 0.06 |
| 10 px | 201 | 184 | 1 | 1.90 |
| Book | 251 | 194 | 1 | 1.64 |

The zeroes have little power. At 15 px with wide flanks the complete left neighbour recurs for 29 longer examples against 28.78 expected. The right recurs for 36 against 26.42. Requiring a different scan still gives 35 against 25.95. But holding the first following sign fixed gives 36 against 35.48, with only 76 of 134 examples still exchangeable. In the book with wide flanks the equivalent right comparison goes from 38 against 28.58 to 38 against 36.51. The data give little reason to require agreement beyond the first following sign.

## Reproduce

Run `cd ./analysis/reading-book && python3 -B -m evidence.pocketcontext20.test`. [Script](../../../../analysis/reading-book/evidence/pocketcontext20/test.py) · [Input](../../../../analysis/reading-book/readings.js) · [Sites and gaps](../../../../analysis/reading-book/evidence/pocketcontext20/events.tsv) · [Exact and three-left six-right matches](../../../../analysis/reading-book/evidence/pocketcontext20/matches.tsv) · [All centres with matching complete neighbours](../../../../analysis/reading-book/evidence/pocketcontext20/alternatives.tsv) · [Source records, dates and checksums](../../../../analysis/reading-book/evidence/twosides19/sources.tsv)

Use [edition 19](../../../../analysis/reading-book/evidence/carry/previous.py) and [line selection](../../../../analysis/reading-book/evidence/link19/base.py), excluding overlapping views, scans 129–130, detached and uncertain lines and internal ends. Divide each straight fragment independently at book spaces or box gaps at least the stated width. Use three consecutive groups with assigned, non-tentative sites, all available gaps including outer ones −25 to 150 px. Accept fragment edges outside the neighbours. Retain variant tags and expanded G13 within one physical location. Count joined locations once. Centres have 3–10 places and neighbours have no length cap. Wide rows filter the corresponding events by the wide flag. A dot in the gaps column means a fragment edge.

Keep the observed neighbours and short examples fixed. Within each scan and exact centre length, redistribute the observed number of longer examples among 4–10 place centres ending in G75 (tail 1), or ending in G296 then G75 (tail 2). The first control adds the first following sign to these strata. Use the exact hypergeometric distribution per stratum and convolve for the two inclusive tails. This descriptive control preserves repeated contexts and local frequencies. It assumes exchangeability even where groups overlap as neighbours. Partial match lengths were explored after seeing examples. The tails are unadjusted, and reused pages and alternate cuts are dependent.
