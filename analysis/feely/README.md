# Reapplying Feely's 1943 method to f78r

## Question

Joseph M. Feely's 1943 pamphlet *Roger Bacon's Cipher: The Right Key Found* proposed a reading of MS 408 by treating its signs as heavily abbreviated medieval Latin. His results were rejected. What happens if his own alphabet and readings are applied again to f78r, where he worked, and then to his own page's prose and to a page he did not use?

## Short answer

Reapplying Feely's method to f78r reproduces his six label readings only by giving signs values his own printed alphabet does not give them, and it does not extend to the rest of the page or to another page.

- **His alphabet is not a substitution key.** Figure 25 of D'Imperio reproduces his hand-drawn chart (adapted from Feely 1943, pp. 11, 34–35): the same drawn shape carries several single-letter and multi-letter values (for example `2` = A, T, ST, RUM; `ḞḞ` = UND, UNDR, PERM, EM, ME, MER; `8` = I, EX, ME; `9` = R with compounds). Applying the chart's printed values as a fixed key gives neither his readings nor Latin.
- **His own six readings disagree with the chart.** Of 51 drawn-glyph positions in the six readings, **14 (27%) use a value not printed for that glyph**. The main conflicts are `ɡ` = N where the chart says L / NE / TINC (8 positions), `9` = NTR where the chart says R (3 positions), `o` = U where the chart gives F / O / B / V (2 positions), and `ḞḞ` = UNDU where the chart gives UND / UNDR (1 position). The same glyph also receives different values inside one word (o = F, O, U; c = M, C; 2 = T, ST). The reviewed dictionary groups the final sign of L2 (`▲■◆★✚`) and L3–L5 as the same sign group G75 (`✚`), yet Feely reads it N in L2 ("FEMMIN") and NTR in L3–L5.
- **The chart allows enormous numbers of readings.** Treated as alternatives, the chart permits 144 letter strings for L2, 1,728 for L1, 2,592 for L3, 432 for L4, 72 for L6, and 17,915,904 for L5. None of the claimed readings is among them (L5 not enumerated, but it contains values the chart never gives `ɡ` or `9`). This makes Friedman's objection concrete: the method supplies letters freely.
- **A fixed chart key gives gibberish on f78r, f79r and 12 other pages.** Applying one fixed value per sign to the 293 prose tokens on f78r yields strings such as `E?CIFT ?CIR ?F?MMCIR ?FECIR IR ?FEFL FER`. Of 148 fully decodable prose tokens, only 2 (`EST`, `FECI`) match the Latin baseline word list (1.4%); on the unseen page f79r, 0 of 140 fully decodable tokens match. Across 13 further pages (2,339 covered tokens), the best literal result is 10/290 (3.4%) and every match is a short word (`EST`, `E`, `RES`, `ES`); the single best key over all 2,487 tokens uses absurd values (`□`=TINC, `◆`=CC, `◈`=A) and matches 123 tokens (4.9%), dominated by `ISTINC` ×50 and `A` ×29. Shuffling signs within each page shows these hit rates are at chance.
- **The signs do not sit where their assigned letters sit in Latin.** The sign read as R or NTR (G75, `✚`) makes up 11.2% of all signs and is word-final in 87.9% of its occurrences; it ends **40.1% of all 34,453 comparable words**, against Latin final R at 3.3% of words and the commonest Latin final letter S at 21.7%. G54 (read L in the chart, N in the labels) is word-final in 59.3% of occurrences (Latin L: 2.8%); G63 (2/T) is word-final in 68.8% (Latin T: 22.4%); G57 (a/S) is inside a word in 82.8% of occurrences (Latin S: 35.4% inside, 44.7% final); G2 (cc/M) is initial in 56.4% (Latin M: 17.5% initial, 48.4% final). If `9` stood for NTR, it would be about two orders of magnitude more frequent than NTR in Latin (0.12% of Latin letter positions).
- **The FEMMIN sequence recurs widely and is not fixed.** The exact sign sequence of L2 (`▲■◆★✚`) occurs 46 times on 29 folios (5 times as a standalone label, 41 times inside running lines). That is not impossible for a common Latin word, but the reading changes the final sign's value between L2 (N) and L3–L5 (NTR).

**What this changes for reading.** It does not decipher any passage and leaves us no closer to reading the manuscript. It does establish concretely why Feely's proposal fails as a cipher — internal contradiction, no fixed values, no generalisation, and a word-final distribution unlike Latin — rather than merely repeating Tiltman's and Friedman's verdicts. It also separates two questions: rejecting Feely's multi-valued scheme is not a rejection of genuine medieval abbreviation in MS 408. His one frequency-plausible expansion (G6 `ḞḞ` = UND: 0.2% of signs against 0.16% of Latin letters) shows that an occasional abbreviation could fit; a genuine test would need a defined inventory and a rule for when each value applies, checked across the book.

## What Feely did

D'Imperio ([§5.2, pp. 35–36](../decipherment-review/01-attempts/early/dimperio.pdf#page=40)), relying on Feely (1943), says he worked from the f78r illustration in Newbold and Kent (1928, Plate VI), treated the writing as heavily abbreviated Latin, compared letter frequencies with Bacon's Latin (E, I, T, A, N, U, S), and assumed no word was reduced by more than 25%. He obtained his first clues from the six labels on the naked-figure diagram on f78r and built a hand-drawn alphabet from them by "successively cribbing and then forcing his assumptions until he produced something like Latin" ([p. 36](../decipherment-review/01-attempts/early/dimperio.pdf#page=41)). His figures are reproduced in D'Imperio's [Figure 25](../decipherment-review/01-attempts/early/dimperio.pdf#page=105) (caption: adapted from Feely 1943, pp. 11, 34–35; our crops: [labels](figures/fig25-labels.png), [alphabet](figures/fig25-chart.png)).

The original 1943 pamphlet is not held locally and I did not locate a digitised copy. The alphabet, labels and claims used here are D'Imperio's reproduced Figure 25 and her summary of his method; the six ink labels were checked against the Yale colour scan of f78r ([crops](figures/f78r-label-ink.png)). This limitation is stated again under **Limits**.

## Test 1: His own reading against his own alphabet

Source: [work/feely_chart.tsv](work/feely_chart.tsv) (36 chart rows), [work/labels.tsv](work/labels.tsv), [work/check_labels.py](work/check_labels.py) → [work/label_check.tsv](work/label_check.tsv), [work/ambiguity.py](work/ambiguity.py) → [work/ambiguity.tsv](work/ambiguity.tsv).

The chart mixes variants of different drawn shapes: the four columns contain different head shapes for the tall crossed signs, and the same basic shape appears in several rows with different values (for example `c` = C or M, `o` = F(BVO) or O(FVB), `2` = A, T, ST, RUM, with compounds, `9` = R and 2+9 = N(UNT) or UM). I kept the turns of the pen as separate glyph classes in `feely_chart.tsv` so that, for example, single `Ḟ` = E is not confused with the tall crossed cluster `ḞḞ` = UND/UNDR/PERM/EM/ME/MER.

| Label | Dictionary signs | Feely glyphs (Fig. 25) | Feely's letters | Feely's reading | Chart mismatches |
| --- | --- | --- | --- | --- | --- |
| L1 "Ovary" 1 | `▲■◆★□★□▲` | o Ḟ c c 8 ɡ 8 ɢ o | F E MM I N I N O | FEMMININO | 2/9: ɡ=N twice (chart L/NE/TINC; ɢ=NE) |
| L2 "Ovary" 2 | `▲■◆★✚` | o Ḟ c c 8 ɡ | F E MM I N | FEMMIN | 1/6: ɡ=N |
| L3 "Upper Tube" | `★✦◈✦□▲[◤..]✚` | 8 a 2 a ɡ o ḞḞ 9 | I S T S N F UNDU NTR | ISTSNFUNDUNTR | 3/8: ɡ=N; ḞḞ=UNDU; 9=NTR |
| L4 "Lower Tube" | `★◆●★✦□✚` | 8 c c c 8 a ɡ 9 | I M M C I S N NTR | IMMCISNNTR | 2/8: ɡ=N; 9=NTR |
| L5 "Sack" 1 | `▲■✦◈▲★□✦◈✚` | o Ḟ a 2 o 8 ɡ 2 ɡ o 2 o 2 9 | F E S T O I N ST N U T U T NTR | FESTOINSTNUTUTNTR | 5/14: ɡ=N twice; o=U twice; 9=NTR |
| L6 "Sack" 2 | `▲■✦◈✦□` | o Ḟ a 2 a ɡ | F E S T S N | FESTSN | 1/6: ɡ=N |

Totals: **14 of 51 glyph positions (27%) use a value absent from the chart row for that glyph.** In addition, the same glyph gets different values within single labels: o = F/O in L1 and F/O/U in L5; c = M/C in L4; 2 = T/ST in L5. The reviewed dictionary also records only 10 sign groups for L5 where Feely drew 14 glyphs, so his segmentation is not the one the visual review records.

Two concrete contradictions do not depend on fine alignment of D'Imperio's lettering:

1. The final sign of L2 and of L3, L4 and L5 is the same reviewed sign group, `✚` (G75). Feely reads it **N** in "FEMMIN" and **NTR** in the three other labels. His chart gives that shape **R**.
2. The sign `□` (G54) is read **N** in all six labels (the chart gives ɡ = L/NE/TINC), while the strict chart key gives L.

### The chart as a key

A fixed key using the chart's plain values — ▲=F, ■=E, ◆=MM, ●=C, ★=I, □=L, ✚=R, ✦=S, ◈=T, ◤=UND — gives the following on the dictionary sign sequences of the same six labels ([work/mechanical_apply.py](work/mechanical_apply.py)):

| Label | Feely's claimed reading | Strict chart key on the same sign groups |
| --- | --- | --- |
| L1 | FEMMININO | FEMMILILF |
| L2 | FEMMIN | FEMMIR |
| L3 | ISTSNFUNDUNTR | ISTSLFUNDR (◤ is the bracketed partial sign) |
| L4 | IMMCISNNTR | IMMCISLR |
| L5 | FESTOINSTNUTUTNTR | FESTFILSTR (dictionary compresses the cluster to 10 groups) |
| L6 | FESTSN | FESTSL |

None of his readings is produced by the chart. The combinatorial count shows why the method can always "find" something: the chart allows 144 strings for L2 alone, and the claimed FEMMIN is not one of them.

## Test 2: Apply a fixed key to f78r prose and to f79r

Source: [work/mechanical_apply.py](work/mechanical_apply.py) → [work/decoded_pages.tsv](work/decoded_pages.tsv), [work/mechanical_stats.tsv](work/mechanical_stats.tsv). f78r has 300 main-page rows (`segment` < 900): 7 standalone groups (the six labels above plus the pool-edge note `14103001`) and 293 prose tokens. f79r (scan 143), not used by Feely, has 408 prose tokens.

The strict key above is applied to every word; signs absent from Feely's f78r labels are `?`. Sample f78r lines:

```
003: E?CIFT ?CIR ?F?MMCIR ?FECIR IR ?FEFL FER
004: ?FECCIR ?FECIR ?CIR EMMCIR FEST FLECIR IS?
006: RECCIR ?FESL IFL ?CIR ?FECIST MM?R FEST IST FT
```

Sample f79r lines:

```
001: ?FT? ?CIR ?MMF? FT ?CE F?ST ?CCIR F?MMSLST F?SL ?CIR
002: ?F?CCIR LTIR F?MMCI? FLC?R FL ??? ?FL ?CCR ?F?CCR L FL R
003: R?CSLIR T?C?R ?F?CCIR MM?CR ?F? MMCR L MMC? ?FECC? TMMC?R
```

| Page | Rows | Labels | Prose tokens | Fully decodable | Match Latin word list |
| --- | ---: | ---: | ---: | ---: | ---: |
| f78r (141) | 300 | 7 | 293 | 148 | 2 (EST, FECI) = 1.4% |
| f79r (143) | 408 | 0 | 408 | 140 | 0 = 0.0% |

The two f78r hits are accidental short strings (`EST`, `FECI`); the surrounding tokens are not Latin. If the chart's other alternative values are tried, the same problem remains: no rule tells the reader which value to choose at each occurrence, which is the method's fatal freedom rather than a minor nuisance.

### Trying every fixed key his chart allows

Source: [work/direct_attempt.py](work/direct_attempt.py) → [work/direct_attempt_summary.tsv](work/direct_attempt_summary.tsv), [work/best_fixed_key.tsv](work/best_fixed_key.tsv), [work/free_choice_matches.tsv](work/free_choice_matches.tsv), [work/working_key_decoded.tsv](work/working_key_decoded.tsv).

I then tried the chart three more ways, to make sure the fixed key above was not simply an unlucky choice.

1. **All fixed keys obtainable from the chart.** There are 6,912 assignments if each sign takes one printed value (▲ 4 choices, ◆ 4, ● 2, ★ 3, □ 3, ◈ 4, ◤ 6; ■, ✚ and ✦ have one). The best of them matches only **10 of 148 fully covered tokens (6.8%)**. Its values are absurd for Latin (`▲`=V, `◆`=CC, `□`=TINC, `◈`=A), and its "matches" are the repeated strings `ISTINC`, `VER` and `A`, not a passage. Sample line: `ECIVA CIR VCCCIR VECIR IR VEVTINC VER`.
2. **Free choice for every word separately.** Allowing each word to pick whichever chart value makes it a Latin dictionary word, 15 of 148 tokens (10.1%) can be turned into some Latin word: `VER`, `ISTINC`, `MEORUM`, `A`, `FECI`, `EST`, `SOL`, `AST`. That is exactly Friedman's objection in operation: the freedom manufactures isolated Latin words, but the choices do not agree with one another and do not make a sentence.
3. **The working key implied by his own labels.** Taking the values he actually used — ▲=F, ■=E, ◆=MM, ●=C, ★=I, □=N, ✚=NTR, ✦=S, ◈=T, ◤=UNDU — gives only `EST` and `FECI` again (2/148), and it turns his own L2 label into **FEMMINTR**, not FEMMIN.

| Method | Fully covered tokens | Latin matches | Share |
| --- | ---: | ---: | ---: |
| Literal chart key | 148 | 2 (`EST`, `FECI`) | 1.4% |
| Best fixed key from all chart alternatives | 148 | 10 (`ISTINC`, `VER`, `A`) | 6.8% |
| Free choice per occurrence | 148 | 15 (scattered words) | 10.1% |
| Working key from Feely's labels | 148 | 2 (`EST`, `FECI`) | 1.4% |

The direct attempt therefore does not produce a Latin passage. What it does produce is the clearest demonstration of why the method can appear to work word by word while failing as a reading.

## Test 3: Where the signs actually stand

Source: [work/positions_compare.py](work/positions_compare.py) → [work/positions_compare.tsv](work/positions_compare.tsv), [work/expansion_frequency.tsv](work/expansion_frequency.tsv), [work/endings_compare.tsv](work/endings_compare.tsv). Book side: all 34,453 comparable runs and 139,929 sign occurrences in the reviewed dictionary (`positions.tsv`, set `all`). Latin side: 53,336 words and 333,150 letters in the local Latin baseline (later classical Latin, a rough frequency guide; see **Limits**).

| Sign (group) | Feely glyph | Value in labels / chart | Book % of signs | First / last / inside in book | Latin letter | Latin freq | First / last / inside in Latin |
| --- | --- | --- | ---: | --- | --- | ---: | --- |
| G75 | ✚ | N in L2; NTR in L3–L5 / R | 11.2% | 9.2 / 87.9 / 1.7 | R | 6.4% | 6.9 / 8.3 / 84.8 |
| G54 | □ | N / L, NE, TINC | 6.7% | 12.3 / 59.3 / 27.5 | L | 3.5% | 12.1 / 2.8 / 85.1 |
| G63 | ◈ | T / A, T, ST, RUM | 6.2% | 13.6 / 68.8 / 14.7 | T | 7.9% | 9.1 / 22.4 / 68.6 |
| G57 | ✦ | S / S | 5.5% | 15.6 / 1.6 / 82.8 | S | 7.8% | 19.9 / 44.7 / 35.4 |
| G2 | ◆ | M, M / C, M per cup | 6.7% | 56.4 / 0.2 / 43.3 | M | 6.1% | 17.5 / 48.4 / 34.2 |
| G296 | ● | C / C, M | 14.1% | 2.4 / 0.7 / 96.9 | C | 4.3% | 32.3 / 10.0 / 57.8 |
| G3 | ■ | E / E | 10.2% | 14.4 / 0.6 / 84.9 | E | 11.5% | 11.2 / 20.8 / 67.9 |
| G64 | ★ | I / I, EX, ME | 8.3% | 28.7 / 4.8 / 66.2 | I | 11.3% | 12.8 / 9.5 / 77.6 |
| G87 | ▲ | F, O / F, B, V, O | 15.8% | 34.4 / 5.1 / 60.1 | F/B/V/O | 9.2% | 6.3–60.4 / 0.0–21.7 / 39.6–90.4 |
| G6 | ◤ | UNDU / UND, UNDR, ... | 0.2% | 55.6 / 1.2 / 42.8 | UND | 0.16% of letters | – |

The clearest failures are positional. A fixed letter has a stable position profile; these signs do not:

- **G75** ends **40.1% of all 34,453 words** (13,817 final occurrences). The commonest Latin final letters in the baseline are S (21.7%), M (18.5%), E (15.1%), T (11.1%); R ends 3.3% of words. Feely's chart value R and his label value NTR/N both fail: final R is 3.3% of words, and NTR is not a Latin word ending at all. (This matches the earlier Cappelli finding that G75 as `-us` would end 41% of words against 7% in Latin.)
- **G54** is word-final in 59.3% of occurrences and ends 16.2% of words; Latin L is final in only 2.8% of its occurrences. Latin final N is 2.2% of words, so the label reading N does not rescue it.
- **G63** is word-final in 68.8% of occurrences (17.2% of words); Latin T is final in 22.4% (11.1% of words). A=T fails too; ST/RUM are expansions even less likely at that frequency.
- **G57** is inside words in 82.8% of occurrences and final in 1.6%; Latin S is final in 44.7% and inside in 35.4%.
- **G2** starts 56.4% of its words and ends 0.2%; Latin M starts 17.5% and ends 48.4%.

Expansion frequencies give the same picture for the multi-letter readings: NTR occupies 0.12% of Latin letter positions, whereas G75 is 11.2% of all sign tokens; UND occupies 0.16% of Latin letters, roughly matching the rare G6 (0.2% of signs), so that particular expansion is not ruled out by frequency alone. G6 is mostly word-initial (55.6%), which fits a prefix expansion like UND-, but one plausible value does not repair the rest of the key.

## Test 4: Recurrence of the FEMMIN sequence

Source: [work/recurrence.py](work/recurrence.py) → [work/recurrence_labels.tsv](work/recurrence_labels.tsv), [work/recurrence_L2_occurrences.tsv](work/recurrence_L2_occurrences.tsv).

| Label | Claimed reading | Sign sequence | Occurrences | Folios | Standalone labels | In running lines |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| L1 | FEMMININO | `▲■◆★□★□▲` | 1 | 1 | 1 | 0 |
| L2 | FEMMIN | `▲■◆★✚` | 46 | 29 | 5 | 41 |
| L3 | ISTSNFUNDUNTR | `★✦◈✦□▲[◤..]✚` | 1 | 1 | 1 | 0 |
| L4 | IMMCISNNTR | `★◆●★✦□✚` | 1 | 1 | 1 | 0 |
| L5 | FESTOINSTNUTUTNTR | `▲■✦◈▲★□✦◈✚` | 1 | 1 | 1 | 0 |
| L6 | FESTSN | `▲■✦◈✦□` | 5 | 4 | 1 | 4 |

The L2 sequence is not a unique anatomical label: it is a recurring word on 29 folios, including five standalone instances (f27v, f75r, f77r, f78r, f84v) and 41 occurrences inside lines. That frequency is compatible with a real word (for example a form of *femina*), so recurrence alone does not disprove it. What it does not fit is a cipher that assigns the final sign N here and NTR in L3–L5. Under the chart, the L2 sequence reads **FEMMIR**, not FEMMIN.

## Test 5: Other pages

Source: [work/direct_attempt_pages.py](work/direct_attempt_pages.py) → [work/direct_attempt_pages.tsv](work/direct_attempt_pages.tsv); [work/multipage_checks.py](work/multipage_checks.py) → [work/cross_key_matrix.tsv](work/cross_key_matrix.tsv), [work/pooled_key.tsv](work/pooled_key.tsv), [work/page_hit_distribution.tsv](work/page_hit_distribution.tsv), [work/shuffled_null.tsv](work/shuffled_null.tsv), [work/femmin_contexts.tsv](work/femmin_contexts.tsv).

To see whether f78r was just unlucky, I applied the chart to 13 other pages spread across sections (`f1r` first text page; `f57r`, `f58r` herbal; `f67r`; `f76r`, `f77r`, `f77v` and `f79r` in the same section as f78r; `f108r`, `f111r`, `f113v`, `f114r`, `f115r`). Only tokens whose signs are all among the ten in Feely's chart can be decoded; the others stay `?`. That restriction is severe: the chart covers 27–61% of the prose tokens on these pages (2,339 tokens in all, plus 148 on f78r).

| Page | Prose tokens | Fully covered | Literal key hits | Best fixed key hits | Free-choice words | Working label key hits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| f1r | 216 | 51 | 1 (2.0%) | 6 (11.8%) | 10 (19.6%) | 1 (2.0%) |
| f57r | 94 | 27 | 0 | 2 (7.4%) | 3 (11.1%) | 0 |
| f58r | 473 | 290 | 10 (3.4%) | 26 (9.0%) | 35 (12.1%) | 9 (3.1%) |
| f67r | 388 | 223 | 4 (1.8%) | 29 (13.0%) | 43 (19.3%) | 4 (1.8%) |
| f76r | 545 | 218 | 0 | 10 (4.6%) | 15 (6.9%) | 0 |
| f77r | 326 | 114 | 1 (0.9%) | 6 (5.3%) | 9 (7.9%) | 1 (0.9%) |
| f77v | 341 | 148 | 0 | 13 (8.8%) | 15 (10.1%) | 0 |
| f79r | 408 | 140 | 0 | 7 (5.0%) | 10 (7.1%) | 0 |
| f108r | 513 | 270 | 1 (0.4%) | 9 (3.3%) | 13 (4.8%) | 1 (0.4%) |
| f111r | 635 | 301 | 3 (1.0%) | 9 (3.0%) | 17 (5.6%) | 3 (1.0%) |
| f113v | 484 | 230 | 1 (0.4%) | 4 (1.7%) | 11 (4.8%) | 1 (0.4%) |
| f114r | 440 | 108 | 1 (0.9%) | 1 (0.9%) | 4 (3.7%) | 1 (0.9%) |
| f115r | 450 | 219 | 0 | 5 (2.3%) | 14 (6.4%) | 0 |

No page produces a Latin passage. The best literal-key result is f58r with 10 of 290 (3.4%), and every match is short: `EST` ×6, `E` ×2, `RES`, `ES`. On f67r under the literal key, `SI` ×3 and `FIT` ×1. Under the best key found for each page, matches are again almost all one-letter strings or one repeated trigram:

- f58r: `A` ×10, `ISTINC` ×9, `E` ×2, `VER` ×2, `RES`, `ES`, `VIR`.
- f67r: `A` ×9, `ISTINC` ×7, `O` ×6, `SI` ×3, `REO` ×3, `REM` ×1.
- f77v: `ISTINC` ×11, `TOT` ×2 — under a key that sets `★✦□` = `ISTINC`.

A fixed key therefore behaves the same way everywhere: it manufactures a handful of short Latin words, mostly by assigning a common sign the value `A` or a common trigram the value `ISTINC`, while the rest of the lines stay gibberish. Sample f58r lines under the literal key and under that page's best key:

```
003 LIT  RECMMF? IC?L SL IS? RES? MMF ER FEMMR FESL R ?F ER T
003 BEST REMCCV? IM?TINC STINC IS? RES? CCV ER VECCR VESTINC R ?V ER A
005 LIT  ?F T IMM S?T S? FEST FEST MMFST ST SL MMST ST STR REC?L ST MMSR
005 BEST ?V A ICC S?A S? VESA VESA CCVSA SA STINC CCSA SA SAR REM?TINC SA CCSR
```

**One key over all pages.** 6,912 fixed keys can be made from the chart. The single best key across all 2,487 covered tokens (the 13 pages plus f78r) uses values that make no sense as Latin: `■`=E, `□`=TINC, `▲`=V, `◆`=CC, `◈`=A, `●`=M, `◤`=UND, `★`=I, `✚`=R, `✦`=S. It matches 123 tokens (4.9%), but 24 different keys tie at that same score, the median key scores 35, and the matches are `ISTINC` ×50, `A` ×29, `VER` ×18, then only 2–4 letter strings (`VI`, `VIR`, `VISA`, `SI`, `E`, `IS`, `RES`, `ES`, `REM`, `VIA`, `I`, `VASA`). Keys do not transfer cleanly: the f79r best key gives 0 matches on f77v, and the f114r best key gives 1 on itself and 0 on f1r, f77v and f79r.

**Are those better than chance?** Shuffling the signs within each page (same word lengths, same sign inventory, 2,000 shuffles) gives a null distribution ([shuffled_null.tsv](work/shuffled_null.tsv)). The literal-key hits fall **below** the shuffled mean on all 13 pages (f78r also: 2 against 5.4). The best-key hits exceed the shuffled 95th percentile only on three pages (f58r 26 vs 24, f67r 29 vs 26, f77v 11 vs 7); those excesses are precisely the single-letter `A`/`O` and the repeated `ISTINC` noted above. In other words, even the best key in the chart is performing at chance level.

**The FEMMIN sequence elsewhere.** The 41 running-line occurrences of L2 are mostly medial (29 medial, 6 initial, 6 final), not confined to a formulaic slot. Decoded with the values Feely used in his labels (`□`=N, `✚`=NTR), they read **FEMMINTR**, not FEMMIN, inside non-Latin lines ([femmin_contexts.tsv](work/femmin_contexts.tsv)):

```
f104r seg 6:  NTRMMCCFINTR ? NEST MMCCF I? F?CINTR ?FECCINTR ?FE? [FEMMINTR] FE? MMCIS?
f112r seg 24: MMCC?MMNTR ?FEMMCNTR NTREMMNTR [FEMMINTR] EC? NECINTR ?F?C?NTR FECINTR ??C?? ??
f113r seg 21: F??T ?FN ?CIC??T [FEMMINTR] ?FEMMNTR ?? ??CNTR N?FT S?T FECFINTR
```

So testing another page gives the same answer as f78r: no reading, no key that travels, and the recurring sequence does not behave like the word "FEMMIN" under Feely's own values.

## Strongest competing reading and what would change my mind

The strongest part of Feely's case is contextual, not cryptographic: f78r's six labels do sit on a human anatomical diagram; two of his readings (*Istis infunduntur*, *Immiscentur*) are grammatical Latin and fit tubes and a vessel; and medieval medical manuscripts do abbreviate heavily. So "the labels are abbreviated Latin anatomical glosses" remains plausible. What fails is Feely's specific key and method, not the general possibility of abbreviation.

A defender could also say that D'Imperio's hand redrawing of Figure 25 misrepresents Feely's original alphabet or letter alignment. That could affect individual counts such as the 14/51 mismatch rate and the `ḞḞ`/`o` alignments. It cannot explain the independent dictionary contradiction that the same reviewed sign group G75 receives N in L2 and NTR in L3–L5, nor the word-ending and positional mismatches, which use the ink's reviewed sign groups and not D'Imperio's drawings.

What would change my mind: a copy of the original 1943 pamphlet with a consistent alphabet and stated rule for choosing among expansions; or a defined context rule that selects one value per sign and yields Latin on f78r prose and on an unseen page at a rate clearly above chance, with grammatical vocabulary consistent with the labels.

## Limits

- The original Feely (1943) pamphlet was not located locally or online; the chart and labels are read from D'Imperio's Figure 25 ([local, PDF p. 105](../decipherment-review/01-attempts/early/dimperio.pdf#page=105)) and her §5.2 summary. Values are D'Imperio's redrawings, not a scan of Feely's print.
- The dictionary's sign groups and boundaries are provisional; the review groups ink into sign groups, not into Feely's glyphs. L5's complex cluster is grouped into 10 signs by the dictionary where Feely drew 14 glyphs.
- `latin.txt` is a later classical Latin text, useful as a rough letter/word-ending baseline, not medieval abbreviated Latin. The book-wide position counts come from all comparable runs in the dictionary, not a hand-checked sample of every page.
- Words with any sign outside the ten in Feely's f78r labels are marked `?` (roughly half the tokens on f78r); the test uses only fully decodable tokens for the Latin lexicon count. This is if anything generous: the missing signs are common.

## Sources and reproduction

Local sources and SHA-256 checksums are in [sources.tsv](sources.tsv). The main files:

- [D'Imperio (1978), Fig. 25, PDF p. 105](../decipherment-review/01-attempts/early/dimperio.pdf#page=105); §5.2, PDF pp. 40–41.
- [Yale colour scan of f78r](../../images/141_78r_1006214.tif) and [f79r](../../images/143_79r_1006216.tif); crop boxes are recorded in [work/labels.tsv](work/labels.tsv) and [figures/f78r-label-ink.png](figures/f78r-label-ink.png).
- [Reviewed sign dictionary: words.tsv](../dictionary/10-review/visual/symbols/words.tsv) and [definitions.tsv](../dictionary/10-review/visual/reader-guide/definitions.tsv).
- [Sign position table](../cappelli/work/positions.tsv); [Latin baseline](../bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt).
- Prior context: [dictionary-and-feely.md](../foldout-corner/venetian/history/dictionary-and-feely.md).

Reproduce all derived tables from `analysis/feely/work`:

```
python3 check_labels.py        # label_check.tsv
python3 positions_compare.py   # positions_compare.tsv, expansion_frequency.tsv, endings_compare.tsv
python3 ambiguity.py           # ambiguity.tsv
python3 mechanical_apply.py    # decoded_pages.tsv, mechanical_stats.tsv
python3 direct_attempt.py      # direct_attempt_summary.tsv, best_fixed_key.tsv, free_choice_matches.tsv, working_key_decoded.tsv
python3 direct_attempt_pages.py # direct_attempt_pages.tsv, best_fixed_keys_pages.tsv
python3 multipage_checks.py    # cross_key_matrix.tsv, pooled_key.tsv, page_hit_distribution.tsv, shuffled_null.tsv, femmin_contexts.tsv
python3 recurrence.py          # recurrence_labels.tsv, recurrence_L2_occurrences.tsv
```

The figures are crops from the local sources: [fig25-labels.png](figures/fig25-labels.png) and [fig25-chart.png](figures/fig25-chart.png) from D'Imperio PDF p. 105; [f78r-label-ink.png](figures/f78r-label-ink.png) from the Yale TIFF.
