# Independent prediction audit

All 444 intervals in the [saved predictions](../../../../../analysis/reading-book/evidence/slot16/predicted.tsv) reproduce to six decimal places, including 388 intervals with two sites on either side. The [28 test segments](../../../../../analysis/reading-book/evidence/unused16/targets.tsv) contain 472 physical sites. G13 is expanded within a single site, preserving variant tags and excluding tentative or unknown sites from usable contexts.

| Scan | Intervals | Four-site contexts |
|---|---:|---:|
| 15 | 99 | 83 |
| 18 | 195 | 171 |
| 55 | 150 | 134 |

The [independent script](../../../../../analysis/reading-book/evidence/slot16/audit/check.py) reads the [book](../../../../../analysis/reading-book/readings.js) at edition 15, using the checked archive if necessary. It verifies the SHA-256 digests of the edition, target table and saved predictions. Training excludes the three test leaves on both faces, the reserved leaves including the shared 121–132 family, partial views, scans 129 and 130, and rows marked as uncertain, internally divided or detached. Multiple straight segments on the same row remain separate. This gives 3,628 segments on 150 scans, 101,120 pair observations and 93,047 four-site observations. The whole-group model uses 12,286 occurrences of 3,240 types, bounded by two qualifying gaps within a segment.

The audit computes the total mass of competing divisions by exact integer arithmetic. Multiplying each partition of length n by the same factor D to the power n, with D equal to four times the number of training groups, gives an unseen single a weight of one. A seen group of length k and count c has weight 4c times D to the power k−1. For a proposed division the product of the partition sums on its two sides divided by that for the entire uninterrupted stretch gives its exact score.

**A score of one can reflect a restriction on the vocabulary.** At 73 intervals no admissible group crosses the proposed boundary. A further 12 scores round up to one and 63 round down to zero. At [15007003](../../../../../analysis/reading-book/index.html?divisions#15/15007003/0), the division is forced by the allowed groups. No exact score is zero because single-site fallback always permits a break. [Exact values at those 148 intervals](../../../../../analysis/reading-book/evidence/slot16/audit/extremes.tsv) distinguish these cases. No new reader observations entered the recount. Agreement checks the prediction arithmetic only and establishes no word boundary or meaning.

Run `python3 -B ./analysis/reading-book/evidence/slot16/audit/check.py`.

## Why the whole-group rule inserts extra breaks

After freezing the predictions I compared them with the [independent readers’ interval judgments](../../../../../analysis/reading-book/evidence/slot16/visual.tsv). The two readers agreed on 99 clear and 255 close intervals. The other 90 stay outside the accuracy comparison. The observations measure visible separation. They do not establish where a word ends.

**Without a familiar group spanning the exact context, the model can invent a space even between two tightly joined forms.** Of 73 forced cuts, 53 had clear spacing, 13 had close spacing and seven lacked a decisive judgment. Those 13 account for 13 of the model’s 16 [false calls](../../../../../analysis/reading-book/evidence/slot16/audit/false.tsv). At every one of the 13 the same adjacent pair occurred inside retained groups on other leaves. No complete retained group containing that pair fit these surrounding signs. At all 13, most training occurrences of the pair also had box intervals below 15 px, counting deep overlaps. Only 10 of the 53 forced clear spaces meet that last condition. That distinction could guide future inspections, although it was found after scoring.

| Variant treatment | Training cut | Forced | Clear found / 99 | Close called clear / 255 | Forced among those false calls | Recovered of five book misses |
|---|---:|---:|---:|---:|---:|---:|
| Retained | 10 px | 61 | 95 | 16 | 5 | 4 |
| Retained | 15 px | 73 | 92 | 16 | 13 | 4 |
| Retained | 20 px | 77 | 92 | 17 | 14 | 4 |
| Pooled | 10 px | 60 | 95 | 17 | 5 | 4 |
| Pooled | 15 px | 73 | 92 | 16 | 13 | 4 |
| Pooled | 20 px | 77 | 92 | 17 | 14 | 4 |

Pooling removes variant tags from both training and targets, preserving the base assignments and all G13 parts. At 15 px pooling changes none of the 444 decisions at the 0.5 threshold. Training with groups up to 64 sites instead of eight leaves all 73 forced cuts. Relaxing the lower interval bound from −25 to −999 px leaves 69. The edition 15 trial itself finds 94 of the 99 clear gaps and calls none of the 255 close gaps clear. It has access to local spacing.

**A vocabulary check.** I allowed a two-site sequence seen inside a retained longer group to stand alone with one quarter of an occurrence if it never stands alone in training. This added 278 types at 15 px with tags retained. The model then forces only six cuts and makes 12 false calls while retaining 92 clear hits. Raising the artificial count to one gives 91 clear hits and 13 false calls. The added sequences test dependence on the vocabulary. They have no claimed status as words.

### Five intervals where the readers agree on a clear gap and edition 15 has no dot

| After ink | Box gap | Reader gap | Original whole score | Quarter-count pairs | One-count pairs |
|---|---:|---:|---:|---:|---:|
| [15016004](../../../../../analysis/reading-book/index.html?divisions#15/15016004/0) | 17 | 17 | <0.000001 | 0.000003 | 0.000012 |
| [18001004](../../../../../analysis/reading-book/index.html?divisions#18/18001004/0) | −7 | 32–33 | Forced | 0.997759 | 0.990410 |
| [18011010](../../../../../analysis/reading-book/index.html?divisions#18/18011010/0) | 18 | 20 | 0.992899 | 0.992894 | 0.992880 |
| [18021011](../../../../../analysis/reading-book/index.html?divisions#18/18021011/0) | −23 | 42–44 | Forced | 0.999999 | 0.999998 |
| [18021012](../../../../../analysis/reading-book/index.html?divisions#18/18021012/0) | −43 | 25 | Forced | 0.624241 | 0.201673 |

The strongest non-forced lead is **18011010** on f8v, x2149–2197 y797–854. Four compatible occurrences cross the cut, yet the score remains above 0.98 through all six main comparisons. The best warning is **18021012**. The assigned G7a and G2 also appear at [18001023–024](../../../../../analysis/reading-book/index.html?divisions#18/18001023/0). Both readers measure 8 px there. The model forces a cut at both, then with the quarter-count fallback gives the close example the higher score, 0.893056. Check whether G7a really can stand alone at 18021012 before treating the two neighbouring gaps as independent evidence. [Local f8v](../../../../../images/018_8v_1006091.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006091)

At **15016004**, x1835–1858 y2249–2277, both readers measure 17 px before G63 and 42 px after it. Despite the visible gap 1,959 of 2,047 occurrences of this neighbouring pair have intervals below 15 px. There are 224 compatible occurrences in retained groups spanning this site. A decision to isolate G63 would need support beyond the count. [Local f7r](../../../../../images/015_7r_1006088.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006088)

### Reproduce

Run `python3 -B ./analysis/reading-book/evidence/slot16/audit/sensitivity.py`. The [script](../../../../../analysis/reading-book/evidence/slot16/audit/sensitivity.py) uses the frozen edition loader, the independent segment extraction above and the digest of the visual table. [Summary by scan](../../../../../analysis/reading-book/evidence/slot16/audit/sensitivity.tsv) · [Five omitted gaps under each model](../../../../../analysis/reading-book/evidence/slot16/audit/misses.tsv) · [All results](../../../../../analysis/reading-book/evidence/slot16/audit/details.tsv) · [Photograph records](../../../../../analysis/reading-book/evidence/slot16/sources.tsv). The fallback column uses quarter-count units. The rank statistic compares every clear–close pair in the same segment, splitting ties. These are exploratory checks on the same passages. I used the recorded reader measurements without rereading the photographs.
