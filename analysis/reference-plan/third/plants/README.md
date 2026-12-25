# Do paragraphs point back to the pictured plant?

24 December 2026 · [Prior prediction](plan.md) · [Test](summary.tsv) · [Locations](matches.tsv) · [Exploratory comparison](ranks.tsv) · [Source hashes](inputs.tsv)

**The strongest place to look is in the running text by the lowest plant on f99r.** Its independently proposed counterpart f96v picks out this particular block of prose among 33. The index comparison crosses a large change in spacing and neither outer sign agrees. It gives no reading. The attempt to recover two ingredients by distinctive complete runs failed.

## What selected this comparison?

[The reviewed drawings](../../../claim-review/REPORT.md#L105) give nine links between large and small plants. The [blind comparison R025 versus R026](../../../claim-review/register/claims.tsv#L321) favoured f96v over f17v for F094. The [earlier account](../../../session-review/plants.md#L19) distinguished f44r for the root. [The inscription on the jar](../../../translation/vessels/README.md#the-fourth-vessel-on-f99r) points elsewhere, to f51r. [Earlier caption searches](../../../visualize-roots/f99r-96v/README.md#L25) failed to match f96v. The [panel comparison](../../../rescan/shared/README.md#L53) covered shared groups and saved pairings. The [session audit](../../../session-audit/tests.md#L27) records the relevant null results. [Earlier comparisons with Bouchard and others](../../../plant-precedents/README.md) addressed captions. No priority claim is intended.

I compared the **prose blocks**, excluding the standalone captions and vessel inscriptions. This tests the proposal that the writer mentions a substance again in the instructions, even if the captions say something different. The [selection](plan.md) kept eight links on six blocks, excluding the [reserved V45](../../roster.tsv). V38 and V39 each have two such links. I did not use any proposed plant names. This tests a narrower claim than H2 or I2 and leaves L6 about captions separate.

## A failed prediction

No complete indexed run of at least four positions on the assigned block and plant scan passed both scarcity limits. Even reassignment could never supply two distinct scarce runs in one of the proposed pairs. Dropping scarcity gave 4 of 8 single links, compared with a mean of 4.5 on all 720 permutations, and no ordered pair. None of the four survived firm edges on both sides. [All assignments](assignments.tsv) · [Coverage](counts.tsv). These data cannot tell whether an actual pair of ingredient terms would preserve the order.

## An exploratory comparison across the spaces

The six-position screen found two of the eight links with scarce interior matches against an average of three on reassignment. I then extended the matches in each direction and ranked all blocks by the length of the longest uninterrupted overlap. This was chosen after seeing the results.

* [f96v](../../../../images/174_96v_1006245.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006245)), 174002006–016, x752–1213 y440–555, and [f99r](../../../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)), 175014024–035, x1365–1737 y3071–3186. The nine inner positions in the [earlier register](../../../rescan/shared/stretches.tsv#L477) take the same base codes when pooling the tip on the tall pair. Keep the assigned details and only eight remain because the tip is unspecified on f96v. The book puts 81 pixels between the boxes at 174002010–011 against one at 175014028–029. One end changes from a descending curl to a ring, the other from a descending curl to a form recorded with an extra upper eye. These are working assignments. Both passages span indexed runs and have doubtful internal boundaries. A changed division or different strokes could explain the resemblance.
* Among 33 blocks, V22 alone has a nine-position match to f96v. No other reaches eight. The longest overlaps on V22 for f17v, f44r and f51r are seven, six and seven. In reverse, three other plant scans beat f96v and six tie it. With exact detail records instead, f96v is the sole top result. This dependence on the coverage of tip assignments discourages a claim of uniqueness. In an [exploratory follow-up](edges.tsv), no other interior of four through nine indexed positions appeared with both changes at the ends across complete runs in these samples. [Exact spans](edge_hits.tsv). The [Yale index](../../../../index.csv#L175) places the two scans consecutively. [The missing leaves](../../../../inventory/report.md#L11) leave original adjacency uncertain.
* [The f18v and V41 parallel](../../../visualize-roots/evidence/README.md#L13) also picks the expected block alone. The older photographic review disputes the bar and tips. [The seven-position f47v parallel](../../../rescan/shared/stretches.tsv#L3293) leaves two other blocks ahead of V39.
* [Two unique first places](selection.tsv) among eight links occurred or were exceeded in 60 of 720 reassignments of six intact plant sets, including the observed assignment. Restricting permutations to blocks on the same scan gives 4 of 12 and fixes V22 in place. The [eight maxima](maxima.tsv) total 57 positions under base matching against 51.83 on reassignment. Remove the two best links and the remaining six total 37 against 37.67. [Controls](controls.tsv) · [All 3,927 block and scan combinations under each rule](longest.tsv). There is no independent replication of the two firsts. Passage length and local writing habits can influence the ranking.

## Reproduce

Run these from the project root. Each follow-up refreshes the initial tables. Selection needs the longest stretches from the previous command.

```sh
python3 -B analysis/reference-plan/third/plants/followup.py
python3 -B analysis/reference-plan/third/plants/selection.py
python3 -B analysis/reference-plan/third/plants/edges.py
```

[Check](check.py) uses the current visual book exports, G13 whole, split parts separately, joined inks once. Strict mode keeps variants, slants, returns and contacts. Firm also requires clear outside boundaries or a segment edge. Base pools those details. For each of 119 scans with one registered large plant use horizontal leaf segments under 100. For the 33 vessel blocks use [the physical rows](../../../translation/paired_labels/blocks.tsv) outside the five reserved blocks. Exclude caption and vessel queries, open and tentative runs, and statuses other than comparable. Continuous searches keep only complete runs as source material and never jump a rejected run, segment edge or forward horizontal box gap above 150 px. Window uses six positions. [Longer stretches](followup.py) have a minimum length of three. [Firsts](selection.py) require a sole longest block. [Edge comparison](edges.py) keeps the indexed outer two positions and allows different internal divisions. [Original Yale provenance](../../../dictionary/10-review/corpus/sources.csv#L175) includes URLs, date, archive and checksums. No new visual reading was made here.
