# Reproducing the two-back check

[Report](README.md) · [Initial plan](plan.md) · [Visual comparison](index.html) · [Sources](sources.tsv) · [Frozen input hashes](inputs.sha256)

From this directory use Python 3.11 or newer, Node and the vips command line. The programs use the standard library. The regenerated tables and extracts stay here. No files change in the visual book.

```sh
sha256sum --quiet -c inputs.sha256
python3 register.py
python3 measure.py
python3 shuffle.py
python3 predict.py
python3 additional.py
python3 continuous.py
python3 conditional.py
python3 other_rows.py
python3 context.py
sh plates.sh
python3 verify.py
```

[register.py](register.py) verifies the archived Git blobs, photographs, Timm archive and earlier studies. See [sources.tsv](sources.tsv) for retrieval dates, URLs and versions. X supplied a client shell, so use the archived metadata and local video for offline viewing. The discovery snapshots retain their original network links. The archived research additions comprise both GitHub branch differences from 5509e719d0383b5112650db3a9451c01a992d0f6. The project already keeps [Bouchard’s repository](../bouchard-overlap/README.md) at a later revision. I did not duplicate the inherited base of the fork. The catalogue does not include Shiryaev’s underlying programs, materials or logs. The saved control table permits an arithmetic check only. No link identifies the animation’s production run.

## From physical rows to consecutive runs

[measure.py](measure.py) reads the [viewer projection](projection.tsv.gz), an unedited compressed export of [display.cjs](../grounding/display.cjs) for scans 1–213. If absent, the program derives it from that viewer. Test that the export matches with the command below. The uncompressed SHA-256 for this study is 1b2bff44dd6e4af038adfd86e751a292b54b226ac73b62fe6c171dc6d2e16522.

```sh
node ../grounding/display.cjs {1..213} | sha256sum
```

- Select scan numbers 3–205 with [mapped horizontal rows](../parallel/lines/map.js). Of 193 scans with rows, 191 contribute four-run windows. Keep the [registered segment, order and boundary flags](../dictionary/10-review/visual/symbols/words.tsv). Each occurrence has a run number and one or more guides. Use the viewer’s G codes in order, ignoring the variant column but preserving it in the export. An open and a closed tip recorded under G9 match at this level. G13 has its marked slant count expanded, G2 remains distinct from G296 twice, and crossings stay intact. Shared IDs can have two or more guides. Judgments can therefore affect equality.
- Reject any run with no displayed ink, a feature, a span, a tentative displayed component or an unresolved guide. Keep the rejected slot to interrupt windows. The book’s displayed projection reconciles some IDs and clips some edges. The `full` sensitivity also requires the set of displayed IDs to equal the original register’s set and drops caret boundaries. The `clear` test rejects possible or caret flags on either side of any run. The `join` test joins across every possible boundary within its segment, including possible^, invalidating the whole merged run if any member is unusable. The additional `masked` test uses the [cup audit filter](../cup-audit/corpus.py#L10) with the current display. No transcription was corrected or normalized in place.
- For a run D with three predecessors A, B and C, the offsets 1, 2 and 3 refer to C, B and A. Whole matches include uniform triples. In the pattern summaries A B A requires different A and B. `last` counts equal-length runs of at least five guides differing only at the end. `edit` counts exactly one insertion, deletion or substitution anywhere. The `prefix` and `suffix` columns count unequal pairs of length at least three sharing the first or last two guides. The denominator for these event counts is the whole array of eligible windows. [additional.py](additional.py) separately screens all four lengths, omits equal pairs from matching and reports the subset where all four strings differ.
- In [patterns.tsv](results/patterns.tsv), `split=0` keeps a window within one segment. A positive split specifies how many of the k groups precede the row break. Cross-row checks require consecutive row numbers with just one segment each, marked start to end. These are candidate wraps. A paragraph boundary or panel change may intervene. The vertical comparison takes only targets with available sources at all three distances. The nearest-centre check uses the midpoints of the outer bounding boxes and a maximum horizontal difference of 100 original pixels. The [alignment sensitivity](context.py) additionally requires 15–150 px vertical spacing of median guide centres and a shift no larger than 250 px in left extents for the opening-pair examples.
- [shuffle.py](shuffle.py) uses seed 408 for 999 shuffles per policy. Positions stay fixed at the segment edges and at unknown slots. Unique-only segments contribute no exact matches and can be skipped. This asks whether the available repetitions are preferentially arranged. Permutation does not preserve grammatical order. The [intervals](results/intervals.tsv) use 2,000 resamples of the existing leaf components, with replacement. They summarize heterogeneity across leaf sets. These are related comparisons selected from one manuscript.
- [conditional.py](conditional.py) holds scan, final versus internal segment position and preceding group fixed. For buckets with at least two cases it averages agreement with all eligible two-back sources in the bucket, including the original. [other_rows.py](other_rows.py) excludes every donor from the target’s physical row and requires at least one remaining. The `different` measure removes exact repeats from matching openings. These post-hoc benchmarks can use later rows. They are separate from the forward prediction scores.

## Prediction and checks of the physical evidence

[predict.py](predict.py) rotates five sets of linked leaves. Fold j is tested, (j+1) mod 5 tunes the weight and the other three train. Define U(x) from the training count plus (1/600) raised to the length of x, divided by the total training count plus one. The small allowance prevents zero probability for unseen strings. Remaining probability can be reserved for an unknown outcome. The baseline averages two estimates with equal weights.

1. The count of x after the previous run in the training segments plus 20 U(x), divided by the number of such transitions plus 20.
2. The count of x earlier on this scan plus 50 U(x), divided by the count of earlier usable runs plus 50.

The copy option puts weight w on the chosen earlier run and scales the baseline by 1−w. Tune w for each distance independently by maximizing the summed log probability on the tuning fold. The grid is zero or 0.00025 doubled successively through 0.064. Gains in bits sum log base two of the probability ratio on each held-out fold. The baseline mode checks all locally observed candidates, all observed followers of the preceding group and the training mode. Ties use guide tuple order. The scan-only mode changes when another count becomes strictly higher. No future target is included in these counts. Only the book run positions are predicted, so this test grants the divisions in advance. It cannot infer missing boundaries.

After the planned tests I also evaluated the same predictor on strings truncated to two guides and reviewed the prefix counts, conditional comparisons and audit exclusions. [continuous.py](continuous.py) searches periods 3–16 across run boundaries, stopping at rejected runs and segment edges. It reports the leftmost phase of a repeat, excluding periods themselves made of shorter units. On f112v the periodic stretch starts two guides before the first A opening. The phase with the clearest gaps is the one shown in the report.

[context.py](context.py) records the opening matches, six reader packets and the exploratory seven-guide search. This last search tests individual guide labels within segments, crossing proposed spaces and blocking unknown or tentative guides. It uses [previously registered late-page geometry](../blocks/tests/lines.tsv), keeping the original nearest-row choice even on f108v. A short preceding row ends at least 15% of typical width early under the [earlier study](../blocks/README.md). Nothing in the registration used this seven-guide combination to place stars. The search was prompted by f113v and has no independent confirmation sample.

Each packet got two separate readings in fresh contexts with [definitions](../parallel/review/late-guide/definitions.tsv), [labelled examples](../parallel/review/late-guide/key.png) and [close comparisons](../dictionary/10-review/visual/reader-guide/variants.png) from the outset. Both readers used the same model, guide, supplied bounding boxes and Yale colour TIFF. They did not receive the book’s answer, each other’s judgments or the copying proposal. I used the same photographs for adjudication with knowledge of the proposed matches. The packet names first, check, control, above, stars and others refer to f115r, f112v, f108r line 32, the two copied-pair candidates, other lines on f113v and three late-page comparisons. Only the first was chosen before counting. [plates.sh](plates.sh) extracts ordinary colour crops from the original TIFFs. The four strips in openings.png are stacked in line order without rescaling.
