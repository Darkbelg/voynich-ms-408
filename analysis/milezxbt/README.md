# Can the 96.4% claim help us read MS 408?

**22 December 2026 · [Compare the photographs and check the video](index.html)**

I would give the claimed percentage no weight in reading the manuscript. I could reproduce the changing scores and trace the final chart from time and position alone once the endpoints and curve shapes were known. The presentation could illustrate a separate calculation. I found no way to verify one, and no new word or passage to read.

## What Milez supplied

[Milez on X](https://x.com/milezxbt/status/2135469239658336571?s=19) · [saved post and visible replies](originals/mirror.html#m) · [post text and metadata](originals/fx.json) · [original video](https://video.twimg.com/amplify_video/2135468929124315136/vid/avc1/1920x1080/VYgYY3SNWEVy7C5E.mp4?tag=29) · [offline video](originals/video.mp4) · [source ledger](sources.tsv)

The post credits GPT-6.3 Astra with evaluating 2.4 million profiles. The 26-second clip compares six options, favouring Romance shorthand at 96.4% over five alternatives ranging from 14% to 63%. At [00:15.7](originals/video.mp4#t=15.7) it proposes separating prefixes and suffixes in 18 recurring patterns, then supplying vowels and connecting the results with botanical and astronomical terminology. At [00:20](originals/video.mp4#t=20) it claims **84% of herbal and zodiac labels** match fifteenth-century terms. That is a different claim from the overall score. No example pairs an inscription with a term. The audio consists of electronic tones.

I found no edition identifier, list of 18 patterns, rules for supplying vowels, term list, scoring formula, per-page values or evaluation on unused passages. The [quoted post](https://x.com/zynexsol/status/2134625844723134586) links to a general AI article, preserved in [the JSON under tweet.quote.article](originals/fx.json). The visible replies and searches for the post ID, title and distinctive phrases yielded no accompanying study. These checks cover what was publicly accessible at retrieval. Neither the model attribution nor the existence of a separate run can be verified from the clip.

## The page labelled f1r

At [00:01](originals/video.mp4#t=1) the scanner shows ten lines below fine roots. [Yale f1r](https://collections.library.yale.edu/download/tiff/1006076) ([scan 003](../../images/003_1r_1006076.tif)) has four blocks of text, red marks along the left and faint green showing through. Even [f1v](https://collections.library.yale.edu/download/tiff/1006077) ([scan 004](../../images/004_1v_1006077.tif)) puts the text beside the stem and the broad root below it. The [two layout observations](readers.md) give coordinates. The clip reuses the same plant for its label claim. A stand-in could be intentional. It prevents checking a single proposed alignment against the leaf.

## The graph and the counter

A page-by-page result should be traceable to individual pages. If the lines were drawn for illustration, simple functions of horizontal position might explain even fine variation across the graph. I checked the chart separately from the animated counters.

**Final chart, [00:24](originals/video.mp4#t=24).** I saw the whole graph before modelling it. For the numerical fit I used only x128–1255, excluding the central marker at x965–985. I estimated wave frequencies on those pixels, then rounded to simple coefficients. Each curve uses two sine waves with a trend, exponential for green and linear for red. The [formulas](plot.py#L10) take only horizontal position. I used the labelled 96.4 and 21 as the baselines, so this check cannot independently recover either headline figure. I fixed both before measuring the remaining columns.

| Line | Mean absolute error on x1256–1822 | Maximum error | Within one pixel |
|---|---:|---:|---:|
| Green, shorthand | 0.21 px | 0.70 px | 567/567 |
| Red, comparison | 0.51 px | 1.32 px | 529/567 |

The [overlay](index.html) lets you compare the calculated lines to the video. [Measurement code](plot.py) uses the centre of each bright line, weighting pixels by channel intensity above 120. The vertical scale goes from y676 at zero to y246 at 100%. The 567 columns are adjacent pixels of one chart. They are neither independent trials nor manuscript pages. This close match strongly favours an illustrative plot. A heavily smoothed illustration of real results remains possible.

**Counters, [00:06–00:10](originals/video.mp4#t=6,10).** At 6.333 seconds, the footer already gives 96.4% while the shorthand panel says 43.3% and the counter says 606,843. I used the final values, the transition and intermediate samples to infer two cubic timing curves. One controls the count and the other multiplies all six final scores by the same fraction. I wrote down [predictions](predictions.txt) for six intervening frames before inspecting them. All 42 numbers agreed with the [frame readings](readings.tsv) to displayed precision. These checks establish how well a timed animation reproduces the display. They cannot establish where the endpoints came from.

## What can be reproduced from the text editions?

[Yale’s Extent field](https://collections.library.yale.edu/manifests/2002046) ([local manifest](../../manifest.json)) records 102 leaves plus one. The [102 numbered leaves](../parallel/folios.csv) give 204 sides. The [project panel register](../../inventory/panels.csv#L4) divides these into 234 panels, ending at row 237. [Reddy and Knight, pp. 78–79](https://aclanthology.org/W11-1511.pdf#page=1) ([offline](originals/W11-1511.pdf#page=1)) already give 240 **pages** including blanks, 225 pages with text and 37,919 tokens. Calling 240 a count of folios confuses different units.

I reproduced [Zandbergen’s Table 9](https://www.voynich.nu/transcr.html#links) ([offline, lines 1295–1346](originals/transcr.html)) from two IVTFF files. A locus is an indexed line or inscription. Each contributes one group plus the breaks within it.

| Edition | Loci | Periods | Drawing interruptions | Join uncertain gaps | Split uncertain gaps |
|---|---:|---:|---:|---:|---:|
| [IT 2a](https://www.voynich.nu/data/IT2a-n.txt) · [offline](originals/data/IT2a-n.txt) | 5,215 | 31,829 | 875 | 37,919 | 37,919 |
| [ZL 3b](https://www.voynich.nu/data/ZL3b-n.txt) · [offline](originals/data/ZL3b-n.txt) | 5,385 | 30,129 | 758 + 6 | 36,278 | 39,026 |

[Counting code](check.py#L51) preserves both source files. It counts periods and the two interruption markers as breaks, skips markup and comments and varies the treatment of 2,748 ZL commas. The six less common interruptions are on [f34r](originals/data/ZL3b-n.txt#L1416). No alternative is selected and no apostrophe or doubtful character creates a break. IT has 225 page identifiers and 8,151 distinct literal groups including question marks. Reddy and Knight reported 8,114 types and described a Currier transcription. Agreement on the token total cannot identify the input. All these counts describe editorial decisions. I made no changes to the visual book or its divisions.

The clip puts **3.92 bits** under both a conditional entropy heading and character or glyph labels. In IT 2a, treating each literal transcription character as one, retaining question marks and representing each internal break by a period, I get **3.906 bits** for one character and **2.156 bits** for the next character given the previous one. Pairs never cross a locus. These are illustrative editorial measures. Neither identifies the signs in the ink. A frequency curve also survives changing the names of all word types. Its shape cannot select a Romance vocabulary.

## What would change the reading?

The [earlier review](../decipherment-review/01-attempts/attempts.csv#L35) already records the omission hypothesis. [Reddy and Knight, pp. 80–81](https://aclanthology.org/W11-1511.pdf#page=3) ([offline](originals/W11-1511.pdf#page=3)) found a positional resemblance to texts omitting vowels in a 43-page comparison from the biological and starred sections. [Lindemann and Bowern, pp. 25, 30–32 and figure 14](https://arxiv.org/pdf/2010.14697#page=30) ([offline](originals/2010.14697.pdf#page=30)) asked a different question. Adding vowel marks in Hebrew lowered conditional entropy, and their abbreviated or diplomatic European samples had higher conditional entropy than the comparison versions. Ordinary abbreviation or vowel omission alone fails to explain the unusually predictable sequences in those transcriptions. That leaves individual shorthand conventions open.

For [D3–D5](../../HYPOTHESES.md#ranked-assumptions), an advance would be a fixed expansion of one photographed inscription that predicts a second occurrence and distinguishes it from a plausible rival before the second picture is seen. If several expansions work equally well once the picture is revealed, the picture is supplying the answer. The [earlier five-name comparison](../session-review/proposals.md#L9) shows why the missing prediction matters. The video adds no evidence about which plant a label names (L3), where a zodiac name belongs (Z5), or the subject of the opening page (M1).

## Offline verification

Run `python3 analysis/milezxbt/check.py` and `python3 analysis/milezxbt/plot.py` at the project root. The latter uses FFmpeg. The [ledger](sources.tsv) covers the original X page shell, [FxTwitter response](https://api.fxtwitter.com/milezxbt/status/2135469239658336571), [Teapawt snapshot](https://teapawt.org/milezxbt/status/2135469239658336571), media, quoted article assets, cited editions, supporting figures, papers and Yale sources. The post text is available in [the main post](originals/mirror.html#m) on source lines 37–43 or in [the JSON](originals/fx.json). The original Yale manifest was already present with no recorded retrieval date. The ordinary colour TIFFs were restored against the [Yale index](../../index.csv#L4). As elsewhere in the project, originals and generated JPEGs stay local and are omitted from a text-only checkout.
