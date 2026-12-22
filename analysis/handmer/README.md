# What Casey Handmer’s Voynich experiments let us read

21 December 2026 · [Photographs and overlays](index.html) · [Post on X](https://x.com/CJHandmer/status/2134946519182893520) ([saved text](originals/post.json)) · [Handmer’s site](https://science.caseyhandmer.com/voynich/) ([saved site](originals/index.html), [write-up](originals/summary.html)) · [Source register](sources.tsv)

**I would exclude the apparent label beneath drawing 204, keep the drawing pair as a hypothesis, and allow two spacings when searching for the f75v inscription.** The first decision removes a misleading match to f1v. The second comparison shows where a search requiring fixed word divisions would miss a recurrence. Neither gives us a word meaning. Handmer presented a record of experiments and failures. He made no claim to a translation.

## What happened to the only hit in the nine-plant test?

The [published notebook, final result](https://github.com/CHandmer/voynich-attempts/blob/a58357f16f42ac365651359c89eae992ffb601df/NOTES.md#L5992-L5995) ([offline notebook](originals/repo/NOTES.md), lines 2453–2495, 5976–5995 and 7002) describes an unusually relevant test. Out of 30 comparisons, nine small drawings had writing the team could assign to them by position. The team chose boxes with the writing masked, then asked whether a machine-read word occurred on the corresponding herbal page. They report one common match, drawing 204 on f102r1 against f1v. They judged the result inconclusive, with a final permutation p of 0.41. They had dropped 203 for lack of separate writing. The two drawing pairs in [their list](originals/repo/refdata/petersen_pairs.json#L890-L907) are the same ones in our [vessel 38 hypothesis](../../HYPOTHESES.md). They supply no independent botanical identification.

### What the photographs establish

[Align the two colour photographs](index.html#edge). This overlap was already identified in our [study of vessel 38](../recipe-reverse/v38/README.md). The connection to Handmer’s particular result is the finding here.

| Where to look | Original pixels, measured from top left | What can be checked |
| --- | --- | --- |
| [Scan 180](../../images/180_101v_part_and_102r_1006251.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006251) | [180115001–010](../parallel/index.html#180/2/180115001), x4640–4942 y3135–3200 | Below the blue base. The ragged edge hides the upper part of an eye. A dark double loop and a long tail survive. The right end is pale. |
| [Scan 183](../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254) | [183053041–049](../parallel/index.html#183/0/183053041), x1895–2208 y3086–3173 | The same two groups end the penultimate line of f103r. The ruling and diagonal stain agree too. The final group starts with an eye, a down-left diagonal and a separate ring before the faint tall strokes. |
| [Scan 4](../../images/004_1v_1006077.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006077) | [909–911](../parallel/index.html#4/0/909), x1258–1405 y2472–2561 | On f1v, seventh running row left of the stalk, a low bar crosses two stems. One additional cup follows, then a descending pocket whose end meets the eye of the row below. |

The outlines of the last groups on f103r and f1v differ even allowing for fading. [Reader C](readers/C.txt) independently located the underlying row. C saw three possibly separate cups in the first group on f103r. The book has a bare pair and one cup at 183053042–043, but three individual cups at 180115002–004 in the other photograph of the same ink. The far right tall form is uncertain too. Neither judgment affects which leaf carries the ink. The earlier description of a scratch at 180115001 should be superseded here by the edge of the upper leaf. The book retains all ten locations on scan 180, including three open readings at 180115001, 180115009 and 180115010. They cannot count as a second independent occurrence.

I searched the full f103r photograph for the 325 by 84 pixel box at one fifth scale. The best grayscale match centred near (2045,3140), correlation 0.728. In a separate local check the two parts gave offsets of (2734,31) and (2732,33) pixels from scan 183 to scan 180. The correlations of the 3 by 3 pixel patch means were 0.838 and 0.899. These measure image agreement only. [Procedure](edge.py) · [Coordinates and results](edge.json)

### How securely can we identify Handmer’s box?

**Probable, with a specific missing record.** The notebook at line 2479 and [test script, lines 7–17](originals/repo/scripts/pharma_petersen_test.py#L7-L17) assign item 204 to `179_059`. Handmer numbers canvases from zero. Canvas 179 is scan 180, with three panels.

1. In [boxes.json](originals/data/boxes.json) the only released box starting between x2800 and 5100 below y2800 is `["179"][38]`, x4616–4941 y3134–3218. That is precisely the exposed writing. The other box with the same assigned locus, entry 68, is on the far right at x7690 y1717.
2. The former box is tagged f101v line 26, despite being under the middle panel. [The matching code](originals/repo/scripts/build_fragments.py#L77-L102) searches across all folios on the canvas. A similar transcription can supply a wrong folio. The [site export](originals/repo/scripts/ocr_site.py#L24-L41) puts matched fragments under that approximate locus.
3. In [pages.json](originals/data/pages.json) the last of four such readings, `[179].ocr.f101v[59]`, has two groups. Its second is the reported match to `[3].ocr.f1v[17]`, token 4, counting from zero. On the unobstructed view, `[182].ocr.f103r` line 53, the machine reads both end groups differently. The f101v list combines views. Array position 59 cannot establish the fragment ID.
4. [Fragment creation](originals/repo/scripts/build_fragments.py#L31-L41) numbers segmentation rows before filtering. The [box export](originals/repo/scripts/build_boxes.py#L7-L15) filters again and drops the IDs. The original `data/ocr/frags/_meta.json`, `data/ocr/frags_match.json`, `data/ocr/own_transcription.json` and `data/out_pharma_petersen.json` are absent from the release. A raw box for `179_059` elsewhere would overturn the attribution. It would leave the physical overlap intact.

If this is the box, removing 204 leaves zero reported hits among the other eight items. That is a subtraction from the record. I have not recomputed a significance test on those eight. This says little about whether small plants are named elsewhere.

### A real recurrence beside vessel 38

The two stems interrupt the last lines beside the red vessel. In [the wider photograph](photos/layout.png) inspect 180023001–024 at x3147–4348 y2214–2342 and the distinct marks 180114001–006 at x2936–3125 y2137–2235 in the red paint. I see no separate baseline or pointer assigning either plant its own caption. The running text could still name them.

A broad match to the f1v crossing, extra cup and descent occurs **in the writing beside vessel 38**, [180019041–043](../parallel/index.html#180/2/180019041) at x4823–4975 y1947–2079. The [earlier inventory](../vessel-comparison/identification/nearby-text.tsv#L389) records it too. The visual book has [267 such sequences on 108 scans](crossings.tsv), including longer contexts. Just 87 are entire single runs, on 58 scans. A high left return is visible on f1v. The apparent free tip and weak low bridge here leave a cup beside a tall pair followed by a barred pair as a live alternative. The lower candidate, 180022015–018 at x3872–4028 y2142–2254, lacks an unambiguous cup left of the two stems. [Reader D](readers/D.txt) records both and the doubtful ending at 180031036–038.

**Adding the preceding ring and crossed eye cuts 267 occurrences to [11 on nine scans](extended.tsv).** [See all eleven](index.html#longer). This extension was selected after inspecting the match. The index puts 36 pixels between the eye and the crossing on f1v, inks 907–911. Beside vessel 38, inks 180019039–043, their boxes overlap by two pixels. Their low strokes still have a little space between them.

The best rival is [f101v on the same scan](../parallel/index.html#180/1/180004006), x642–896 y2573–2709, inks 180004006–010. It too has a 36 pixel interval and an apparent left return. An unresolved mark at 180004001 is earlier in the enclosing run. The immediately preceding form differs in the three places, a double loop on f1v, a raised arm beside vessel 38 and an open cup on f101v. The five also occur twice on [f99r](../../images/175_99r_1006246.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006246)), 175006004–008 and 175009017–021, with a wide and a much narrower interval. A recurring phrase or simply two common neighbouring groups can explain the match. I would require the same longer context to pick out a preselected herbal face above comparable alternatives before using it as a plant name. Our [earlier comparison of 80 picture pairs](../reading-book/evidence/plantalign/README.md) found three intact recurrences against five expected.

## The useful lead in the picture-label catalogue

[Handmer’s labels tab](https://science.caseyhandmer.com/voynich/?tab=labels) ([saved data](originals/data/labels.json), [methods](originals/labels.js#L153-L196)) asks whether an isolated inscription can appear elsewhere as two adjacent words. This is a separate study from the plant test. The sites of these comparisons were found through transcriptions. The recognition model itself learned from Zandbergen–Landini labels ([OCR script](originals/repo/scripts/ocr_own.py#L1-L3)). These sources cannot independently settle the strokes or spaces.

### Repeating the count

I used the supplied two-part proposals, then rebuilt the links from the two editions in [the page data](originals/data/pages.json). I required identical label text, exact tokens separated by a period in the same uninterrupted stretch of a P0 line in both editions, and a different numbered leaf from the label. I retained the original readings, comments, doubtful separators and alternatives, with no silent substitutions in this strict comparison. The table’s eligibility and initial divisions are inherited. Handmer’s team pooled some rare signs and picked cuts by recurring endings. I did not reconstruct that selection from scratch.

* [133 shared eligible positions](catalogue/candidates.tsv) give **36 matching positions, 32 distinct spellings and 85 links** to 75 running lines, exactly reproducing the published strict list. The 85 include 78 distinct spelling and line combinations. The complete lines in the two editions are identical in just 14 of 75 cases. Allowing every P subtype adds a link from f101v.6 to f86v3.3. [Reconstruction](catalogue/check.py) · [Links](catalogue/links.tsv)
* The broader test scores each edition separately. For each label, hold its first block and try every second block on its leaf, counting the fraction that occur as neighbours in running text on another leaf. Adding these fractions gives the exact mean for a random reassignment. I also made 19,999 random reassignments without replacement per condition. The site gives its own tail estimates. The small differences are consistent with resampling. [Independent code](catalogue/shuffle.py) · [Output](catalogue/shuffle.json) · [Published rule](originals/labels.js#L64-L98)

| Edition and treatment of doubtful commas | Observed | Expected | Ratio | My upper tail | Site upper tail |
| --- | ---: | ---: | ---: | ---: | ---: |
| Zandbergen–Landini, join | 48/189 | 38.23 | 1.26 | .00865 | .00715 |
| Takahashi | 53/177 | 47.47 | 1.12 | .09430 | .09365 |
| Zandbergen–Landini, split | 56/180 | 48.47 | 1.16 | .03120 | .03260 |

The team required at least 1.5 times expectation and p at most .01 in both editions. The effect misses that target. The easier comparison to arbitrary cuts favours common word endings. In a separate plant and vessel test, after matching length, outer signs and the presence of two internal sign types, the label alone divided in only 12 of 32 decisive comparisons in the first edition, below the 65% target. The [notebook, lines 18093–18097](originals/repo/NOTES.md#L18093-L18097) attributes this work to the GPT collaborator. The collaborator’s original scripts are absent.

### One line offers its own comparison

Among those 85 links, just [one](catalogue/links.tsv#L46) has the complete undivided spelling on the very same running line as the proposed pair in both editions. That was my selection criterion after rebuilding the catalogue. It fixes the writing surface and local scale. [Compare the photographs](index.html#spacing).

* On [f68v2](../../images/124_68v_1006197.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006197)), second row above the diagram, follow [124023024–028](../parallel/index.html#124/2/124023024) at x4808–4981 y509–582. Two offset loops precede a short arch, an eye with a fine diagonal down-left, a second pair of loops and a pocket with a long descent. There is about **21–23 px** after the eye’s right spur. A little farther right, [124023035–039](../parallel/index.html#124/2/124023035) at x5221–5360 y496–573 has about **5–8 px**. The second double loop there is open at lower left, a genuine qualification. Both readers also saw a cup where the book has a ring at 124023031, between the two occurrences.
* On [f75v](../../images/136_75v_1006209.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006209)), the upper line of the eighth compartment, [136037001–005](../parallel/index.html#136/0/136037001) at x1827–1948 y1508–1566, has about 5–7 px in the same place. Here the **first** lower loop is open. The third compartment, 136027001–005 at x1018–1150 y1396–1475, has about 12 px. The editions disagree over the latter division.
* The strongest objection to treating this as one indivisible unit is [f94r](../../images/169_94r_1006240.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006240)), [169006023–027](../parallel/index.html#169/0/169006023), x1403–1588 y775–847. The low bodies leave about 45 px after the third form.

The [visual book](../parallel/index.html) indexes **33 sequences on 25 scans** with these five base groups in uninterrupted order within one original segment, sometimes inside longer runs. It records no break at the test point 22 times, a possible one nine times and a clear one twice. These are editorial categories. The [linked list](index.html#list) and [positions](witnesses.tsv) preserve them. The box gaps can be smaller than the visible low gaps because they include long diagonals and overhanging loops. Two readers checked the main passages. The 33 index hits remain candidates for visual comparison.

**Search both divisions.** A recurrent two-word expression written closely would fit, as would a single group with internal space. Distinct signs at the open lobes could reduce the set. A stronger reason to split would be finding the proposed parts in the same positions with other partners, predicting a visible interval on other leaves before opening their images. The [earlier isolation study](../reading-book/evidence/isolation/README.md) shows why the separate existence of the two parts alone is insufficient.

### How the three selected examples fare

Handmer’s team picked its display examples after counting. [View all three pairs](index.html#plates). The following are approximate clear intervals at low body height in original pixels. The linked photos show adjacent lines or illustration. The number after a folio is the edition’s locator.

| Inscription and running line | Indexed locations and original windows | Assessment |
| --- | --- | --- |
| [f102v2.27](../../images/181_102v_part_1006252.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006252)) and [f48v.3](../../images/096_48v_1006169.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006169)) | 181119001–007 x1500–1759 y2103–2179 and 96005001–007 x1999–2266 y549–600 | The gap after the hooked foot widens from at most about 7 to 44. Two free slants precede a returning bowl. A pale break in the arch on f48v leaves a cup and third slant possible. |
| [f70v2.30](../../images/127_70v_part_1006200.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006200)) and [f75v.3](../../images/136_75v_1006209.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006209)) | 127061001–007 x1237–1363 y2042–2228, viewed 120° clockwise, and 136002012–018 x1002–1270 y440–532 | About 9–11 versus 42 after the fourth group. Weak arches on the curved page. A separate dab above the opening ring on f75v. |
| [f80r.2](../../images/145_80r_1006218.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006218)) and [f76r.11](../../images/137_76r_1006210.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006210)) | 145102001–006 x295–426 y96–155 and 137008024–028 x1189–1358 y730–793 | Weakest case. About 12–13 versus 17–24 after the second group. A clear shared bar in the line is at most faint above the two cups on f80r. The book keeps them separate. |

[Reader A](readers/A.txt) and [Reader B](readers/B.txt) inspected different sides of these three examples and overlapped on f68v2 and f75v.32. The four readers used the [definitions](../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../dictionary/10-review/visual/reader-guide/key.png) and [variants](../dictionary/10-review/visual/reader-guide/variants.png) from the start in separate contexts. They received target regions without proposed answers. Their original reports retain tentative readings and expansions of G13. The readers inspected preselected locations independently.

A related [Bouchard study](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-une-phrase/RAPPORT.md#L3-L11) ([local report](../bouchard-overlap/originals/research/2026-11-18-noms-dans-une-phrase/RAPPORT.md)) began with a known repetition on f99r. Relative position worked for two further known recurrences. Trying to predict the exact writing from position on f88–89 then failed in all 12 checkable predictions. That is a different test from finding a division across leaves. His later [photo-first study](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-encre-seule/METHODS.md#L3-L9) ([local methods](../bouchard-overlap/originals/research/2026-12-15-encre-seule/METHODS.md)) detected on images but used an existing map and transcriptions for evaluation. I make no claim of priority for the spacing observation.

## What the large numbers measure

### 1,060 entries

[Handmer’s inventory](originals/repo/reports/writeup/inventory.json) agrees with [the web catalogue](originals/data/inventory.json) on IDs, titles, dates, contributors, status and audit flags. I count 512 negative, 111 positive, 106 partial, 180 descriptive, 21 tools or data, 75 inconclusive and 55 void. A positive can record a successful control or evidence against a proposal. Entries 67, 316 and 317 cover overlapping stages of the same plant comparison. Treat the total as a research log.

Of 513 lead or joint entries, the [site builder](originals/repo/scripts/writeup/build_page.py#L152) counts 188 early and 166 later entries as registered. The earlier series explicitly labels 59 post hoc. Of 547 collaborator entries, 42 carry the audit flag and 63 positive entries lack it. The public snapshot gives the written chronology, without an independent commit history for each registration. The notebook is valuable for its corrections. For instance, [lines 18064–18070](originals/repo/NOTES.md#L18064-L18070) withdraw the idea of a separate column after drawings when a shuffle allowing spurious self-pairs was replaced.

### The 91% claim

The [write-up, line 147](originals/summary.html#findings) compares a model of stated rules with a fixed ensemble of four predictors. On 3,775 held-out words, the gap to that ensemble fell from 1.25938 to 0.10783 bits per word. Dividing the improvement by the initial gap gives **91.44%**. That is a fraction of a chosen prediction gap. It gives no percentage of signs understood, meaning recovered or even total structure explained.

The [registered comparison](https://github.com/CHandmer/voynich-attempts/blob/a58357f16f42ac365651359c89eae992ffb601df/NOTES.md#L17168-L17194) ([offline notebook](originals/repo/NOTES.md#L17168-L17194)) also allowed a blend. Lower scores mean better prediction. At [checkpoint six](originals/repo/reports/glm_checkpoint6.json), the rules scored 10.461, the ensemble 10.353, the blend 10.218. The remaining gap to the better predictor was **0.243** bits per word, down from 0.297 at the preceding checkpoint. Both calculations are reproducible from the published scores. I did not retrain the models.

### Is the writing exceptionally predictable?

Yes, for the particular transcription tested. I recomputed all 14 Zandbergen–Landini statistics from the [original ZL3b-n](https://www.voynich.nu/data/ZL3b-n.txt) ([existing local file](../../handoff/sources/ZL3b-n.txt)) and repeated the distance calculation against the published [catalogue](originals/repo/reports/langbank/catalog.jsonl) and [feature values](originals/repo/reports/langbank/features.jsonl). [Code](audit.py) · [Output](audit.json) · [Handmer’s analysis](originals/repo/reports/langbank_rank_v1_1.json)

The [published transformation](originals/repo/scripts/langbank/features.py#L16-L38) takes paragraph lines, replaces angle-bracket markup with separators, keeps the first bracketed alternative, removes braces and apostrophes, splits at periods, commas and whitespace, and retains only lowercase ASCII tokens. This loses doubtful spacing, alternatives and some unusual forms. It joins the surviving 34,863 tokens with single spaces. The reversed-pair score compares counts to ten shuffles within 172-token stretches. The [ranking](originals/repo/scripts/langbank/rank.py#L9-L26) scales each feature by the comparison median and 1.4826 times its median absolute deviation, then uses Euclidean distance.

* The relevant full-length set is 1,447 texts with 1,140 language codes. It includes 973 Bible texts and 281 encyclopedic ones. In the [notebook correction](originals/repo/NOTES.md#L18074-L18080), 11 of the 19 medical, herbal and astrological comparisons only qualify for the shorter test.
* The closest text is 6.569 units away. Of 1,447 comparisons, 1,443 had a closer neighbour, reproducing 99.72%. The name of that nearest neighbour, Bangwinji, carries no translation implication. Individual measures can have counterexamples. Seven texts exceed the ZL reversed-pair score of 0.879, including Finnish folk poetry at 0.993.
* Conditional next-letter entropy, computed as adjacent-pair entropy minus single-symbol entropy with spaces included, is 2.109 bits on ZL. The lowest in this pool is 2.188. Joining doubtful commas instead gives 32,406 tokens and 2.124 bits.

To check how much the counting unit matters, I ran the same last calculation on a fixed set of 33,429 comparable runs with assigned physical lines from the [current visual book](../parallel/inventory.cjs). All rows below retain recorded variant tags, including available return variants. A whole G13 retains its slant count. An expanded G13 counts its arch, recorded short slants and return separately. The second gap rule removes only possible spaces between immediately consecutive positions within a segment. It never silently bridges unresolved ink.

| G13 treatment | Gap rule | Bits per step | Published comparison texts below it |
| --- | --- | ---: | ---: |
| Whole | All indexed gaps | 2.354 | 9 |
| Expanded | All indexed gaps | 2.205 | 1 |
| Whole | Join possible gaps | 2.653 | 124 |
| Expanded | Join possible gaps | 2.466 | 25 |

The [full table](sensitivity.tsv) also shows pooling of variants, pooling of whole G13 forms and inclusion of other runs. With variants pooled and indexed gaps retained, the change from whole by slant count to expanded moves the result from 2.297 to 2.146, across the comparison minimum. Handmer also explored mergers. The same sample of visual runs gives different results as we vary the units. ZL uses a different selection of passages. Comparing a sign step with a letter step is illustrative. The rank depends on decisions we still need the ink to settle. I would keep strong local constraints as a working observation and leave the underlying language open.

The best reason to withhold judgment on meaning comes from the team’s own [control](originals/repo/reports/langbank_pseudo.json) ([notebook lines 18099–18114](originals/repo/NOTES.md#L18099-L18114)). When each method of making artificial text was withheld in turn, the test detected only **2 of 20** artificial samples. It used the older 1,361-text pool. The authors declined to classify MS 408. The 37% versus 63% in the [blog draft, line 26](originals/repo/site/public/blog/voynich-post.html#L26) are an agent’s judgment. I would assign no such odds from this test. The [team’s own list](originals/data/leaves.json) still marks shorthand and invented vocabulary with real grammar as untested.

## Offline evidence and reproducibility

* Casey Handmer’s [21 December post](https://x.com/CJHandmer/status/2134946519182893520) was retrieved as [JSON](originals/post.json) through [FxTwitter](https://api.fxtwitter.com/CJHandmer/status/2134946519182893520). The native X page was unavailable. The text links directly to the project. No attached media were listed.
* The [published GitHub snapshot](https://github.com/CHandmer/voynich-attempts/tree/a58357f16f42ac365651359c89eae992ffb601df) ([README](originals/repo/README.md), [archive](originals/voynich-attempts.tar.gz), [commit](originals/commit.json), [tree](originals/tree.json)) is `a58357f16f42ac365651359c89eae992ffb601df`, exported from working commit `355320adf`. I verified all 1,722 files against both the archive and Git blob IDs. The [source register](sources.tsv) gives paths, source URLs, dates, versions, attribution and SHA-256. It includes existing project originals with their recorded dates and flags the unknown first ZL retrieval date.
* The [public exhibit](https://science.caseyhandmer.com/voynich/) ([offline files](originals/index.html)) includes 213 page images, 213 thumbnails and supporting figures. Relative links reuse identical files from the archived repository. The exhibit fetches local data and needs a local web server for full navigation. From this directory use `python3 -m http.server 8765 --bind 127.0.0.1 --directory originals` and open the server root. Outgoing links and remote zoom services still require a network. Our [photo comparison](index.html) opens directly offline.
* The [archive README, lines 8–12](originals/repo/README.md#L8-L12) notes unavailable raw comparison texts, redistribution limits and a missing working module. I used the published comparison features. The underlying comparison texts were outside this reproduction. The segmentation inputs, trained recogniser, raw box associations and most collaborator source directories are absent. This is a targeted audit. I did not rerun every experiment.
* [Book analysis](book.py) uses the book’s own position and panel logic, checks the current location, run, key, held and outside tables, counts joined aliases once and preserves split positions. Searches keep G13 whole and compare base codes with variants pooled. The sources retain the distinctions. The photo page uses [MS 408 Forms](../font/README.md) for the comparison drawings. [Publication code](publish.py) records all crop windows. Only the zodiac detail is rotated. No book, dictionary, reading decision or hypothesis was changed.

From this directory, rerun with Python 3.11 or later, Pillow, Node and the libvips command line installed. The checks use local files.

```sh
python3 -B audit.py
python3 -B catalogue/check.py
python3 -B catalogue/shuffle.py
python3 -B book.py
python3 -B edge.py
python3 -B ledger.py
python3 -B publish.py
```
