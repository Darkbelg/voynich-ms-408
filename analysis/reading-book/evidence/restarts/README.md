# Do entire groups help find the next marginal star?

**Keep the present spaces for comparison. No internal stop is warranted.** The current groups add a little to the prediction of a marginal star, but moving each cut one location nearer the row edge does better on the four reserved faces. A star is itself only a clue to an entry. We still cannot read a sentence.

| Lower loss in bits is better | Development, 170 stars in 618 transitions | Reserve, 48 stars in 171 transitions |
|---|---:|---:|
| Edge signs of both groups, lengths, widths and unused room | .7446 | .4139 |
| Add exact closing | .7430 | .4033 |
| Add exact opening | .7448 | .4080 |
| Add both | .7430 | .3975 |
| Shorten both by one location where possible | .7439 | .3896 |
| Lengthen both by one | .7451 | .4039 |

On reserve, the baseline picked the starred transition in 1,395/1,477 same-scan pairs. Adding both groups gave 1,396. Require the same initial physical form and unused room within five percentage points. The figures drop to 6/11 and 7/11. On development they are 124/265 and 128/265, versus 134/265 with shorter units. Pairs share rows. Only 80/171 reserved closings and 70/171 openings occurred in training on the corresponding side, including 75 and 57 with an alternative interior between the same edge forms. The comparison has little power to separate these readings.

## One pair to compare

Across **1,323** internal reserve sites, **56** have both complete groups separately represented on their respective sides of training stars. Zero have the exact pair across a training star. Shifting each opening to the previous star on that scan also gives zero. Three pairs occur at ordinary row transitions, a larger comparison pool. For development the figures are 207/5,440 separately, three together, ten shifted and six ordinary.

All three cross-leaf matches point to [f103r rows 39–40](../../../../analysis/reading-book/index.html#183/183039027/0). The book puts the same five locations' worth of forms on each side, adding G1 before the second copy. Compare ink 183039027–031 at x1350–1485 y2304–2375 with 183040001–006 at x448–623 y2314–2401. The [star centre](../../../../analysis/blocks/tests/stars.tsv#L16) is at x368 y2336.5. [Local image](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254)

| Internal repetition | Ink and box in original pixels | Photograph |
|---|---|---|
| [f108r row 27](../../../../analysis/reading-book/index.html#193/193027022/0) | 193027018–028, x1048–1375 y1740–1842 | [Local](../../../../images/193_108r_1006264.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006264) |
| [f111r row 25](../../../../analysis/reading-book/index.html#195/195025017/0) | 195025013–023, x734–1047 y1430–1518 | [Local](../../../../images/195_111r_1006266.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006266) |
| [f111v row 9](../../../../analysis/reading-book/index.html#196/196009038/0) | 196009034–044, x1719–2044 y606–682 | [Local](../../../../images/196_111v_1006267.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006267) |

The last two are opposite faces of one leaf. Repetition with a variable prefix could explain every match. Compare the two groups as alternatives when looking for G1. We need independent evidence of a restart before treating this as punctuation. These are index leads without fresh visual judgments. [Photograph records and checksums](../../../../analysis/sentences/sources.tsv#L133)

## Reproduce

From `analysis/reading-book` run `python3 -m evidence.restarts.test` then repeat with `--reserve`. [Plan](../../../../analysis/reading-book/evidence/restarts/plan.md) · [Script](../../../../analysis/reading-book/evidence/restarts/test.py) · [Prior star work](../../../../analysis/sentences/README.md) · [Star alignment](../../../../analysis/sentences/endings.tsv) · [Current book](../../../../analysis/reading-book/readings.js)

Use the recorded geometric alignment excluding near ties and pilot pages. Readers saw the left edge, and the nearest row may be wrong. No stop, restart rating or reader's entry label enters the target. Fit on 17 development faces with each scored leaf omitted. Reserve scans 191, 192, 199 and 200 never train. Earlier work used these pages. Take interior dots as supplied, both strengths, without treating them as proof. Pool variants, expand G13 within one physical site, exclude tentative or unknown sites in compared strings. Cases give fitted log odds and recurrence indicators 0 unseen, 1 seen, 2 seen with a different group sharing its endpoints. Interior files list every eligible pair, including the row preceding each training star match.

[Development](../../../../analysis/reading-book/evidence/restarts/development.tsv) · [Cases](../../../../analysis/reading-book/evidence/restarts/development-cases.tsv) · [Interior](../../../../analysis/reading-book/evidence/restarts/development-interior.tsv) · [Reserve](../../../../analysis/reading-book/evidence/restarts/reserve.tsv) · [Cases](../../../../analysis/reading-book/evidence/restarts/reserve-cases.tsv) · [Interior](../../../../analysis/reading-book/evidence/restarts/reserve-interior.tsv)
