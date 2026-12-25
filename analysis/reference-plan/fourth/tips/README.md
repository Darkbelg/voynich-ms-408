# Can the left tip predict the ending?

24 December 2026 UTC · [Selection and checks](check.py) · [Counts](summary.tsv) · [All sites](sites.tsv) · [Different-row pairs](pairs.tsv) · [Selected pairs](selected.tsv) · [Yale image records and checksums](sources.tsv)

**The existing tip assignments cannot identify which ending to read.** No pair on different lines of one scan has both tips classified. The few assigned examples include a loop before the ring and hook and a free point before the descending curl. The five comparisons below test whether an apparent tendency on earlier pages carries to other pages. These are places for independent readers to inspect. This selection makes no new ink judgment.

## What prompted this comparison

[D60–D65 and D33](../../../../HYPOTHESES.md#ranked-assumptions) separate a division, a repeated opening and a proposed expansion. In the [earlier photographs](../../third/readers.md#the-six-and-the-four), a ring, paired shafts and two cups sometimes have a free left point when a second ring and high hook follow, and a loop when a curl follows. But both openings on f102v2 line 14 have a free tip. The f113r longer candidate has a loop. The [f82r prediction](../../third/predict/plan.md) and [following groups](../../third/counter/README.md) already tested reference and continuation. [Ordering](../../third/direction/README.md) did not show that the long version normally came first. The [earlier writer study](../../../sign-analogues/writer/README.md#the-ink) tested a different change, retaining the curl.

The new question is whether, **within a scan**, a reader given just the opening could pick the longer ending by choosing the free tip over the loop. Each pair can agree with that direction, reverse it, tie or remain unclear. A recurring contrast would warn us that the two openings may differ even before their endings. A tie would let us compare two more closely matching openings. Neither result identifies omitted material. That would need independent evidence of the same expression where a longer spelling is predictable.

## How the pairs were chosen

Use complete indexed runs in horizontal lines with known, non-tentative positions, broad groups for matching and the exact opening G87, G3, G296, G296. Compare G87 followed by G63 against G75. Use different book rows on the same scan. Keep split parts, G13 whole and joined positions once, retaining details and aliases in the table. Read [the current book through the shared export](../../../translation/corpus.py#L58). Exclude rows containing registered pool or ingredient captions in the prose comparison. The first count includes those rows for comparison with the [earlier coverage](../../third/counter/coverage.tsv).

* In all horizontal lines there are 18 longer and 244 shorter runs. Removing caption rows leaves 18 and 242. The 87 possible pairings reuse 14 longer and 70 shorter runs on ten scans. At most 13 pairs can be made without reusing a site. This is a count of available witnesses, with substantial dependence within pages.
* Exclude the earlier comparisons on 149, 177, 181 and 199, plus [96](../../../translation/nineteen/ring-report.md#L45) and [178](../../../translation/powder-g/README.md#L7). Require no tip assignment and no shaft note. This also removes 197034021, already described in the book. Take one pair per remaining scan, preferring firm edges on the short form, then on the long form, then the least row separation. The resulting five pairs were selected before receiving the independent readings. Earlier computational lookups include these sites.
* Only the f102r pair has firm outside divisions on both runs. These are [different panels on the same leaf](../../../../inventory/panels.csv#L210). The trial divisions keep four of the five pairs, losing the longer f112r site. The shorter f112r site counts the two parts of 197036028 separately. Row numbers in the table are physical rows in the reading book, which can differ from ink-number segments.

| Photograph | Shaft before ring and hook | Shaft before curl |
|---|---|---|
| [f31v](../../../../images/062_31v_1006135.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006135) | [62002011](sites.tsv#L17) | [62011014](sites.tsv#L21) |
| [f102r1 and f102r2](../../../../images/180_101v_part_and_102r_1006251.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006251) | [180011022](sites.tsv#L254) | [180033011](sites.tsv#L259) |
| [f103r](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254) | [183009002](sites.tsv#L277) | [183012010](sites.tsv#L280) |
| [f108v](../../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265) | [194031047](sites.tsv#L472) | [194050007](sites.tsv#L482) |
| [f112r](../../../../images/197_112r_1006268.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006268) | [197032032](sites.tsv#L557) | [197036027](sites.tsv#L561) |

## Checks using existing assignments

[The tip catalogue](../../../dictionary/10-review/visual/g3/README.md) is highly selective. [The session audit](../../../session-audit/editions.md#L34) already warned against treating an unreviewed shaft as free. Only [115024009](sites.tsv#L59) has an assigned tip in the 18 longer runs, a loop. Of the 242 shorter runs, eight have assigned free tips including [175008006](sites.tsv#L223), and one has a loop. Five of those eight free tips are on scan 175. These counts describe the assignments and cannot estimate prevalence.

* The same opening with a ring and **crossed loop** instead of the high hook also has a different-row curl partner on ten scans. The 16 examples have no assigned tips. Coexistence is a weak test of the proposed replacement.
* Keep the shafts and two cups but allow all other earlier material except the single ring. The [control counts](controls-summary.tsv#L14) give four free tips out of four classified before ring and hook, and 16 free out of 19 decisive before the curl. [Individual locations](controls.tsv) retain other openings. A visible free point would be insufficient to supply a high hook under a general rule.

Run `python3 -B analysis/reference-plan/fourth/tips/check.py` from the project root. The script checks the hashes of the five selected photographs. In the summary, “outside” excludes the six earlier scans. “Firm” removes either possible edge. In the control table, ring 1 requires exactly one preceding ring, ring 0 allows all other starts, including no preceding mark.
