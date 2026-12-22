# Can any rearrangement recover these 18 label–page links?

No proposed destination contains its complete label under either search in either transcription. Reassigning the labels among the same destinations can recover **at most one** match. The labels offer no usable way to identify this set of pages by literal repetition. The result also makes a zero score poor evidence against the visual pairing itself. Even the best assignment has almost no opportunity to score.

| Edition | Search | Own face | Pair rows with a hit anywhere on 128 faces | Best on original destinations |
| --- | --- | ---: | ---: | ---: |
| ZL3b | strict | 0/18 | 4/18 | 1/18 |
| ZL3b | embedded | 0/18 | 5/18 | 1/18 |
| IT2a | strict | 0/18 | 5/18 | 1/18 |
| IT2a | embedded | 0/18 | 6/18 | 1/18 |

The only reachable original destination is f48v. At f48v.9 both editions give `otchdy.otoldy.ytam` (ZL3b line 2087, IT2a line 1280, body positions 55–60 for the match). The label `otoldy` is assigned twice, from f89r1.4 to f57r and from f99v.2 to f44r. Either one can claim f48v. The f48v proposal itself is `chokam` from f89v2.6. IT2a places that string on f49v and f52r, neither a proposed destination. This proves the upper bound and supplies a witness. Counting the repeated f96v as two available slots instead of one gives the same answer.

Removing gaps does find more strings. For example f37v.1 has `qotoldy` in both editions (ZL3b line 1575 and IT2a line 957), so the embedded rule accepts the suffix. This illustrates its weakness as evidence for any specific unit. Another close case is `opchor`, assigned to f13v but present on f13r.1 (ZL3b line 532 and IT2a line 307). Recto and verso remain separate. A test of whether a whole leaf shares a name would change the prediction.

## Independent calculation

- The 18 rows use 16 source loci and 17 distinct destination faces. P23/P24 and P28/P29 each share a source. P26 and P31 share f96v. The rows are dependent, and the two EVA editions can share decisions. No independence or significance claim is implied.
- Read the pair identifiers, source loci and destinations from the archived list as plain text. Extract each label from its own edition, removing only a leading numeric annotation. For instance IT2a gives `saloiin.sheol` and `korain.y` where ZL3b has no internal stop. Keep `chor.olekor` together as a complete query in both.
- Search only IVTFF paragraph loci (P0, P1, Pc, Pr and Pt) on faces marked `$I=H`. Each edition has 1,608 such loci across 128 faces. The remaining herbal heading f65r has a label only (ZL3b lines 2649–2655, IT2a lines 1661–1662). This derives the pool directly from paragraph presence. The archived script uses a 30-token threshold (lines 100 and 519). Its normalization, approximate matching, controls and significance tests are outside this calculation.
- Strict requires both outer boundaries and all internal gaps, with commas and periods equivalent. Embedded discards both kinds of gap in query and text and allows matches within larger runs. Both require all label letters in order without substitutions or deletions. Neither crosses an IVTFF locus, `<->`, `<~>`, `<%>` or `<$>`. These interruptions can bound strict matches. Treat alternatives, braced forms, comments, extended codes, apostrophes and unknowns as opaque barriers that cannot supply a strict word boundary. This conservative choice may miss matches where a reading is recoverable. Embedded matches can abut opaque material.
- For each row connect it to every original destination with a hit. Find a maximum matching by augmenting paths. Columns in [pairs.csv](pairs.csv) show one optimum for distinct faces and one for the original multiset. Empty entries represent unmatched rows. [Summary](summary.csv), [all occurrence contexts](hits.csv) and [searched line numbers](pages.csv) permit inspection. Positions in hits are one-based inclusive in the raw locus body after heading and padding. Reproduce from this directory with `python3 recurrence.py` ([source](recurrence.py)). An initial assertion failed (`AssertionError`) because I summed the five locus counts as 1,602. Their sum is 1,608. The corrected run passed.

These results concern editorial strings. They leave the signs and their meanings unresolved. A repeated name with altered spelling or endings, or a label naming a part absent from the paragraph, remains possible. A stronger lead would need a rule that predicts which passage contains the counterpart before searching it, with the corresponding forms checked in the ink.

## Sources used offline

Existing copies accessed 2026-12-17. Original download dates for the two local transcription copies are unconfirmed. No downloads or archived code execution.

- thisisntjon, [local s128 script, lines 106–125](../../../plant-precedents/jon/record/tools/s128_p72_label_partner.py) · [original](https://github.com/thisisntjon/voynich/blob/50bf29c733a31eb5b6d17c064131e3479c9060ed/record/tools/s128_p72_label_partner.py#L106-L125) · [archive provenance](../../../plant-precedents/sources.csv). Commit `50bf29c733a31eb5b6d17c064131e3479c9060ed`. Script SHA-256 `84862797dbdd2a6acabb854fb3db65fdfb0a7abba08de150d498ad7a2dc94bfa`.
- René Zandbergen and Gabriel Landini, [local ZL3b](../../../../handoff/sources/ZL3b-n.txt) · [original](https://www.voynich.nu/data/ZL3b-n.txt). Version 3b, 2025-05-13. SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.
- Takeshi Takahashi, [local IT2a](../../../../handoff/sources/IT2a-n.txt) · [original](https://www.voynich.nu/data/IT2a-n.txt). Version 2a, 2023-02-02, modified 2025-06-25. SHA-256 `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`.
