# Can the prose identify the cylinder with projecting feet?

24 December 2026 UTC · [Plan before comparison](plan.md) · [Results](summary.tsv) · [Every assignment](scores.tsv) · [Locations](sites.tsv) · [Reproduce](test.py)

**On f102r2 one exact group predicted from the two other footed cylinders points to V41, one band below the footed V40.** Allowing the curl to supply an entire extra group creates a match to V40 as well. It supplies no reason to choose that expansion over the exact repeat. This leaves [D33, D44, D53, I11 and I14](../../../../HYPOTHESES.md#ranked-assumptions) open. I would not assign this expression the meaning “put on a stand” or a specific medicinal use.

## A cue outside the writing

One [earlier outline sort](../../../vessel-comparison/clusters/reader-shape.md#L18) singled out just three columns with projecting feet, V21, V24 and V40. This is a distinction within the column family. Other profiles have feet too. [V105](../../../claim-review/dossiers/V105.md) asks whether the feet are separate stands. They might also be attached. I tested whether one instruction or class of preparation travelled with that distinction in the [associated prose](../../../translation/paired_labels/blocks.tsv). The [earlier tests](../../../vessel-comparison/identification/README.md) instead compared repeated plant parts against inscriptions on the vessels. The [drawing-count study](../../roster.tsv) marks V21 uncertain. All three are on [one folded sheet](../../../session-review/vessels.md#L7). They are not three independent witnesses.

| Band and photograph | Vessel coordinates | Relevant prose |
|---|---|---|
| V21 [f99r](../../../../images/175_99r_1006246.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006246) | x205–602 y1625–2251 | 175011023–026 x1455–1603 y2285–2389 |
| V24 [f99v](../../../../images/176_99v_1006247.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006247) | x374–715 y936–1547 | 176022011–014 x1063–1174 y1576–1660 |
| V40 [f102r2](../../../../images/180_101v_part_and_102r_1006251.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006251) | x5216–5552 y1121–1819 | 180029016–026 x6158–6554 y1677–1802 |
| V41 on the same panel | x5212–5561 y1840–2743 | 180036016–019 x6307–6436 y2324–2408 |

The [six examples of this opening in eligible whole runs](openings.tsv#L2) on the fourteen decorated cylinders include **five** instances of the book's G5, two extra cups, G75. Only V40 ends this opening with an ordinary ring. It then has another run of seven. The two f99 examples give no way to supply that run in advance. V41 has the exact four with clear outside divisions. The other panel of f102r has the same four at V37 and V38. These are working assignments. No fresh photographic judgments were made.

## Would the expression have identified the vessel?

The [source pair](sites.tsv) shares three whole runs of at least four positions, none found as a whole in V40. The second exact run, 175011019–022 and 176022031–034, occurs at V36 on the other panel. There is no shared pair of consecutive whole runs of at least four positions in total. Seven one-run and thirteen two-run candidate completions can pair one f99 ending with the other's shorter version. **None predicts V40.** [The sole two-run agreement](sites.tsv#L96) emerges only after seeing the longer candidate on f102r2. Seven of the 48 ways of choosing one band from each of f99r, f99v and f102r2 yield some two-run agreement. Four still do so after excluding the trivial attachment of an extra run to an unchanged short form.

With tip and other variants pooled, four one-run candidate substitutions and one two-run candidate can be learned on f99 and applied at V40. None excludes the competing bands. Twenty-seven of the 48 combinations admit at least one such one-run substitution. Trial divisions with recorded variants give the same numbers as the main test for the three chosen bands. These counts describe overlapping samples and do not estimate the odds of a translation.

Run `python3 -B analysis/reference-plan/fifth/vessels/test.py` from the project root. [The shared reading-book export](../../../translation/corpus.py#L58) retains G13 whole, split parts and joined locations once. A missing tip assignment remains unspecified. Keep complete non-tentative runs in a single horizontal row of the mapped band, omitting registered captions and interior inscriptions. Match each proposed longer form in full or by replacing its tail with one G75 after at least three positions, retaining a prefix of the first run. Require a longer and a shorter witness from distinct bands. The different-first-run check excludes an unchanged first run followed by an arbitrary second. The two f102r panels are kept distinct. [Source ledger](../../sources.tsv#L6) includes the offline filenames, institution, dates, image IDs, original URLs and verified digests.
