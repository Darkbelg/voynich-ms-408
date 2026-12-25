# Does the f75v insertion locate an ingredient passage?

24 December 2026 UTC · [Plan before extraction](plan.md) · [Results](summary.tsv) · [Caption placements](captions.tsv) · [All matches](matches.tsv)

**No ingredient passage was recovered.** Keep the entire caption and insert one G296 and one G64 immediately before its final G75. None of the [37 clearly placed captions](summary.tsv#L10) then matches a complete run anywhere in the 33 vessel blocks. Including uncertain placements gives zero of 63. This rule cannot routinely restore captions in these passages. It leaves [A14 on f75v](../../eighth/README.md) open.

## Why the pairs could not work

There were nine distinct-caption comparisons between consecutive drawings and 39 within bands, overlapping. No pair worked in either order. The [coverage check after counting](opportunities.tsv) explains why. Of 1,693 complete prose runs, 514 end in a curl. Only [11 end in the proposed three positions](endings.tsv), ten with room for two or more positions before them. Only two clear captions have even one such ending in their assigned block.

* [F032](captions.tsv#L13) at 162214001–006 predicts eight positions. The only candidate at 162030011–017 has seven. [Scan 162](../../../../images/162_88v_and_89r_1006233.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006233)).
* [F109](captions.tsv#L44) at 176023001–005 predicts seven. The only candidate at 176029039–044 has six. This is a near miss noticed afterwards. Its first three broad positions and final curl match, but the paired shafts have different tags. Matching the rest would require replacing G2 with G296 and G64. The test required keeping G2. [f99v](../../../../images/176_99v_1006247.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006247)).

The [only two consecutive runs](endings.tsv#L9) long enough with that ending are on f89r2, 162032020–025 and 026–031, x6459–6837 y1028–1149. Their block V10 has just one eligible caption even allowing uncertain placements. Thus no clear caption offered a choice between beginnings at the right length in its own block. The test speaks against routine use here but gives little evidence about how a reader would resolve a genuine choice.

[Unchanged captions](summary.tsv#L2) returned somewhere in eight cases, one in its assigned block. Among 38 competing two-position insertions found before a terminal curl, [G87 then G54](summary.tsv#L38) gives a single new, unique block for F084. That same rule sends F070 to the same block incorrectly. They share the broad beginning and curl. When the tags are kept, [175007014–018](matches.tsv#L66) matches only F070. Choosing the most promising rival after seeing these data would overstate the result.

## The one apparent plant success

Of 31 eligible [earlier picture choices](../../../translation/labels/large.tsv#L84), only [F084](captions.tsv#L27) had its predicted longer form anywhere in single-plant prose. The picture comparison with f46v was partial. Its opening is the same broad type as the first f75v inscription.

* [f99r](../../../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)), 175120001–003, x1437–1523 y1115–1194. The [earlier photographic assessment](../../../translation/shelf/README.md#L17) left the left tip unresolved.
* [f46v](../../../../images/092_46v_1006165.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006165)), [92002041–045 and 92011007–011](matches.tsv#L335), x1874–2003 y415–495 and x1948–2091 y891–975. The book has no corresponding tip tag. Requiring identical tags loses the matches. This does not establish a visible difference.

The longer version reaches [22 scans](cases.tsv#L406). The [unchanged version](cases.tsv#L375) reaches 51, including [three sites on f46v](matches.tsv#L228). The first had [already been reported under different divisions](../../../reading-book/evidence/plantalign/README.md#L21). Seven of 31 cyclic assignments including the original do as well for the longer version. Among the [eight reviewed picture links](reviewed.tsv) only F094 supplies an eligible caption and its prediction fails. We have no new plant identification, reading of G75 or evidence for a particular omitted word. A fresh pair predicting a specific passage in the same order with matching tip detail would change this.

## Reproduction

Run `python3 -B analysis/reference-plan/ninth/newdomain/check.py` from the root. [Code and input hashes](inputs.tsv) · [Original Yale ledger extract](photos.tsv) · [Prose coverage](coverage.tsv) · [Pairs available separately](pair_availability.tsv) · [Rotation results](rotations.tsv). This uses the current visual book through [corpus.py](../../../translation/corpus.py), with joined sites counted once, splits retained and G13 whole with slant and return detail. The three comparisons pool other variants, retain named variants, then also require firm outer boundaries. Compare each whole caption to one indexed prose run. Keep the 33 nonreserved blocks and 119 single-plant scans from the [prior study](../../eighth/fullwords/README.md). Scan 117 has only label rows and supplies no target. Neither pool nor starred prose was searched. The source ledger describes the archive. The script checks the local hashes of the four linked photographs. The results use indexed readings without fresh visual adjudication.
