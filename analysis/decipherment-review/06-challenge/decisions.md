# What would make a reading possible?

17 December 2026. All five reports, both strategy protocols, the parent's decision guide, local and reassignment summaries were available to the lead. Retrospective challenges, no significance test. This is a local log with no independent timestamp.

Use only exposed development cases. Do not fetch, score or inspect the two f73 panels. Take fit loci and target spellings as given. Readers get only coordinates from earlier work and neighbouring ink, no transcriptions or interpretation. The two arc readers have identical instructions. The other two read the plant ending and the stellar group. These are targeted checks, not independent discoveries. Keep reader accounts separate. Compute from source editions, never treating agreement as a second manuscript.

For outer bands compare whole groups, contiguous pairs of groups with the same cut, and circular unbroken runs after deleting stops. Report maxima, not only a selected cutoff. Match within scan and then within scan plus immediate adjacency. Distinguish shared physical leaf from shared photograph. Test the literal fixed alphabet on repeated subjects, include an artificial insertion and withhold the other predictions if necessary conditions fail. For the selected eight-place run, also try every coalescence to six nonempty contiguous units, without changing their order or assigning a different value to identical units. This is a diagnostic bound for those eight editorial positions only.

For the other checks separate success on known repeats, sensitivity on inserted cases, an independently predicted location, and a value fixed outside the reused evidence. A label exchange must be able to change a prediction before its success counts towards identifying a subject. Count distinct leaves and classes before proposing a later test. Retain all mismatches and method differences. Independent code is our own, no archived programs run.

## What was calculated

All paths below start here. Run Python 3.9 or later. Each command writes the named outputs or its own adjacent tables. These are new local scripts. Underlying archives were read as data only.

```sh
python3 rings.py > ring-results.txt
python3 seams.py > seams.txt
python3 pattern.py > pattern.txt
python3 plants/recurrence.py
python3 local/check.py
python3 eligibility.py > eligibility.txt
python3 paired.py > paired.txt
python3 slots/census.py
python3 history/recheck.py
python3 italian/test_names.py
(cd transfer && python3 check.py > results.txt)
python3 register.py
```

[Ring code](rings.py) uses the [fit list](../05-strategies/rings.csv) and the original [ZL](../../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) and [IT](../../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)). Remove a leading layout note and replace uncertain spans with barriers. Dots and commas are cuts. In the joined comparison they disappear. Count distinct strings, including wrap for joined only. Same leaf uses numbered folio, adjacency means consecutive fit order. A common doublet is two consecutive complete groups with the same cut. Insertions append compatible synthetic strings to each repeated subject. They check the solver only. No ordinal significance follows from ranking a known example. The reserve identifiers were in the supplied design. No reserved ring, scan or target reading was inspected or scored. A prior-study index mentioned an unrelated f73 label during the later search for plant precedents. It was excluded. Whole-file hashes use bytes of the archived editions without examining other loci as evidence.

The source of the arc coordinates is [Bouchard rows 323 and 357](../../bouchard-overlap/originals/research/2026-12-15-le-debut-du-cercle/resultats/angular_steps.csv#L323) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-le-debut-du-cercle/resultats/angular_steps.csv#L323-L357)). The comparison [spellings](../05-strategies/protocols.md) were supplied. No independent claim about the Latin exemplar. [Circular results](ring-pairs.csv) and [key checks](ring-results.txt) precede two additional diagnostics. [Seams](seams.py) disallows wrap on scan 130. [Pattern](pattern.py) asks whether allowing a distinct V for the second U would help, then keeps only the three shared-letter constraints between names. These are relaxations after failure, never candidate selection. Both cases retain lengths, direction, consistent spellings across repeated pictures and the same editorial units. No all-ring solution, permutation contest or manuscript calibration was attempted after the necessary conditions failed.

[Eligibility](eligibility.py) uses the new herbal line index, restricting both editions to P0 lines containing only lowercase letters, dots and commas after paragraph marks are removed, with identical letters after deleting separators. For each adjacent pair of dot fields without commas, score the [original rule](../02-assumptions/audit.md) only if the second field is aiin or daiin. Pair targets by ending letter index. The comparison to always choosing daiin is descriptive in this selected subset. File lines and conditions differ from the earlier all-section study. The same script checks the additional leading notes on f100r. [Output](eligibility.txt).

[Paired search](paired.py) after the [conditional design](../experiments.md) became available asks whether the six numbered leaves in the local study can possibly give two subjects on each of three leaves. Numbered leaves are a generous proxy for independent sheets. Allow any panel or side of a leaf. Using [all raw records](local/inputs.tsv), collapse clean full labels by unspaced rendering. Count every unordered pair of distinct labels per leaf, without requiring adjacency. Separately collect every immediate triple of intact prose groups X Y Z within an uninterrupted line, cutting on dots and either cutting or deleting commas. Ask whether two distinct Z follow a given X Y **on each** of multiple leaves. This does not require the two Z values to recur elsewhere or correspond to any picture, thus favours eligibility. [All repeated opportunities](paired.txt). A later nonadjacent field, variant labels or unidentified pictures could behave differently.

## Image coordinates and discrepancies

[Two top rows](paired-notes.md) and [f89r2](f89-top.jpg) were selected by editorial hits after the independent counts. JPEG inspection views use macOS sips with crop height, width and offset y,x in original top-left pixels. Top rows 1120 × 2700 at 1,1. The initial zero offset yielded centre crops and was replaced. On scan 162, top 1000 × 1800 at 50,7250 and [prose](f89-prose.jpg) 420 × 1040 at 2190,6350. The [orientation view](f89-panel-small.jpg) covers 2600 × 2820 at 180,5370, reduced to width 1320, stopping short of the rightmost label. Original files unchanged.

* Plants initially gave `AssertionError` on an expected 1,602 paragraph loci. The five counts sum to 1,608. Corrected and passed. History uses P0 only. Plants includes other paragraph types. Both give the same one-destination limit.
* Italian enumeration first gave `TypeError: zip() takes no keyword arguments` under Python 3.9.6. Removing the optional argument allowed completion.
* Pattern extraction initially gave `TypeError: 'NoneType' object is not subscriptable` by mistaking a summary containing “joined” for a candidate list. Restricted parsing to named lists, then completed.
* The independent local implementation initially excludes leading composite comments on f100r.16 and .18. Reinstating these as identifiers takes 172/194 to 174/194 ZL. Neither matches its own panel. One matches two other panels joined, the other only one in ZL and none in IT. This accounts for the eligibility difference. The implementations also differ on precise internal punctuation and whether interruptions bound a span. Agreement on the key result does not imply identical code or a reproduction of every line.
* No Git checkout information was available to several readers. Source versions and digests use the project inventories. Date of original Yale and handoff acquisitions unknown. No new external material fetched. No new blind picture matching, complete historical key validation, or novel reading claimed.
