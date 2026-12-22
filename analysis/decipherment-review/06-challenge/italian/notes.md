# What do five proposed star labels teach us?

**POLAR and EXPE alone cannot recover any of the other three in full.** With the right transcription, each of the three can be recovered when the other two are supplied as well. The same few examples teach one another the missing letters. This supports internal consistency. It gives us no independently deciphered name.

## Which strings were tested?

Caspari and Faccini propose the spellings below in [Figure 1, p. 4](../../01-attempts/comparisons/caspari.pdf#page=4) ([original](https://pure.mpg.de/rest/items/item_3644902_2/component/file_3644903/content)). I used their literal strings, including initial O, removed apostrophes for matching and lowercased them. I supplied no expansion such as *Experia* or *Corvo*. The paper describes an iterative search, including TORPORE as another early clue (pp. 3–4, 13–14). This test isolates the five labels and does not reconstruct the authors’ discovery order.

| Panel | Proposed | Locus | Editorial forms | Lines in ANCHORS.json |
|---|---|---|---|---|
| A | POLAR | f68r2.19 | cholar, chodar | 5–101 |
| B | EXPE | f68v2.17, beyond star | ypchy, yypchy | 103–199 |
| C | TOARE | f68r3.11 | doaro, doary | 201–288 |
| D | O’CETE | f68r1.15 | otydy | 290–372 |
| E | O’COR | f68r1.26 | otor | 374–456 |

[Bouchard’s archived lines and image locations](../../../bouchard-overlap/originals/voynich_phase40/ANCHORS.json) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase40/ANCHORS.json)) supply the inputs. The script re-extracts each string before the end marker, takes only the part after the star separator for B and removes interlinear alignment padding `!`. Raw readings remain in the archive. For C, see lines 224–286, especially ZL 3179, IT 1994 and interlinear lines 137–139, [Yale 1006196](../../../../images/123_68r_1006196.tif) ([original](https://collections.library.yale.edu/download/tiff/1006196)), x 5150–5600, y 1110–1490. These are inherited locations and editorial choices. I made no new visual judgment.

## A fixed code inferred from the examples

I enumerated every legal split into distinct prefix-free codes of 1–3 EVA characters per proposed letter, both directions, common silent suffix length 0–2. I tested all 120 assignments of the **same five spellings** for each of eight local variant combinations. Exactly one assignment works, the published order on `cholar ypchy doary otydy otor`. All five occur under interlinear code V. Codes H, U, ZL and IT instead supply the same sequence with `doaro`. The six remaining combinations have no common witness code among these lines. The witnesses describe the same ink.

For V the sole fitted code reads forward without a suffix. EVA `ch o l a r y p d t` give `P O L A R E X T C` respectively. Fitting afresh after each omission gives the following [results, lines 198–468](results.json).

| Removed | What the supplied examples determine |
|---|---|
| A | Two keys. B splits as y-p-ch-y or y-pc-h-y. Neither training set supplies L. |
| B | One key. The first E is read, then the code for X is missing. |
| C | TOARE on doary. The identical four examples give TOARO on doaro. |
| D | OCETE |
| E | OCOR |
| C and D | Neither complete. Only these two teach d → T. |
| D and E | Both stop after O. Only these two teach t → C. |
| C, D and E | A and B give seven values. Both d and t remain unknown. |

The five single omissions and permutation result agree with [phase 40, lines 23–70](../../../bouchard-overlap/originals/voynich_phase40/RAPPORT.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase40/RAPPORT.md#L23-L70)). I added grouped omissions to expose the dependence. This is a new calculation after seeing the earlier result. No historical answer was hidden from the investigator.

## Could the same rules give different strings?

I separately enumerated all literal parses using [phase 38’s partial EVA interpretation, lines 2–97](../../../bouchard-overlap/originals/voynich_phase38/KEY.json) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase38/KEY.json)). The authors’ [Table 1, pp. 5–8](../../01-attempts/comparisons/caspari.pdf#page=5) allows P/F, X/SS and a possible N where separate A and R might be read. The enumeration permits these choices independently at each occurrence, without checking whether the individual marks warrant them. It keeps prefixes and adds no missing letters or dictionary test.

| V input | All literal outputs in this interpretation |
|---|---|
| cholar | POLAR, FOLAR, POLN, FOLN |
| ypchy | EXPE, EXFE, ESSPE, ESSFE |
| doary | TOARE, TONE |
| otydy | OCETE |
| otor | OCOR |

That gives 32 combinations. Even if we demand that some fixed code can also generate the same output strings, eight survive ([lines 469–552](results.json)). The fixed code can split the input differently. For example, FOLAR and EXFE work together by simply changing `ch` to F throughout, keeping C, D and E unchanged. These are formal rivals with no claim to equal linguistic or astronomical plausibility. The permutation test never changes the proposed spellings and therefore cannot distinguish this rival.

For `doaro`, even the broader table gives **TOARO or TONO**, never TOARE ([lines 64–137](results.json)). In the fixed model the five positions leave no room for extra symbols and the repeated o cannot yield two different letters. In the broader table, grouping ar as N still leaves the last o unchanged. The alternative `chodar` loses L, and `yypchy` doubles the initial E. Neither recovers its published spelling under the partial table.

This rules out a literal application of both tested mappings to those particular editorial inputs. The authors worked from images and explicitly disputed transcription boundaries (p. 9). They supplied no EVA mapping, and their contextual expansions are outside this calculation. A decisive next check would fix how to distinguish final O from E and A+R from N on independent marks before seeing a further label’s proposed identification. Until then the names cannot decide which marks were written or which language to read.

## Reproduction and provenance

Run `python3 test_names.py` here with Python 3.9 or later. [Code](test_names.py) reads only the two JSON data files and writes [results](results.json). Models list direction, suffix and letter-to-code dictionary. Decoding stops at the first unrecognized code. Unlike [phase 40’s protocol, lines 7–13](../../../bouchard-overlap/originals/voynich_phase40/PROTOCOL.json) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase40/PROTOCOL.json#L7-L13)), enumeration continues past two solutions and retains incomplete prefixes for each alternative. No archived code ran. The initial launch failed on Python 3.9.6 with `TypeError: zip() takes no keyword arguments`. Removing the optional strict argument allowed the calculation to complete.

Retrieval dates, versions, original URLs and checksums are recorded in the [paper inventory, line 2](../../01-attempts/comparisons/sources.csv) and [repository inventory, lines 10595, 10791, 10796–10797, 10800](../../../bouchard-overlap/sources.csv). [Phase 40 sources, lines 38–75](../../../bouchard-overlap/originals/voynich_phase40/SOURCES.json) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/voynich_phase40/SOURCES.json#L38-L75)) identify the interlinears and modern versions.
