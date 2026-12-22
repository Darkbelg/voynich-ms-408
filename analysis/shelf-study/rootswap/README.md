# Does f3r reverse roots and leaves?

**A near match on f3r depends on a change of spacing.** The one shared interior run ends two lines. Its position offers a straightforward alternative to reading it as “with”. The comparison supplies no reliable translation of root, leaf, number, water or wine.

## What the Latin asks us to find

I read the original [Macer, Philadelphia 10a 159, view 62](../../manuscript-shelf/originals/cpp_10a_159/cpp_10a_159.pdf#page=62) ([online](https://ia600607.us.archive.org/8/items/cpp_10a_159/cpp_10a_159.pdf#page=62), [plate](../../manuscript-shelf/pages/cpp_10a_159/p-061.jpg), 1401 × 1800, box 360,538–1030,868, lines 11–17). With abbreviations expanded and spelling regularized, the pertinent pieces read “tribus assumptis radicibus eius / cum totidem foliis … aqua …” and “Bis binis foliis cum tot radicibus haustis / Illius in vino si sit decoctio facta”. Three roots with as many leaves in the first case, twice two leaves with as many roots in the second, with water in the first passage and a decoction in wine in the second. The fever contexts differ. The second explicitly says twice two. Four is the arithmetic interpretation. The page here continues an entry. I used the supplied vervain lead without independently identifying f3r or its plant.

The nouns reverse and *cum* repeats. The equality words *totidem* and *tot* differ, and *eius* intervenes only in the first noun pair. Requiring one identical middle word meaning “as many” would misrepresent this witness.

## Checking the suggested passage

[Ordinary Yale f3r](../../../images/007_3r_1006080.tif) ([online](https://collections.library.yale.edu/download/tiff/1006080), [book](../../reading-book/index.html#7/7003011/0)). Check the end of row 3 and start of 4 against the end of 19 right of the stem and start of 20. These are the only exact reversed frames sharing an interior run here with the indexed groups and an unrestricted interval between expressions.

- At 7003011–13 (878,738–1014,816) and 7024006–8 (662,2471–785,2539) the low bar over two cups precedes a small ring and a loop trailing down left. At 7004005–7 (615,800–740,860) and 7023001–3 (1962,2384–2092,2442) the same opening ends in an angled foot with a fine high return. The endings distinguish the two proposed terms. The difference could instead be two endings of one stem.
- At 7003016–17 (1234,698–1357,803) and 7023004–5 (2105,2370–2238,2488) the shared run has two tall shafts crossed by a low bar and a separate descending curl (G4 followed by G75). Both occurrences finish their lines. There are **three** intervening groups in each expression, where the Latin gives three then two. There are also 86 indexed groups between expressions, including uncertain material.
- Dropping the tentative division after 7024001 would recover the count. Its descending hook stands 15 box pixels from the next barred pair, with a 45 px gap after the ensuing run. Compare 7004001–4, where a returning hook stands just 3 px before the bar and its division remains open. See [the first interval](../../reading-book/index.html#7/7004001/0) and [the second](../../reading-book/index.html#7/7024001/0). Merging on row 20 gives a **longer** expression in the *tot* position than in the *totidem* position. Only four groups follow the last proposed root on f3r, too few for the eight Latin words from *haustis* to *facta* under literal one-for-one alignment. A paraphrase remains possible.

## Reproduction and controls

Run `python3 analysis/shelf-study/rootswap/test.py` from the repository root. [Code](test.py) calls [corpus.load(True)](../corpus.py) on the released [reading book](../../reading-book/readings.js), G13 expanded. All comparisons are exploratory. Each pair consists of two non-overlapping expressions on one scan, each with two different endpoints of at least two signs separated by one to three groups. Consecutive straight lines may connect. Other rows stand alone, with no wrap. Unknown or tentative signs exclude a group. Trial divisions also exclude words with open sites. In `bridge` runs exclusions can intervene **between** expressions only. The other runs stop at each exclusion. Neither assumes paragraph or panel boundaries. Counts are pairs of locations, with reuse possible.

[Summary](summary.tsv) compares reversed endpoints with the same endpoints in unchanged order. `pair` tests just those endpoints. `link` adds a shared interior group distinct from all endpoints. `source` requires three then two intervening groups with the same second then first interior group (*cum*) and different final interiors (*totidem*, *tot*). `prefix` adds a strict prefix relation between the latter words. The post hoc `merge` instead allows three then three and combines the last two interiors of the second expression. It imposes no gap-width restriction. `strict` respects variants and `base` pools them. One edit allows one sign insertion, deletion or substitution total across the two endpoint comparisons. No numeral or liquid value is assumed. [Locations](hits.tsv) gives every source-shaped pair and every exact f3r reversal as row/first.part–last.part/box per group in reading order.

| All scans, exact variants, exclusions allowed between expressions | Reversed | Unchanged |
|---|---:|---:|
| Indexed runs, endpoints only | 2557 | 2556 |
| Also shared interior | 104 | 131 |
| Latin spacing and repeated position | 3 | 4 |
| Same test with one edit allowed | 25 | 27 |
| Trial words, Latin spacing | 2 | 4 |
| Indexed runs, post hoc merge | 3 | 2 |
| Trial words, post hoc merge | 2 | 2 |

No f3r pair passes the source test in any run. Trial words also lose the merged match because of the open site on row 4. No source match anywhere also passes the prefix test. A script need not preserve Latin prefixes, so this rejects only a narrow literal prediction.

I inspected all exact reversals with Latin spacing, including the additional example after pooling variants. See the boxes in [locations](hits.tsv) under `group-base-bridge`, swap, zero edits, source 1.

- [f75r](../../../images/135_75r_1006208.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006208)), 135046008–25 and 135066001–14. The double lobe starts both endpoint types, followed by either a descending curl or a pocket and raised hook. An unchanged-order control also occurs on this scan.
- [f77v](../../../images/140_77v_1006213.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006213)), 140006041–140007016 and 140025010–27. The loop with a diagonal tail before a barred pair recurs, but the first such junction is open in the trial splits. The expressions are 157 groups apart.
- [f86v part](../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006230)), 157020019–157021003 and 157024001–11. The shared pocket with two free slants and returning bowl also occurs at 157021006 just after the first expression. This scan supplies two unchanged-order controls.
- [f77r](../../../images/139_77r_1006212.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006212)), 139018025–139019014 and 139019036–139020007. Only five groups intervene, but one high left return is doubtful against a looped example. Pooling them also makes the proposed *totidem* and *foliis* identical. Most tellingly, the proposed *cum* is a ring flanked by looped tails at the ends of **three consecutive rows** 15–17, including 139017042–44 outside the match.

A second independently identified passage tying the same endpoints to named plant parts and the quantities to independently readable counts could distinguish lexical repetition from repeated line endings. These counts alone do not. [Shelf records](../../manuscript-shelf/sources.tsv) and [Yale records](../../dictionary/10-review/corpus/sources.csv) retain retrieval dates, originals and checksums.
