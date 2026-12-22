# Refutation pass on `analysis/cappelli/README.md`

Reviewer: Opus 5.5, xhigh effort, 2026-12-20. I did not open `readers/O1*` or `readers/O2*`. All scratch scripts and outputs are in this folder:

- `recount.py` → `recount.out`: an independent recount of every position figure. It has its own token parser and does not import the project scripts.
- `sens.py`, `gaps.py`, `slants.py`, `extra.py` and their `.out` files: the checks on non-comparable runs, gap flags, slant groups and line edges.
- `latin.py` → `latin.out`: the Latin baselines.
- `tally2.py` → `tally2.out`: a fixed-column re-parse of the reader records.
- Image crops: `z8_*.png` show all 23 run-final G8 cases, `z9_*.png` show 12 G9 cases, and `t1–t5.png` show the Cappelli pages. `dimp96-096.png` is D'Imperio Fig. 16.

Every defect below was checked by recomputing it, by opening the page image, or by reading the cited record. The defects are ordered by how much damage they do.

---

## D1. The mirrored control is over-read

**Sentences attacked.**
- "none graded its mirror image above weak" (Short answer).
- "mirror-image control rows scored almost as well, so those likenesses carry little weight" (Short answer).
- "Only G75 clearly beats its mirror image." (The control).
- "For those rows a likeness to some form in a 500-page dictionary of signs is what chance gives." (The control).

**What I did.**
- Re-parsed all nine reader records by fixed columns. The re-parse matches `reader-pairings.tsv` row for row (486 rows) and found no multi-label fields (`tally2.out`).
- Read the X-row pairings and the LIMITS sections of R3b and R5.
- Read `build_sheets.py`.

**What I found.**

1. **G63 beats its mirror.** In the sign column of `reader-grades.tsv`, G63 has 2 readers at close (R3b, R4b) and 9 at partial or better. X3 has 0 at close and 4 at partial or better (R2a, R2b, R4b, R5). That is as clear a win as any other in the table. G75 is not the only row that beats its mirror.
2. **X1 was graded above weak once.** R3b graded X1 partial against a drawn letter: c0051-b, p. XLVII, the second sign of "considerationis" (R3b.md line 69). R3a graded X1 weak as a letter. "0 / 0" holds only for the sign/numeral column.
3. **The control was neither blind nor able to measure chance.**
   - `build_sheets.py` prints the labels X1–X5 on the sheets (`d.text(... lab ...)`), so the control rows were flagged by their names as well as by their shapes.
   - The readers saw the mirror relation:
     - R3b LIMITS (line 172): "X1 looks like G75 (and so like the figure-9 sign) mirrored left to right".
     - R5 LIMITS: "G1 and X4 differ only in which side the loop is on … I kept those apart, so the same Cappelli form is 'close' for one and 'partial' or unmatched for the other."
   - The instructions also said mirrored likenesses do not count. A reader who sees that X1 is a mirrored G75 is therefore barred from pairing X1 with the 9 that G75 matched. The X rows were graded against a different set of forms from their source rows. X1's result is partly built into the design, and no X row measures "what chance gives".
4. **G64/X5 is uninformative, not "chance".** A two-loop 8 shape is nearly mirror-symmetric, and X5 matched the same forms as G64:
   - R5 graded X5 close to 8 XV p. (c0521-a) and to 8 XIV (c0521-b), and G64 close to 8 XV (c0521-b).
   - R3b graded both close to "…as, …tes" (c0052-b, p. XLVIII).

   The control cannot fail for this row, so it tells us nothing about it.
5. **For G1 the pairing-level evidence goes the other way.** R5, the only reader who saw the numeral pages, graded G1 close to three 4 forms:
   - c0519-a, 4 XV f.;
   - c0519-b, 4 (Lombardia) XV m.;
   - c0517-a, 4 in 1455.

   R5 paired X4 with no numeral at all; X4's only grades were partials against plates V and VIII. The row-level counts (X4 1/9 against G1 3/6) compare unrelated Cappelli forms: X4 was matched to omnis, the truncation sign, pro, per and p-like letters. G54 really did tie with its mirror on the numeral 4: X2 was graded close to (4^lo) quadruplo, c0519-a.
6. **"500-page dictionary" is wrong.** Each reader searched 15–17 pages, plus 7 plates for R5: scans 15–29, 30–44, 45–59, 160–168 + 499–506, and 507–523. That is about 86 pages across all sets (see D8).

**Verdict: correct.** Suggested wording:

> "Mirror rows were labelled X and readers recognised them, and mirrored likenesses did not count, so the control cannot measure chance. Within that limit G75 and G63 did better than their mirror images. For the near-symmetric G64 the mirror matched the same 8 forms, so the test is uninformative. For G1 the single reader who saw the numerals graded the real row close to the 15th-century 4 and the mirror to no numeral. For G54 the mirror also matched a 4 form. A loop on a stem finds a partial lookalike among the roughly 90 Cappelli pages searched, whichever way it faces."

In the Short answer, replace "none graded its mirror image above weak" with "no reader paired its mirror image with any abbreviation sign or numeral above weak (one graded it partial to a drawn letter)". Drop "almost as well" for G63, G9 and G5: G63's mirror scored clearly worse, and G9 and G5 had no mirror row at all.

---

## D2. The "of 9" counts mix page sets; the numeral pairings rest on one reader

**Sentences attacked.**
- The table header "Readers grading close / partial or better, of 9", with numeral 4 (p. 425), numeral 8 (p. 427) and numeral 9 (p. 428) listed as nearest forms.
- "our 4, 8 and 9 pairings repeat hers from the photographs" (Earlier work).

**What I did.** Read every reader's header (page set) and the R5 record.

**What I found.**
- Only R5 read pp. 413–429 (the numerals) and the plates. Only R4a and R4b read pp. 66–74 and 405–412. R1–R3 read only the introduction.
- G1's three close grades come from two different forms: R4a and R4b graded it close to *solidi* (p. 411), and R5 to numeral 4. Six readers had no numeral page to grade against, and their "weak" or "–" grades count against the row in "of 9".
- Every numeral claim (G1 = 4, G54 = looped 4, G64 = 8, G75 = 9) is a single reader's judgment.
- R5 also graded G75 close to the 15th-century numeral 5 (c0517-a, p. 423, "5 5 in 1455 (Milano)"). R5's LIMITS adds that the close numeral grades "ignore proportion (stem and tail length)".
- I confirmed the forms on the pages myself: 4 XV f. on p. 425, 8 XIV/XV on p. 427 and 9 XV/XVII on p. 428 (`t4.png`, `t5.png`, `figures/g1-g54-and-the-numeral-4.png`).

**Verdict: correct.** Add to the table: "R5 alone saw the numerals and plates, R4a/b alone pp. 66–74 and 405–412; a dash or weak grade often means the reader's pages had no candidate form." Change Earlier work to: "our 4, 8 and 9 pairings repeat hers, from one reader of the photographs (R5), who also graded G75 close to a 15th-century 5."

---

## D3. "Two signs account for 71%" does not separate G75 from Latin or from a general-ending mark

**Sentences attacked.**
- The table row "two signs account for 71% | two letters account for 46% of what precedes *-us*".
- "It predicts that the signs before a final G75 should be as varied as the stems of a language, and two signs account for 71% of them." (Strongest competing reading).

**What I did.** Recounted the sign before each common run ending, and the letter before each common Latin ending (`recount.out`, `latin.out`).

**What I found.**
- 70.8% is correct (G64 43.8%, G296 27.0%). But G75 has the *least* concentrated preceding sign of the five common endings. Top-two shares:

  | Ending | Top two preceding signs |
  |---|---|
  | G63 | 78.8% |
  | G54 | 95.4% |
  | G13 | 76.5% |
  | G799 | 81.6% |
  | G9 | 99.1% |

  Low variety in the position before an ending is a property of the script, not of G75.
- In Apuleius, the letter before a final *s* has a top-two share of 68.7% (i, u), and the letter before a final *m* 76.6%. Cappelli glosses the sign as "us, os, is, s" (p. XXIV, `figures/g75-and-the-9-sign.png`; p. XXV: "fu usato anche per os, is e per semplice s"). If G75 stood for that class, the Latin comparison would be about 69% against 71%: a match, not a mismatch.
- The 46% figure compares a sign group with a single letter. The groups may cover several letters each (the README's own limit).

**Verdict: delete.** Delete both the table row and the sentence in "Strongest competing reading". The general "ending omitted" reading is not refuted by this count. The README's own words still apply: it "is hard to refute with counts alone."

---

## D4. The word-initial agreement is no stronger than the word-final disagreement is decisive

**Sentences attacked.**
- "At the start of words its rate is about what *con/com/cum* would give."
- "G75's rate at the start of words matches *con/com/cum* closely." (Best counterexample).

**What I did.** Recomputed both sides and applied the README's own neighbour test (`extra.out`, `latin.out`).

**What I found.**
- G75 opens 4.74% of runs, alone runs included. Apuleius *con-/com-* plus *cum* gives 3.07%, a ratio of 1.5.
- In a rough extract of medieval medical Latin from Green's *Trotula* (Latin lines kept by a heuristic filter; `latin.py`), *con-/com-* is 1.35% and *cum* 2.17%, total 3.5%.
- After an initial G75, the next sign is G3 in 984 of 1,443 runs (68.2%), and the top two account for 80.5%. In Latin, the letter after *con-/com-* has a top-two share of only 38.8% (s 297, t 241, of 1,385).
- By the README's own reasoning about what precedes final G75, initial G75 fails the *con* reading just as much. It rests on the same assumptions as the *-us* comparison: one classical text, run = word, group = one sign.

**Verdict: weaken.**
- First sentence: "of the same order as *con/com/cum* (4.7% against 3.1% in Apuleius, 3.5% in medieval medical Latin), but word-initial G75 is followed by one sign in two cases out of three, which *con-* is not."
- The "Best counterexample" should say that this agreement carries no more weight than a coincidence of rates.

---

## D5. The line-end figure has unresolved ink in its denominator

**Sentence attacked.** "Last sign on a line | 30.8% of line ends (10.6% of all signs)".

**What I did.** Recounted the line ends over upright runs of every status, as `line_edges.py` does (`recount.out`, `extra.out`).

**What I found.**
- 30.8% (2,081 of 6,756) is arithmetically right. But 1,656 of those line ends finish in unresolved ink (`line_edges.tsv`, `unresolved` row).
- Among line ends whose last sign is resolved, G75 is 2,081 / 5,100 = **40.8%**.
- The base rate also counts the 8,527 unresolved placeholders. Excluding them, G75 is **11.2%** of resolved signs.
- On comparable runs only, the line-end share is 41.9%, or 41.2% upright only.

**Verdict: correct.** Use "41% of line ends whose last sign is resolved (30.8% of all line ends, a quarter of which end in unresolved ink); 11.2% of resolved signs." The correction strengthens the README's point: G75's line-end rate equals its word-end rate.

---

## D6. The Short answer quotes the narrowest Latin baseline; the table rows use mixed conventions

**Sentences attacked.**
- "the '-us' value would have to end 41% of all words, against 7% in Latin".
- The table rows "Opens a word | 4.2% of runs, plus 0.5% standing alone" against "Closes a word | 40.7% of runs".

**What I did.** Recomputed (`recount.out`) and read Cappelli pp. XXIV–XXV (PDF pp. 28–29, OCR and figure crop).

**What I found.**
- Cappelli's sign III means "us, os, is, s". The Short answer uses 7.3% (*-us* only). The table's own upper bound, every word ending in *s*, is 21.7% in Apuleius and 11.6% in the rough *Trotula* Latin. No reading Cappelli allows approaches 40%, so the conclusion stands, but the Short answer should state the bound.
- Cappelli's on-line 9 also occurs word-finally for *-cum* (cir9 = circum, p. XXV). That adds a negligible frequency.
- The 40.7% includes the 189 runs where G75 stands alone; on longer runs it is 40.1%. The "Opens" row reports alone runs separately.

**Verdict: weaken and correct.**
- Short answer: "would have to end 41% of runs, against 7% for *-us* and at most 22% even if it stood for every final *s*, as Cappelli allows."
- Table: "40.1% of runs, plus the 0.5% where it stands alone."

---

## D7. "G9 is the word-final form of G8" does not follow from the counts

**Sentences attacked.**
- "The simplest reading is that **G9 is the word-final form of G8**, not a separate sign."
- G13 "closes the run in 98%", offered as further support.

**What I did.**
- Read the dictionary's own definitions:
  - `dictionary/10-review/visual/README.md` line 83: "provisional short-slant group 36005026".
  - The same file, line 102: "A provisional lookup for the broad return by itself is 30001014".
  - `parallel/README.md` line 67: Group 13 = "✦ for the low arch, ▼ for each intervening short slant and ▷ for the broad return … working comparisons with groups 57, 36005026 and 30001014".
- Counted slant groups by what precedes and follows them (`slants.out`).
- Opened 12 G9 cases on the Yale scans (`z9_1–3.png`):
  - f101v 17900110, x1741–1853 y2206–2277;
  - f102v 18201401, x758–987 y2906–3038;
  - f79v 14402609;
  - f89v 16300107;
  - f82r 14902001, x314–507 y1862–1959;
  - f105v 18800909;
  - f104r 18504308, x1959–2134 y2884–2996;
  - f4v 1000101;
  - f43r 8500808;
  - f101v/102r 18003305;
  - f113v 20002610, x1746–1914 y1665–1732;
  - f89v 16300106.

**What I found.**

1. **No circularity of definition.** The dictionary assigns G9 by shape (the broad return), not by position.
2. **G13 is not independent support.** G13 is defined as arch + slants + the same return. Its 98% counts the same return a second time in a different container.
3. **G8 is a residue.** Comparable G13 forms hold 8,876 slants (guide counts in `slants.out`: 48×0 + 1,290×1 + 3,586×2 + 138×3), against 2,594 standalone G8. Counting those slants does not reverse the fact that slants are never last, because inside G13 the return always follows.
4. **The counts cannot tell the two readings apart.** "Last slant with a flourish" and "separate final sign written after slants" both predict the same pattern: G8 medial (10 initial and 23 final of 2,594), G9 final, and G9 after G8. The 23 run-final G8 (D8) also sit mostly in a different context.
5. **The one count on disk that could separate them leans against the README.** If G9 replaced the last slant, a group ending in G9 should hold one fewer separate G8 than a group ending in another sign in the same context:

   | Before the slants | Before G9 | Before G63 |
   |---|---|---|
   | G87 | k = 2 in 124/159 (78%) | k = 2 in 27/38 (71%) |
   | G296 | k ≥ 2 in 256/263 | k = 1 in 63/117 (54%) |

   The return is added after a full slant group rather than replacing its last member. The groups are small and the words differ, so this is a lean, not a result.
6. **The ink is compatible with the README's likeness but does not settle the claim.** In all 12 crops, G9 follows two or three distinct slants. It is a rounder stroke that turns in a broad base and rises well above the x-height before curling left over one or two slants. Its lower part is rounder than a G8 slant. That fits Cappelli's back-swept final *m* on p. 73, "(9dom) conditionem" (`t3.png`), as a shape likeness. Whether it is "a slant plus a flourish" or a separate sign is not decided.

**Verdict: weaken.** Suggested wording: "G9's return stands where a plain slant almost never does and comes after two or three slants, like the back-swept last stroke of a Latin final *m*. The counts cannot tell whether it is a final form of the slant or a separate final sign written after slants. Slant-group sizes slightly favour the second. G13 contains the same return, so its 98% is the same observation."

---

## D8. The "Next test" is already answered by data on disk, and its first half fails

**Sentence attacked.** "check on the scans whether the 23 run-final G8 strokes are faint or cropped back-sweeps, and whether any G9 stands before a clear gap inside a line as often as at line ends."

**What I did.** Rendered all 23 cases (`z8_1–6.png`, upright or levelled by their recorded angle) and tallied the gap flags (`gaps.out`, `slants.out`).

**What I found.**
- **No clear back-sweep in any of the 23.**
  - Plain slants with nothing visible after them:
    - f55r 10901005, x943–1079 y1067–1117;
    - f100r 17700708, x1820–1918 y2504–2567;
    - f104r 18504310, line end;
    - f107v 19204003;
    - f113v 20004510;
    - f101v 18000410;
    - f69v/70r 12603103.
  - At a physical boundary:
    - f3v 800308, x1785–1911 y616–687: about 15 px from the leaf edge, so a lost stroke cannot be excluded;
    - f29r 5700606, x1312–1397 y865–920: against a plant;
    - f99v 17600201, x838–940 y215–278: against a drawn line.
  - Followed closely across a 'possible' gap by another sign:
    - f8r 1702902, x1491–1670 y2543–2641: a 2-shaped hook;
    - f58r 11503409, x1903–2032 y2383–2490: a gallows whose bar runs back over the slant;
    - f111v 19601109;
    - f82v 15001304: a 4-like sign.
  - Ambiguous:
    - f77v 14000503, x1082–1149 y1127–1154: a faint curve above, probably the descender from the line above;
    - f67r 12102601, rotated 125°: a small raised hook after the slants;
    - f66r 11901108: faint, possibly a c rather than a slant.
  - The other rotated cases are identifiable only roughly, with no clear return.
- **The 23 sit in a different context from G9.**
  - 19 of 23 are "G57 + one slant". That is the context of "G57 G8 G63" (645 cases), not of G9, which mostly follows G296 or G87 and two or three slants.
  - 14 of 23 have only a 'possible' gap after them, against 50% of all runs.
- **The second half is already answerable.** Of the 470 runs ending in G9, 225 are followed by a clear in-line gap, 171 by a possible gap and 74 by a line end. G9 stands before clear in-line gaps three times as often as at line ends.

**Verdict: correct.** Replace the "Next test" with these results. "If it holds, one sign leaves the inventory" does not follow yet. The lead that survives: the return resolves the 36% of G9-final runs that end at only a doubtful gap.

---

## D9. Cappelli coverage is understated

**Sentence attacked.** "The rest of the dictionary (about 330 pages of ordinary entries) was not read."

**What I did.**
- Checked PDF text on scans 95, 160–161, 498–499 and 523. The dictionary runs from p. 1 (scan 95) to p. 405 (scan 499), and the epigraphic sigla start at p. 429 (scan 523).
- Read the plate captions in the OCR: Tavola VII at line 3360, Tavola IX at line 3866.

**What I found.**
- The unread dictionary is pp. 1–65 plus pp. 75–404, about **395 pages**.
- The "Sigle ed abbreviature epigrafiche" (from p. 429, roughly scans 523–620) were not read; R5 saw only p. 429.
- Plates VII and IX were not read. R5 notes that no Tavola VII tile was assigned.

**Verdict: correct.** Use: "pp. 1–65 and 75–404 of the dictionary (about 395 pages), the epigraphic sigla from p. 429, and plates VII and IX were not read."

---

## D10. The tall-looped row's range is wrong

**Sentence attacked.** "G3, G4, G6, G7 (tall looped signs) | … | 0 / 2 to 4".

**What I found.** In `reader-grades.tsv` G4 is 0/0 in the sign column; every grade is weak or "–". R5 noted a weak grade for G4 only in prose. G3 is 0/3, G6 0/2 and G7 0/4.

**Verdict: correct** to "0 / 0 to 4".

---

## D11. "Exactly the form" overstates the G75 likeness

**Sentences attacked.**
- "the same form as the medieval '9' sign" (Short answer).
- "One sign has exactly the form of the Latin '9' abbreviation" (Judgment).

**What I did.** Compared the six G75 photographs with Cappelli p. XXIV and p. 68 (`figures/g75-and-the-9-sign.png`), and read the readers' "strokes that differ" notes.

**What I found.**
- Cappelli's 9 has a short, straight diagonal tail. G75's tail is long, bows right and sweeps left, and its loop is not always closed. R3b noted this at line 36.
- R5 says the close numeral grades "ignore proportion (stem and tail length)".
- "Close" was defined as same strokes, same arrangement, not same form.

**Verdict: weaken** to "the same strokes in the same arrangement as the Latin 9 (its tail is longer and curves further left)".

---

## D12. Citation precision (minor)

I opened every cited page (`t1–t5.png`, both figure crops, PDF text).

- **G5 row.** "the *er, re* hook over c (p. XXXV)": Cappelli prints "car…, cer…, cre…, cir…" (c0039-a). **Correct** to his gloss.
- **G9 row.** "…tum, mum (p. XLVII)": the form there is a *raised* small m whose last stroke arcs back over its own three minims (c0051-a). It is not a final m on the line "carried back over the word". The phrase fits p. 73 (9dom). **Weaken** for p. XLVII.
- **Two different "71"s.** "plate IV ([page 71]…)" is scan 71. "*concordantiis*, p. 71" is printed p. 71 = scan 165. **Clarify** as "plate IV (PDF p. 71)".
- **Reproducibility.** `build_sheets.py` writes `control-key.tsv` to `work/` and `locations.tsv` to `work/voynich/`, but the README links `work/key/`. **Correct** the script or the note.

---

## D13. Under-claims the data on disk already support

- **G63 frequency.** "G63 and the 2-shaped sign" tests only the company G63 keeps, not its frequency. The *-us* logic applies directly. In Apuleius, *-ur* ends 1.08% of words (*-tur* 1.01%), and G63 ends 17.9% of runs, about 17 times too common. Standalone G63 (248 runs, 0.7%) against Latin *et* (3.8%) also fails. This strengthens "removes one tempting route".
- **"What would change my mind … a Latin text of the right kind (recipes, herbal entries) in which one abbreviated ending closes about 40% of words."** A rough extract of medieval medical Latin is already in the project (`reproductive-tests/05-recipes/derived/green.txt`, *Trotula*). In it the most common final letter is t at 16.3%, final s is 11.6%, and the top two final letters together are 30.8%. That answers the request roughly; the extract is heuristic and needs a clean Latin-only file for a firm figure.
- **"Opens and closes the same word | 1.8% | *con…us* 0.3%".** The row adds nothing. Under independence, 1.82% of multi-sign runs would be expected, and 1.92% are observed. **Delete** it or say so.

---

## Claims I attacked and could not break

**Counts**
- 34,453 comparable runs.
- G75 opens 4.2% (+0.5% alone) and closes 40.7%.
- G9: 98.5% run-final of 477, after G8 in 96.4%.
- G8: run-final 23 of 2,594.
- G13: 97.7% of 5,062.
- G9 + G13 endings: 15.7% of runs.
- G63: closes 71.7% of 8,623; follows G87 or G57 in 65.4%. G54 82.4%, G799 79.8%.
- G1: opens 99.4% of 4,999; followed by G87 in 97.5%; opens 14.4% of runs.
- Apuleius: 53,336 words; *con-/com-* 2.60%, *cum* 0.47%, *-us* 7.31%, *-us/-os/-is* 16.17%, final s 21.71%, *con…us* 0.27%, final m 18.53%, *qu-* 4.12%; 46% before *-us*.

**Parsing and filtering**
- The `ascii` parse handles bracketed combinations (`[&#....]`), `~` variants and `?` correctly. No bracket is unbalanced and none contains a space.
- Dropping non-comparable runs or rotated segments does not bias the figures. Over all statuses, G75 ends 40.9% of runs with a resolved last sign. G8 is run-final 27 of 3,229 and G9 508 of 516. The gap-robust set gives 42.0% for G75.

**Reader tally**
- `tally_readers.py` matches a fixed-column re-parse row for row. "Drawn letter" detection is correct; "decorative extension" (plate IV) is counted as a sign, which the README discloses.
- The grades in the main table match `reader-grades.tsv`.
- Statements that hold:
  - "Every reader graded it close".
  - "No pair disagreed about G75".
  - The R3a/R3b and R4a/R4b one-step disagreements.
  - "One reader graded the mirrored G1 close to the sign for *omnis*" (R1a, c0018-a, p. XIV).
- The six photographs in every row come from six distinct scans.

**Main conclusion**
- G75 at word end cannot carry Cappelli's raised-9 values. Even Cappelli's widest gloss, every final *s*, gives at most 22% (Apuleius) or 12% (medieval medical Latin), against 41%. The result survives the robust-gap set and resolved line ends.

**Citations**
- These pages show the forms and meanings stated:
  - p. XXIV: II con/com/cum/cun; III us/os/is/s.
  - p. XXV: both quotations are fair translations.
  - p. XXIX: "posto in riga".
  - p. XXX: q with bar = qui.
  - p. XXXIX: tb9 = tribus.
  - p. 68: entries beginning with 9.
  - p. 71: 9coꝛd = concordantiis.
  - p. 73: 9dom = conditionem.
  - p. 408: 2-shaped et, XIV–XVI.
  - p. 411: solidi XV f.
  - p. 425: 4 forms XIV–XV.
  - p. 427: 8 forms.
  - p. 428: 9 forms.
- The plate IV date of 1172 is printed in Cappelli's caption ("TAVOLA IV. — 1172, Giugno 13"), not only read from the handwriting.
- PDF page = scan page, and printed page = scan − 94.
- Every relative link in the README resolves.

**D'Imperio**
- The D'Imperio quotations match PDF p. 29.
- Figure 16 (PDF p. 96) does pair Voynich forms with 4 (two forms), 8 and 9. It also pairs 1, 2, 3, 6, 7 and 0, and its numerals are redrawn from Hill 1915, not Cappelli.
- Figure 17 has 44 Latin forms. The F17 tally adds up: 23 + 1 + 4 + 11 + 3 + 2. Its -um and -tum/-mum rows use the slant-plus-return forms.
