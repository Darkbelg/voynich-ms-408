# Does G75 start the next group after G64?

**Keep both readings available when the space comes before G75.** A matching detached opening makes the rightward reading possible. It fails to tell us when to choose it. Of 41 reserved examples with that match and one wide and one close interval, only **two** have the space before G75. Even requiring a detached ending at G64 leaves two before and 38 after. This test gives us a way to challenge a proposed division. It recovers no meaning.

## The same five locations in opposite spacing

Compare [f66r line 15](../../../../analysis/reading-book/index.html#119/119015028/0), ink 119015026–030 at x1423–1609 y1311–1390, with [line 30](../../../../analysis/reading-book/index.html#119/119030025/0), ink 119030023–027 at x1344–1550 y2400–2498. The [current readings](../../../../analysis/dictionary/10-review/visual/symbols/current/locations.tsv) agree at all five locations including the variant tags. The two box intervals around G75 are **47 then 2 px** on line 15 and **−4 then 44 px** on line 30. A negative value means horizontal overlap. [Local photo](../../../../images/119_66r_1006192.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006192)

Both passages have the [same independent matches](../../../../analysis/reading-book/evidence/pocketedge/reserve-matches.tsv#L385) at [both edges](../../../../analysis/reading-book/evidence/pocketedge/reserve-matches.tsv#L569). There are [14 detached starts on five source scans](../../../../analysis/reading-book/evidence/pocketedge/reserve-sources.tsv#L136) with G75 and the following two locations, against one with those two alone.

* With G75, compare [f67r row 54](../../../../analysis/reading-book/index.html#121/121054001/0), ink 121054001–003, x2045–2147 y1702–1814. [Local photo](../../../../images/121_67r_1006194.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006194)
* Without it, compare [scan 180](../../../../analysis/reading-book/index.html#180/180121001/0), ink 180121001–002, x5890–5930 y2643–2726. [Local photo](../../../../images/180_101v_part_and_102r_1006251.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006251)

The writer could have grouped these strings differently or varied the spacing within a recurring unit. Overhang and imperfect boxes can hide the room between low strokes. A useful next test would predict the reversal from a longer passage and check the low strokes independently. This is a numerical comparison of working readings. No new visual judgments.

## What transfers?

The table counts **before / after** among cases with one wide and one close interval. Each row except the first requires G75 and the next two sites at the given kind of start elsewhere. The same cases can enter several rows.

| Evidence | Development | Reserve |
|---|---:|---:|
| Two following locations available | 5 / 3,317 | 3 / 526 |
| Detached opening | 3 / 197 | 2 / 39 |
| Entire detached row | 0 / 18 | 0 / 3 |
| Ordinary line start | 4 / 1,681 | 3 / 254 |
| Internal entry start | 2 / 861 | 3 / 147 |
| First straight line of scan | 0 / 0 | 0 / 0 |

G75 itself starts 10 of 182 assigned detached openings on reserve, 93 of 501 ordinary lines, zero of 93 internal entry starts and zero of 26 first straight lines. The G64 and G75 pair ends 19 detached groups, 69 ordinary lines, 19 entries and one last straight line. Six ordinary transitions put G64 last and G75 first. Those six could reflect continuation across the break. None demonstrates a word division. Counts use scan edges only, with no inference about the surviving manuscript's original start or end.

After development, we tested the narrower continuation with G3 followed by G296. The counts were 3 / 17 in development and 1 / 5 on reserve. Adding G2 just before G64 changed that to 2 / 1 and 0 / 1. In a **retrospective** search all four development and all three reserved reversals with two known sites on each side had an exact five-site counterpart with opposite spacing in their own sample, even retaining variant tags. One further development reversal lacked a usable left flank. See the `opposite` field.

## Reproduce

From `analysis/reading-book` run `python3 -m evidence.pocketedge.count`, then repeat with `--reserve`. The [plan](../../../../analysis/reading-book/evidence/pocketedge/plan.md) predates the counts except where marked. The [script](../../../../analysis/reading-book/evidence/pocketedge/count.py) uses the [reading book](../../../../analysis/reading-book/readings.js) via [evidence.model](../../../../analysis/reading-book/evidence/model.py), ignoring trial spaces and stops. Internal entries use the earlier layout alone. The [earlier report](../../../../analysis/reading-book/evidence/README.md) already singled out f66r line 15. Reserve checks transfer to withheld scans. These examples were known.

G13 expanded, one location per ink ID, parts kept together. Omit unassigned and tentative locations within each match. Pool variant tags except for the opposite-spacing check. The target requires G64 and G75 as separate single-group sites followed by a known site in the same straight fragment. The two-site comparison requires another known site there. Wide means 20–150 px, close means −25 to 6 px. Of 4,767 development triples, five are wide before and close after, 3,344 the reverse. Of 685 reserve triples the counts are three and 529. Both close or outside the ranges contribute to neither tally. The tables retain them.

The [six bands and reserve](../../../../analysis/reading-book/evidence/design.md) exclude the target band and all reserved scans from sources. Also exclude PARTS and scans 129–130 from sources. Counts of targets retain overlapping views. No line widths for labels, rings, turned rows, fragment joins or wraps. In matches, `start_with` and `end_with` include G75 beside the corresponding two locations, `bare` omits it. Values are set IDs in the matching sources table, which lists scan/ink at each edge. Blank means no match or an unavailable flank. Unmatched rows are omitted. In tests, `both_before` needs a bare ending and a start with G75, `both_after` the converse. The narrow rows use all eligible sites regardless of label support.

| Table | Development | Reserve |
|---|---|---|
| pairs | [development](../../../../analysis/reading-book/evidence/pocketedge/development-pairs.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-pairs.tsv) |
| sites | [development](../../../../analysis/reading-book/evidence/pocketedge/development-sites.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-sites.tsv) |
| edges | [development](../../../../analysis/reading-book/evidence/pocketedge/development-edges.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-edges.tsv) |
| witnesses | [development](../../../../analysis/reading-book/evidence/pocketedge/development-witnesses.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-witnesses.tsv) |
| tests | [development](../../../../analysis/reading-book/evidence/pocketedge/development-tests.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-tests.tsv) |
| matches | [development](../../../../analysis/reading-book/evidence/pocketedge/development-matches.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-matches.tsv) |
| sources | [development](../../../../analysis/reading-book/evidence/pocketedge/development-sources.tsv) | [reserve](../../../../analysis/reading-book/evidence/pocketedge/reserve-sources.tsv) |

[Source paths and Yale links](../../../../analysis/reading-book/evidence/coverage.tsv) · [Source metadata and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)
