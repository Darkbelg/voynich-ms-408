# What thisisntjon’s plant tests can recover

**No complete ZL3b label in the 18 primary s128 comparisons recurs intact in the proposed page’s paragraph tokens.** The one reported exact hit is part of a two-token label. The strongest visual subset has three pairs, fewer than the five links assumed in the main power experiment. The tests weigh against frequent, distinctive, near-verbatim reuse under the chosen assignments and token boundaries. They leave the meaning of the labels open.

I checked the archived methods and results and recalculated counts and the primary mean reciprocal rank from the printed rows. I did not run archived code, independently verify drawings or read the ink. All strings below are editorial readings.

## How a hit differs from a high rank

Both studies ranked 128 herbal pages with at least 30 paragraph tokens. For each label token, a page gets one hit if any paragraph token matches. The primary method accepts equality or one insertion, deletion or substitution of a transcription character. Repeated occurrences on that page add nothing. The descriptive exact method requires equality. A pair counts as an exact hit if **any** label token hits. Neither order nor adjacency enters. The page score is the fraction of label tokens hitting minus the fraction of label tokens from other pharmacy pages hitting. Further centering by a constant leaves ranks unchanged. Ties take the average position, with 1 best. Mean reciprocal rank averages 1/rank, emphasizing early positions.

| s128 row | Transcribed label → proposed page | All matching page types within one edit | Primary rank | Exact rank |
|---|---|---|---:|---:|
| P28 | f99v.28 `chor olekor` → f34v | `char`, `shor` | 77.5 | 92 |
| P29 | f99v.28 `chor olekor` → f90v1 | `chol`, `chor` | 72.5 | 31 |
| P31 | f100r.2 `sochorcfhy` → f96v | none | 24.5 | 2 |

P28 and P29 exhaust all primary near hits. Both use the same label line. All four matching types relate to `chor`, none to `olekor`. Even allowing the label tokens to appear anywhere in any order, no row has all its tokens present exactly. P31 illustrates how a page can rank second with no match. Among pages missing the label, the score favors those also matching fewer comparison labels.

The printed primary ranks give a mean reciprocal rank of 0.02541 with no first places. The test shuffled partners among pairs and separately permuted page identities across the full pool, 10,000 times each. It used the larger one-sided probability, 0.7202. The exact-hit count of one compares with null means of 0.78 and 1.29. The two near hits compare with 2.48 and 2.50. RF1b and IT2a also showed no ranking advantage on the same assignments. Their exact-hit counts were one and zero. These are sensitivity checks on the same manuscript.

See [s128 method](../../../plant-precedents/jon/record/tools/s128_p72_label_partner.py) lines 21–43, 107–132, 207–279, 298–327, 501–533, 659–664 and [results](../../../plant-precedents/jon/record/results_s128_20261019T090659.txt) lines 17–43, 55–67. The edit operation is in archive member `scoreboard/metrics_new.py` lines 100–112.

## Which inscription belongs to which drawing?

**s54.** Thirteen proposed page pairings came from ZL comments. The study compared all labels on the pharmacy page and an inferred item as primary tests. The whole row was descriptive. File order, comments and non-label interruptions defined rows. Container labels counted as items, continuation lines extended an item, and two item lookups fell back to the row. The parser chose the first alternative, split on doubtful spaces, removed apostrophes and braces, and replaced coded rare signs with question marks. All-question tokens dropped out. No inferred item produced a near hit on its proposed page. Neither primary test placed any partner in the top five. A descriptive segmented-core rank of 1 for f100r → f90v2 occurred without an item near hit.

**s128 P-72.** The author reports one unreplicated visual check, blind to the label–paragraph comparison. The 127 catalogue rows reduced to 39 pairs. Seven were judged “same” and 22 “plausible”. Intersecting the seven IDs with the 18 primary rows requiring a likely label leaves only P05, P06 and P26. The other 15 were “plausible”. The primary set has 16 distinct label lines, 15 distinct label strings and 17 distinct target pages. P23/P24 and P28/P29 reuse lines, P26/P31 share f96v. The 18 comparisons do not represent 18 independently established identities.

Two changes clarify why assignment matters.

- s54 chose the same f102r2 item for f18v and f23r. P05 and P06 used separate lines f102r2.21 and .22. Neither hit, with primary ranks 51 and 106.
- s54 chose f99r.45, marked Lc (container), `yteoldy` for f96v. P26 used f99r.46, marked Lf, `tolsasy`. The rank changed from 39 to 32 without a near hit in either case. The exact rank was 10 both times.

Pooling a row does not test a joint assignment of all inscriptions to all drawings. Changing assignments in those three strongest cases did not recover a reading. The aggregate s54 and s128 results overlap and should not be added.

See [s54 method](../../../plant-precedents/jon/record/s54_label_partner_text.py) lines 13–55, 83–97, 116–179, 315–328, [s54 results](../../../plant-precedents/jon/record/results_s54.txt) lines 15–41, [s128 frozen list](../../../plant-precedents/jon/record/s128_p72_label_partner.prereg.sha256) lines 4–27 and s128 results lines 25–43. Archive members `vparse.py` lines 17–28, `.inventory/registers/LEARNINGS.md` line 315 (L-358), `workflow/research/phase8-5-rescore.md` lines 201–215 and `runs/s116/units.tsv` lines 1, 337–338, 355, 360–361 document parsing, visual selection, the seven IDs and label locations. The separate s53 Part 1 correction in `.inventory/registers/DECISIONS.md` line 92 (D-086) explicitly exempts s54 and s128. Agreement with a catalogue comment still leaves physical attachment uncertain.

## What the controls establish

- s54 replaced each label with three tokens drawn from its proposed page, allowing one substitution per sampled token with probability 0.3. Eleven of 13 ranked first. This tests a strong artificial signal. See s54 method lines 267–281 and results lines 9–13.
- s128 used the first normalized word after DE in an Egerton 747 heading to retrieve its own chapter with headings removed. Among 445 eligible chapters, 21.1% had zero occurrences within one edit. All 200 subsamples passed the aggregate test, with a median 10 of 18 first places. These known heading–chapter relationships bypass the drawing and label assignment problem.
- The reported power of 0.9575 means **383 of 400 simulated sets** passed the primary significance test. Five randomly selected rows received one to three copies of a label token on a decoy page. Copy counts were calibrated only on positive Egerton chapters, capped at three. Each copy was unchanged or had one substitution, guaranteeing a near hit. The result measures detection of the group signal. It neither measures individual recovery nor includes the final cross-edition requirement. The separate synthetic five-link fixture passed 7 of 10 times. No comparable power result was reported for three reliable pairs, uncertain spacing or larger changes in form.

See s128 method lines 44–67, 343–435, 536–548, 631–648, 696–707, results lines 7–18 and [numerical record](../../../plant-precedents/jon/record/runs/s128/p72/s128_p72_pairs_table_20261019T090659.json) lines 5–21.

The most useful remaining distinction is between a label that changes form in running text and a wrongly paired drawing or inscription. Independently fixing more attachments and counterparts before reading the paragraphs would make a fresh test informative. The present results identify no plant name or sign value.

## Offline evidence

thisisntjon, [original repository at the audited commit](https://github.com/thisisntjon/voynich/tree/50bf29c733a31eb5b6d17c064131e3479c9060ed/record), [original download](https://codeload.github.com/thisisntjon/voynich/tar.gz/50bf29c733a31eb5b6d17c064131e3479c9060ed), [local archive](../../../plant-precedents/jon.tar.gz), retrieved 2026-12-17. [Existing register](../../../plant-precedents/sources.csv) lines 2, 5–7, 11, 14, 16–17 gives the SHA-256 checksums and URLs. Archive member paths above are relative to `voynich-50bf29c733a31eb5b6d17c064131e3479c9060ed/record/`. Local links into `jon/record/` use the same member paths.

Both scoring scripts and the archived edit helper match the s128 stub hashes, lines 29, 33–34. The export omits the original eye-check table, pinned VKB database and Egerton XML (stub lines 30–32), and s54’s ZL source. See archive `WITHHELD.tsv` lines 2, 435–436 and 1897. The [similarly named pairs.tsv](../../../plant-precedents/jon/record/data/translit/locus-disagreement/pairs.tsv) lines 1–2 compares transcribers. It cannot verify plant selection. The published output supports this audit, while a full independent reconstruction would require those inputs.
