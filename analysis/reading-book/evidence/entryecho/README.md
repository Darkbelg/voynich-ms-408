# Does an entry opening mark a restart inside a line?

**No new stop.** A repeat helps align passages. The strongest long repeat on the reserve pages starts one location *after* a 47 px interval. The only wide, six-location match with two entry witnesses and no ordinary wrap loses both witnesses when we distinguish recorded variants.

## Compare one location earlier

[On f107r row 5](../../../../analysis/reading-book/index.html#191/191005018/0), ink 191005019–028 (x934–1297 y418–509) matches ten positions at both openings below, including recorded tags. The two openings diverge at position eleven. The boxes at 018 and 019 overlap by 2 px. The wider interval is before G87 at 018. The preceding three locations at the proposed cut before 019 never close a training entry or wrap. [Local](../../../../images/191_107r_1006262.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006262)

* [f86v foldout row 40](../../../../analysis/reading-book/index.html#157/157040001/0), 157040001–010, x3024–3337 y295–391. [Local](../../../../images/157_86v_part_part_of_85-86_foldout_1006230.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006230)
* [f112r row 11](../../../../analysis/reading-book/index.html#197/197011001/0), 197011001–010, x302–675 y835–935. [Local](../../../../images/197_112r_1006268.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006268)

All twelve internal ten-location matches to two development entries share this pair of witnesses. None has a preceding interval over 17 px. Nine follow G87, five of those with at least 20 px before G87. This suggests comparing a longer unit which sometimes includes the preceding sign. Three cases lack G87 and three have overlap even before G87. Neither the repeated substring nor moving one place earlier reliably supplies a sentence break.

## The wide case and a counterexample

[On f106r row 13](../../../../analysis/reading-book/index.html#189/189013032/0), 189013032–037, x1657–1859 y946–1040, follows 27 px. The preceding three locations occur before 14 entries and 21 wraps. This is worth checking against the photographs because the initial is tagged G7m here, G7b [on f103v row 5](../../../../analysis/reading-book/index.html#184/184005001/0) and G7a [on f108v row 15](../../../../analysis/reading-book/index.html#194/194015001/0). The seventh location differs in all three. [f106r local](../../../../images/189_106r_1006260.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006260) · [f103v local](../../../../images/184_103v_1006255.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006255) · [f108v local](../../../../images/194_108v_1006265.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006265)

[On f80r row 11](../../../../analysis/reading-book/index.html#145/145001026/0), 145001026–034, x1170–1439 y488–569, follows 36 px and repeats nine locations from two entries. But fourteen ordinary wraps also match, including [f75r row 11](../../../../analysis/reading-book/index.html#135/135011001/0). Keeping tags gives one entry and eight wraps. [f80r local](../../../../images/145_80r_1006218.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006218) · [f75r local](../../../../images/135_75r_1006208.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006208)

## Calibration at six physical locations

Count a hit if at least two development entries on scans other than the target begin the same way. For each eligible entry with a control, average the hit rate of controls on its scan starting with the same physical form. Sum those averages to get the expected count. Controls can recur and windows overlap.

| Sample | Entries | Wraps | Internal | Entries vs matched wraps | Entries vs matched internal |
|---|---:|---:|---:|---:|---:|
| Development | 33/416 | 77/2,495 | 627/88,080 | 16 vs 8.58 of 188 | 33 vs 10.05 of 409 |
| Reserve | 5/88 | 9/474 | 87/16,639 | 1 vs 0.83 of 39 | 4 vs 0.43 of 87 |

The signal against arbitrary internal positions survives. The matched wrap comparison on reserve has just one hit, too little to establish a restart. Of the 627 and 87 internal hits, 23 and four respectively lack a training wrap. Only the f106r hit reaches 20 px. Interval widths come from indexed boxes, not an independent reading of blank parchment. The 20 px comparison follows the earlier [spacing study](../../../../analysis/reading-book/evidence/design.md). Tag checks and checking G87 one location earlier are follow-ups after seeing the counts.

## Reproduce

Run `python3 -B analysis/reading-book/evidence/entryecho/check.py` from the repository root. [Plan](../../../../analysis/reading-book/evidence/entryecho/plan.md) · [Script](../../../../analysis/reading-book/evidence/entryecho/check.py) · [Counts for lengths 4–10 with both sources and thresholds](../../../../analysis/reading-book/evidence/entryecho/scores.tsv) · [All matches to at least two entries at lengths 6–10](../../../../analysis/reading-book/evidence/entryecho/matches.tsv) · [Witnesses by length and first ink](../../../../analysis/reading-book/evidence/entryecho/witnesses.tsv) · [Source records and checksums](../../../../analysis/dictionary/10-review/corpus/sources.csv)

The [book](../../../../analysis/reading-book/readings.js) supplies the [shared inventory](../../../../analysis/parallel/inventory.cjs) order. G13 expanded within one physical location, variants pooled unless stated, tentative and unknown sites excluded from matches. The [transition filter](../../../../analysis/reading-book/evidence/model.py) uses the earlier layout decisions, not the strength of the current proposal. Entry witnesses are different starts and can share a scan. The reserve pages have been studied before. All examples are index leads without fresh visual judgments.
