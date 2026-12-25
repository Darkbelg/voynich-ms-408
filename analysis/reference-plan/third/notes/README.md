# Does the mixed line at the end identify a single passage?

24 December 2026 · [Plan before the search](plan.md) · [Code](check.py) · [Previous comparison](../../../reading-constraints/04-margins.md#what-would-have-to-carry-across) · [M2 and M3](../../../../HYPOTHESES.md#ranked-assumptions)

**A second possible source for the note is the beginning of a line on f76v.** In the working book the disputed second position of f116v, 206904002, can take G8 or G63. With G8 neither the first four nor all eight positions of the note recur in this sample. With G63 two passages reproduce all eight assignments in sequence. The note at x645–883 y516–603 on [f116v](../../../../images/206_116v_1006277.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006277)) has a large gap after its fourth position. The [book review](../../../parallel/review/progress.md#L190) leaves position two open. All locations in this report are leads from the book awaiting independent photographic checks. I did no new visual classification.

| Passage | Gaps after positions 2, 4 and 8 in pixels | What the index divides |
|---|---|---|
| f116v, 206904001–008 | 3, 29, 28 | 4 then 4, then cursive writing |
| [f76v](../../../../images/138_76v_1006211.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006211)), physical line 19, 138025001–008, x796–1088 y1578–1662 | 9, 32, 39 | 2, 2 and 4. Both internal breaks are called possible. The sequence starts the line. |
| [f104r](../../../../images/185_104r_1006256.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006256)), line 28, 185028015–022, x955–1202 y2010–2105 | 0, 5, 32 | 4 then 4. A further copy of the first pair immediately precedes it. |

[These gaps](gaps.tsv) are horizontal distances between indexed boxes. Zero means the boxes meet. Strokes can be farther apart. The breaks proposed in the book favour f104r while the box gaps, without assuming the breaks, favour f76v. Reading G63 because it gives a match would make the match circular. A common formula or a copied sample could account for the recurrence. The two possible sources continue differently after the next ring. The following cursive on f116v has no established equivalent here.

The [earlier report by Bouchard](originals/16_rapport_integral.txt#L10) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/docs/phases/16_rapport_integral.txt#L10), [source register](../../../bouchard-overlap/sources.csv)) credits the f104r comparison to Anton in 2016. Bouchard searched two transcriptions, varying the first form and allowing their uncertain or absent division. [Joined searches were added after the initial calculation](originals/16_rapport_integral.txt#L105). That search singled out f104r. I used the current book and let all internal divisions vary, including a possible division after two. The searches do not have equivalent inclusion rules. I make no claim of priority for f76v.

### How restrictive is the match?

[Counts](summary.tsv) · [All locations](sites.tsv) · [f76v hit](sites.tsv#L102) · [f104r hit](sites.tsv#L221)

* The final four positions have 150 occurrences, 116 as a complete run. Nineteen have the preceding pair once, one has two copies, one has three. The other 129 have none. Thus the last six alone match 21 times. The exact starting point of the note matters.
* With G63 the first four have 86 matches but only three as a complete indexed run. The two eight-position matches are conditional on this choice. Under the book's proposed run divisions alone only f104r survives.
* The upper line at [f17r](../../../parallel/index.html#33/0/33901022) ([Yale](https://collections.library.yale.edu/download/tiff/1006106)) has separate writing followed by open positions at 33901022–027. There is no confirmed main-script assignment there to provide a second search key.

### The independent location test failed

Could the short line over the figure at [f66r](../../../../images/119_66r_1006192.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006192)), 119033001–017, identify the same starred passage? In [147 earlier entries](entries.tsv) the f104r passage on rows 26–29 shares at most five consecutive positions with this line. Thirteen others tie and four beat it. One equal-length control on this very face, rows 2–4, reaches six. It fails to single out the proposed entry.

One entry reproduces two consecutive runs from f66r, ignoring divisions in the target. On [f104v](../../../../images/186_104v_1006257.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006257)), 186036019–025, x1404–1706 y2453–2516, the seven positions equivalent to 119033001–007 are inside one longer run. The reverse side became interesting **after** the same-entry test failed. In a [post hoc comparison](controls.tsv), 15 of 191 overlapping windows of four resolved runs on f66r rows 1–32 had a complete constituent pair selecting just one of these six leaves. Two selected f104. Only two windows matched both the total length and shortest pair length of the query. These controls are too few and too dependent to turn the same leaf into a translation lead.

### The better lead on f66r itself

[Post hoc search](foot_pairs.tsv) · [Same-page comparison](local.tsv). The middle two runs of the short line, 119033006–010 at x367–638 y3127–3242, return on f66r line 13, 119013008–012 at x668–985 y1093–1170. Both are divided after two positions. This is the only pair of consecutive whole runs recurring on distinct physical rows among 259 resolved pairs on f66r lines 1–33. Only six of these pairs have the same lengths, two then three. The individual halves appear 10 and 2 times respectively on f66r. They appear 750 and 23 times elsewhere in this sample.

[The other occurrence](../../../../images/042_21v_1006115.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006115)) is on f21v, line 4, 42004016–020 at x1865–2206 y768–867. The internal division here is rated possible. This comparison suggests checking how the short line relates to its own page before assigning it a meaning from an unrelated note. Repetition of a common phrase, a local copy or independent reuse could give the same result. Proximity to the figure cannot tell us what the words mean.

### Reproduction and limits

Run `python3 -B analysis/reference-plan/third/notes/check.py` from the root. The [book inventory](../../../parallel/inventory.cjs) and its physical line map provide 3,610 rows on 180 scans within scans 3–180 and 183–194. Of 118,303 positions in these rows, 116,886 are available for comparison. Missing, tentative and diagram positions block matches. The f116v note is a query only. The f102 and later starred tests stay closed. G13 remains whole with slant counts and named variants retained. The script retains split parts such as 119033013.1 and .2, counts joined locations once and checks aliases against the outside list. In the sites table run matches require both outer boundaries and the specified internal division or divisions. For six positions the division after two is a separate check on the shortened query. No comparison crosses a physical row. The [earlier interval list](../../../sentences/intervals.tsv) supplies only the fit sample boundaries for the excess rule. See [source metadata and hashes](../../../dictionary/10-review/corpus/sources.csv) and [the visual book](../../../parallel/index.html). No book assignment was changed.
