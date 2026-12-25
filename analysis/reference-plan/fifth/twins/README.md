# Can the writing put the two plants in the right order?

24 December 2026 UTC · [Plan before scoring](plan.md) · [Code](check.py) · [Scores](summary.tsv) · [Locations](matches.tsv) · [Yale ledger](sources.tsv) · [V1, V2, L1–L8, L14, D33 and D75](../../../../HYPOTHESES.md#ranked-assumptions)

**I cannot identify either drawing from the beginnings of the writing.** The text on both sides of V38 favours f37v over f1v. If forced to assign one plant to each side it puts them backwards. There is no reason to reverse the picture judgment. The text may simply not refer to each drawing at its own horizontal position.

## Why this test

The [picture review](../../../claim-review/REPORT.md#L105) supports F203 with f37v and F204 with f1v, independently of species. [The two stems](../../../recipe-reverse/v38/README.md#follow-the-stems) enter the lower prose at x3510 and 4420. [Neither has a separate inscription](../../../translation/labels/register.tsv#L204). The apparent label under F204 belongs to [f103r](../../../../images/183_103r_1006254.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006254)). See [f102r1](../../../../images/180_101v_part_and_102r_1006251.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006251)), 180019001–180023024, x3131–4975 y1871–2342.

The [earlier paired search](../../third/plants/README.md) asked for two complete distinctive expressions anywhere in the paragraph, in picture order. [L14](../../third/README.md) concerned paired captions. The [session audit](../../../session-audit/README.md#L5) explains why proximity is insufficient. Here the opening of a prose group could in principle select the right account without preserving any particular ending. I asked which side it would pick if the prose followed the two drawings. Neither the placement nor the name of a plant is assumed to follow from this trial.

## The control

Compare every fully assigned run at least four positions long by its first three. Sum the inverse number of single-plant scans with each distinct shared opening. Keep G13 whole, split parts separately, joined locations once, recorded variants and slant counts, excluding held and tentative runs, captions and vessel inscriptions. This uses the shared inventory's current export. A strict match of untyped tips does not make them identical in ink.

| Half of the prose | First account | Second account |
|---|---:|---:|
| V38 left, 16 runs | f37v 0.057 | f1v 0 |
| V38 right, 13 runs | f37v 0.103 | f1v 0.019 |
| V39 left, 15 runs | f47v 0.045 | f32v 0.010 |
| V39 right, 4 runs | f47v 0.036 | f32v 0.019 |

V39 has the two plants above the prose. Both halves favour the first account again, though enforcing a one-to-one assignment here happens to give the correct order. Of 14,042 ordered distinct assignments among the 119 plant scans, 11,283 tie or exceed the V38 picture assignment and 10,169 do so for V39. These are descriptive controls. The accounts differ in length and expressions are shared. Shifting the boundary by 100 pixels each way leaves the direction unchanged. Splitting by first and second halves in reading order reverses both picture assignments. At firm boundaries each pair ties. Keeping two positions reverses the order of preference in each block. Keeping four misses both.

## Could the curl hide a longer ending?

[Thirteen openings on V38 and six on V39](stems.tsv) precede a final G75 after at least three positions. Look for each complete opening at the beginning of a longer group, followed by two or more positions without a final G75. Only **one** has such an extension on either of the two relevant plant scans. It occurs on the wrong side. At 180021030–034 x4622–4788 y2098–2193 on f102r1, the book indexes a curl, shafts, two cups and a curl. [f37v](../../../../images/074_37v_1006147.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006147)) at 74017015–021 x1246–1485 y1871–2002 has a ring, crossed loop and hook after those first four positions. [Twelve different plant scans](extensions.tsv) have a longer continuation. The two examples lack firm outer boundaries. I would not use this to restore a single written expression.

## Which caption could be tried?

Of the same eight picture links only F094 and F212 have clear individual caption candidates. F054 is uncertain and F061 unresolved. Neither V38 nor V39 supplies two captions. [None of three usable leads](captions.tsv) selects the intended account with the first three retained. F240 remains outside the earlier eight under the [reserved-block scheme](../../roster.tsv). The [related F083 and F090 pair](../../../translation/coil-a/README.md#which-inscription) has a competing attachment on the lower row. The f40v pair shares one plant page.

A narrow exception matters. With [both earlier alternative readings](../../../translation/first_reader/README.md) on F212, the opening four already occurred as a **complete** run at the beginning of [f18v](../../../../images/036_18v_1006109.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006109)), 131701–704 x1431–1588 y445–556, and also on f21v. The earlier reader noted that both plant openings have a left loop where the caption shows a free tip. [The follow-up](alternative.tsv) keeps only the first three and pools tip variants. It includes f18v among fourteen scans after dropping a disputed cup and allowing a ring. Keeping four **and requiring more within the run** excludes that complete four by design. This leaves the earlier positive comparison intact and does not resolve its ambiguity.

Run `python3 -B analysis/reference-plan/fifth/twins/check.py` from the root. [Source ledger](sources.tsv) records original paths and archive metadata for the indexed groups and verifies available files. Some full TIFFs were not extracted locally. These are comparisons of existing inventory choices only. No new photographic readings or external sources.
