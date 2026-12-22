# Thirteen more manuscripts beside MS 408

[Illustrated comparison](index.html) · [Find any original and its offline copy](sources.html) · [Browse the books](../manuscript-shelf/additions.html)

**The most useful result is a reading boundary.** Try the five low forms between the roots on f89r2 separately from what follows them on f113r lines 10 and 13. [Compare the two lines](context.jpg) and [all ten copies of the nine positions](nine.jpg). The visual book separates all ten after five. The five occur as a complete run 69 times in ordinary lines. They also appear to finish longer inscriptions on f68r and f72v. [One extra cup is disputed](readers/skycheck.html). Neither a unique plant name nor any translation follows.

The [earlier ingredient comparison](../readings-g7/index.html) already identified the root label and line 10. The [cup audit](../cup-audit/findings.html) followed two copies to twelve positions. The new comparison with titles in 10a 215 led to a search over neighbouring starred entries at different offsets, recovering line 13 as a direct comparison. The longest shared span within their opening twenty positions stops after nine. Changing where an entry starts can change which part looks like the name.

- [Plant comparisons](index.html#roots) give a reason to test the historical name lunaria for F174 on f101v. The roots, terminal head and ambiguous captions prevent identification. F238 on f102v is a better match for a cluster of tuberous roots than for a particular plant.
- [Openings on f3r](index.html#starts) share an unusual local repetition. [Starred entries](index.html#entries) favour G7 well inside the line, even after excluding lines starting with it. [Labels and paragraphs](index.html#index) do not reliably pair in reading order on f99r.
- [Zodiac comparison](index.html#sky) tests full and partial planetary names in the face labels. [Women’s medicine](index.html#medicine) distinguishes a pot supplying vapour from a cascade into a pool.

## Evidence and bounds

The [reader instructions](assignment.md) and fourteen separate reports distinguish image observations, earlier assignments and proposed readings. Thirteen initial readers examined overlapping material. The last checked three label locations without being given their proposed readings. They shared a dictionary and source images. Agreement is not an independent set of historical witnesses. No claim to priority is intended. Compare the [prior work review](../bouchard-overlap/README.md), [earlier shelf analysis](../shelf-study/index.html), [plant list](../../PLANTS.md) and [passage study](../blocks/index.html).

[View paths and source URLs](../manuscript-shelf/views.tsv) · [Institutions, versions, dates and checksums](../manuscript-shelf/sources.tsv) · [Yale photographs and dates](../dictionary/10-review/corpus/sources.csv). All sources were already on disk. View numbers count the archived views including covers, with a PDF page fragment where appropriate. Wellcome view numbers can differ from identifiers in the source URL. Coordinates use original page pixels from the upper left. Pictures in the report are details or reductions. Reader rotations are indicated separately. Only ordinary colour scans were used.

The [plan](plan.md) predates the new counts. [First follow-up](followup.md) · [additional checks](additional.md). The longest overlap, its joins and the shifted label endings were pursued after inspecting the matches. Treat them as exploratory. All pages have been studied before. There is no unseen validation set.

- [Openings](openings.py) reads the [current reading book](../reading-book/readings.js), built from the [shared inventory](../parallel/inventory.cjs). Joined locations count once. G13 expands into its recorded components. Separate parts can share a rectangle. Searches respect row limits, ignore run gaps unless specified, and reject open or tentative positions within the window. Variant mode retains assigned lettered variants, group mode pools them. Neither records every variation of contact, eye fill or return. Individual readers state their own whole-form comparisons. All ink displays here use photographs.
- [Star assignments](../sentences/endings.tsv) use next_row. The first row and ten other unmapped rows are absent from this comparison. Neighbours are successive rows of the same class within a scan. A missing annotation interrupts adjacency. Each shuffle permutes all sampled rows within scan and class, retaining interruption sites and recalculating the eligible denominator. Tail fractions count rates at least as high as observed, including the observed order. These descriptive comparisons are related. Multiple windows can overlap. Offsets in tables start at zero. [Next lines](continuations.tsv) gives opening and continuation offsets separated by a colon.
- [Line comparison](within.tsv) excludes the two discovery pages and requires the first 40 positions to be assigned and untentative, with a different first group from G7. Clear-only uses the earlier study’s flag. This also omits its two pilot pages with blank flags. It controls the number of positions inspected, without controlling spacing or the length of the remainder of the line.
- [Single-plant scans](herb-starts.tsv) means one large drawing indexed per scan. Candidate initials are G3 or G7. Only the pooled column and target indicator merge G5 with G2. The [caption check](label-search.tsv) keeps both distinct, ignores spacing, and searches all segment types on those 119 scans. No unknown position acts as a wildcard.
- [Image comparison](matrix/run.py) applies the [previous screen](../shelf-study/matrix/screen.py) to the new shelf. The temporary selector in prepare requests the same seven window geometries as the earlier illustrated herbal. Source paths and checksums come from the actual MS.574 rows. [Windows](matrix/windows.tsv) preserve the region and source. [Order](matrix/order.py) adapts the [earlier triple test](../shelf-study/matrix/order.py) to 2,517 columns. The statistic minimizes the worst two-way fractional rank over each triple. Large drawings require consecutive scans, details consecutive index numbers on the same folio. The order of details need not be reading order. Neither a score nor a low shuffle count identifies subject matter.

## Reproduce offline

Use Python with NumPy for the counts, Pillow and DejaVu Sans for plates and markdown-it-py for HTML. Run from this directory. The image screen is needed only to regenerate the matrix. It needs the archived shelf and herbal index images. The separate readers’ notes and their inspection sheets are retained as evidence.

```sh
sha256sum -c inputs.sha256
sha256sum -c followup.sha256
python3 matrix/run.py
python3 matrix/order.py
python3 openings.py
python3 followup.py
python3 details.py
python3 continuations.py
python3 longer.py
python3 plates.py
python3 samples.py
python3 build.py
python3 check.py
```

[Check the publication](check.py) verifies local links, archived page and original hashes, coverage and key counts. It leaves the visual book, the dictionary and the reading book unchanged.

The project archives pictures and compressed data separately from Git. [Checksums of the comparison plates and compressed scores](assets.sha256) document this local edition. After restoring those files, run `sha256sum -c assets.sha256` here. Rebuilding with another image library version can change encoded bytes.

The 28-book [catalogue](inputs/catalogue.tsv), [view register](inputs/views.tsv) and [source list](inputs/sources.tsv) were frozen before the following acquisitions on the same day. Only the paths in the checksum list changed. All three SHA-256 digests are unchanged. Paths within the tables remain relative to the manuscript shelf. The live shelf can now grow without changing the books in this comparison.
