# What a blind reading gets wrong in two known scripts

**Use the shape inventory to find comparable passages. Counting its entries will not tell us how many letters the Voynich writer used.** On two short medieval specimens, two readers often saw the same marks and made the same wrong division. Both also recognized useful recurring constructions. The distinction matters most when deciding whether a run of strokes or a crossed pair of uprights is one sign.

[Reusable procedure](protocol.md) · [Sources, dating and reproduction](sources.md) · [Rules fixed before comparison](design.md) · [Key](key.tsv) · [Group by group](groups.tsv) · [Next leaf](follow-up.md) · [Prior research](comparisons.md)

## Four dips can write two letters

![First occurrence, St Gallen](run1.png) ![Second occurrence, St Gallen](run2.png)

Stadtarchiv St Gallen, 1438 butchers’ statutes, [volume 610, p. 27](https://www.stadtarchiv.ch/transkriptionsuebung/metzgerzunftsatzung/), second line of the [excerpt](blind/B-scale.png). Look between the dark sloping left end and the high loop on the right, at x158–200 and x658–698. In each place **both readers counted four dips and kept them together as one body**. They noted a possible division. The [Zurich solution](https://www.adfontes.uzh.ch/3377/training/deutsche-transkriptionsuebungen/metzgerzunftsatzung/metzgerzunftsatzung-ergebnis) gives *unnd* twice. The independent transcriber read *vnnd* twice and was moderately sure of the middle *nn*. The u/v convention changes the first letter. It does not account for the difference between three bodies and four letters. The four dips preserved in the notes are what let us reconsider that cut.

![St Gallen second row, kalbelen](vowels.png)

There can also be mistakes **inside a group of the right length**. Both found eight bodies in *kalbelen* (x512–624), confirmed as a word by the separate transcriber. The two positions read as *e* are near x578 and x601. The first is a little closed, low eye between taller forms. The second opens into a different exit. Both readers put them in different families. Both grouped the first with the *a* near x541 and the *o* of *von* on the preceding row. The forms really differ. Calling every difference a new letter would split e. Merging all the similar eyes would erase distinctions. The exact internal attribution remains an alignment, not direct knowledge of the scribe's intent.

## What the readers did

Two independent AI readers in fresh contexts saw the same pictures and [rules](blind/instructions.md). They recorded proposed bodies, structural families, finer variants, gap and attachment doubts, and optional shortening flags. A third reader independently [transcribed the controls](observations/diplomatic.md) with linguistic context and no edition. I had seen the published readings while locating material. I fixed the comparison key before opening their files. The readers knew neither solution. They could recognize handwriting and the plant page and share a model family. This is a small calibration exercise, not a human palaeography panel or a random sample. It operationalizes the project's visual instructions. It does not test the survey’s image clustering software.

On Riva both visual readers began with a context row. Their files were frozen. They completed the missing stretches using [boxes](blind/A-continuation.png) without answers, feedback about their decisions or changes to earlier calls. See the [row mapping](sources.md#correction-to-the-presentation-of-a). The initial packet lacked y ticks. Future packets should bracket whole target lines from the start, without marking internal divisions.

| Historical passage | Eligible groups | Same count as reference, reader 1 / 2 | Too few, 1 / 2 | Too many, 1 / 2 | Both gave the same count | Of those, both contrary to reference |
|---|---:|---:|---:|---:|---:|---:|
| [Riva 2r, lines 2–3](blind/A-scale.png) | 15 | 11 / 11 | 0 / 2 | 4 / 2 | 9 | 1 |
| [St Gallen, first two lines](blind/B-scale.png) | 12 | 6 / 7 | 5 / 5 | 1 / 0 | 11 | 5 |

A group here is a **reference span**. Readers were not given those boundaries. A correct count is necessary for this alignment, but two wrong cuts can cancel. At Riva reader 2 obtained exactly 45 bodies against 45 expected, despite four wrong group counts. Both readers gave the same count on 20 of the 27 eligible groups. In six of those 20 their common count conflicts with the key. These include two instances of the same St Gallen conjunction. The trials are dependent. Treating the result as an error rate for a new manuscript would be unjustified.

Out of 33 groups, three Riva groups with raised forms and three St Gallen groups with uncertain spellings or expansions were excluded from counts. The remaining 111 positions include two whole signs. For letter comparison we further require the same count and plausible centres, excluding those whole signs. Only 60 positions survive for reader 1 and 65 for reader 2. A deficit might reflect a joining decision, omission, or a reference problem. No single fused shape is silently assigned to multiple letters.

## How often the shape inventory splits and merges letters

A split means a repeated reference letter was assigned more than one visual family. A merge means a repeated family was assigned to more than one reference letter. Both can occur at once. These compare an interpretation of the writing to an edition, not two measurements of the same physical property.

| Passage and reader | Aligned positions | Letters split / repeated letters | Families merged / repeated families | Splits if every variant counts separately | Merges if every variant counts separately |
|---|---:|---:|---:|---:|---:|
| Riva 1 | 28 | 4/6 | 4/6 | 5/6 | 3/5 |
| Riva 2 | 27 | 2/9 | 3/7 | 3/9 | 1/5 |
| St Gallen 1 | 32 | 4/6 | 4/5 | 6/6 | 3/6 |
| St Gallen 2 | 38 | 6/9 | 5/7 | 8/9 | 3/6 |

[All type and pair counts](scores.tsv) · [Position assignments](aligned.tsv) · [Summary](summary.tsv). The suffix rule reduces some mergers by creating more singletons, which cannot show a merger. It increases splits in all four comparisons. Folding case and pooling u/v changes some Riva counts without curing the problem. The choices that look best depend on which mistake matters.

**Challenge to the alignment.** A right count can conceal two wrong cuts. At Riva, reader 2 split the narrow middle strokes in both instances of *mute* and apparently combined the ending. The automatic match then assigns some short uprights to *t*. St Gallen *söllend* has a similar possible offset. Do not treat every collision in the table as an authentic scribal variant.

In a [second calculation](paired.txt), I restricted the comparison to stretches passing the tighter position check for **both** readers and omitted specified doubtful forms. Only 15 Riva and 23 St Gallen positions remain. At Riva both still split two of five recurring letters, d and o, and merged two of five recurring shape families. At St Gallen both split e, one also split b. Both combined a/e/o and b/l. These are small, easier subsets chosen after inspection. The *kalbelen* example survives. Run `python3 paired.py` to print the shared group IDs, counts and all collisions.

## Detecting a shortening is different from reading it

![Riva, group with arch followed by an isolated sign](compact.png)

Riva, [c. 2r, line 2](blind/A.png), x435–523. The compact sequence with an arch is printed *d(omi)ni*. The next small angular shape is printed *(et)*. The first has three ordinary written bases, with the three supplied letters in parentheses. The next is one sign with no separately written e or t. See [Cristelli and Wild, pp. 10–13](https://edizionicafoscari.unive.it/media/pdf/article/quaderni-veneti/2020/1/art-10.30687-QV-1724-188X-2020-01-001.pdf#page=4).

* **What worked.** Both grouped the three bases of d(omi)ni consistently twice and flagged the roof. Both noticed both low obliques in p(ro). The separate transcriber supplied both expansions from context. In each of the eight common positive calls the proposed extra feature is local to the abbreviated group. The arch can cover more than one position. A flag does not say where letters are omitted.
* **What failed.** Of 12 groups with printed expansions, reader 1 flagged nine and missed three. Reader 2 flagged eight and missed four. Neither flagged any of the six unexpanded groups. Both missed p(ar)ve and both *(et)* signs. They had actually grouped the two isolated hooks together, but allowed punctuation. For d(e) at x586–605 on the second selected row, reader 1 kept the raised hook with the base and flagged it. Reader 2 made a separate unflagged unit. Removing the two whole signs leaves nine and eight calls out of ten, respectively. What counts as an abbreviation changes the score.
* **What remains unresolved.** The independent transcriber recognized the arch in co(mun)is but could not verify the printed ending. The raised forms in mag(n)e, mag(n)a and int(r)oitu preclude simple left-to-right counting. The visual readers were never asked to guess expansions. In St Gallen both flagged the arch in *bratwürst*, where the independent reading favours a vowel mark. Neither flagged the likely shortened opening *Ite(m)*. The edition does not mark those expansions consistently enough for a second rate. Its *schwininenn* and the separate reader's *schwininem* disagree at the very run a tidy alphabet chart would hide.

The St Gallen teaching page is a plausible lead for the [1438 chart](https://www.adfontes.uzh.ch/ressourcen/schriften-lesen/musteralphabete). Its exact source remains unconfirmed. The [archive and Zurich share a teaching text](sources.md). No alphabet chart was used as an unseen page or as a solution.

## What transfers to MS 408

![Yale f4v row 2 crossing](crossing.png)

On [f4v, row 2](blind/C-scale.png), original x1054–1156, y510–582, a low bar crosses two tall shafts and bends down at both ends. **Reader 1 kept the whole construction together. Reader 2 recorded a left cup, a tall pair and a right cup.** Both flagged the crossing. Their agreement that something stands out supplies no expansion. At x1231–1292 they also saw a raised hook over linked cups and differed on whether the cups make one body or two.

Across the [two f4v strips](blind/C.png), reader 1 recorded 26 bodies and reader 2 recorded 33. Remove the first reader's extra right-edge form centred just beyond x1340 and the comparison becomes **25 versus 33**. Six linked pairs account for six units of difference and the crossed construction accounts for two more. On row 1 at x885–950 both see two short slants and another that returns high. One stores that last shape as a variant and flags it. The other makes a new family with no flag. The [earlier survey and two transcriptions](comparisons.md) provide comparisons, no deciding vote.

On the [next leaf, f5r](follow-up.md), low linked cups occur without uprights. Plain-headed tall pairs occur without a low crossing. I found no clear uncrossed twin preserving the precise triangular left head. This supports indexing components, while **one composite and several joined signs remain tied**. I would preserve both readings, test their predictions in fresh passages and keep line position and neighbouring drawings visible. A search for a plant label should accept both cuts. Nothing in this test identifies a plant, a language, a region of origin, a pen sequence or the number of underlying signs.

[Reader 1](observations/one.md) · [Initial table](observations/one.tsv) · [Continuation](observations/one-extra.tsv) · [Reader 2](observations/two.md) · [Initial table](observations/two.tsv) · [Continuation](observations/two-extra.tsv) · [Independent reading](observations/diplomatic.md) · [Plate preparation](prepare.py) · [Details](details.py) · [Scoring](score.py) · [Paired check](paired.py)
