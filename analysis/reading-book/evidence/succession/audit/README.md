# Independent recount of the succession test

**Check the same beginning elsewhere on the page first.** A preceding cup or loop may help when those examples tie. Copying it against a clear majority lost 87 of 124 development decisions. The reserve gave copying 6 of 11 such decisions. Neither result warrants changing an open assignment.

[Recount](../../../../../analysis/reading-book/evidence/succession/audit/recount.py) rebuilt the [planned comparisons](../../../../../analysis/reading-book/evidence/succession/plan.md) from [edition 14](../../../../../analysis/reading-book/readings.js), splitting each straight segment at every qualifying gap. G13 stays expanded inside one physical site. All fields match in 10,376 [candidates](../../../../../analysis/reading-book/evidence/succession/raw.tsv), 9,201 [panel records](../../../../../analysis/reading-book/evidence/succession/tests.tsv) and 672 [summaries](../../../../../analysis/reading-book/evidence/succession/results.tsv). Panels overlap. This checks working assignments only. Run `python3 analysis/reading-book/evidence/succession/audit/recount.py` from the project root.

## What predicts the hidden assignment?

Interior lines, 15 px, previous choice immediately before a pocket. The first two rows include earlier groups with uncertain beginnings. The last two require both complete groups with different beginnings.

| Sample | Sites | Repeat | Exchange expectation | Always loop | Other-row majority | Repeat on majority ties |
|---|---:|---:|---:|---:|---:|---:|
| Development | 490 | 361 | 337.29 | 381 | 406 | 21/32 |
| Reserve | 50 | 38 | 32.09 | 33 | 33 | 11/14 |
| Development, different | 284 | 219 | 208.51 | 223 | 236 | 7/14 |
| Reserve, different | 26 | 20 | 17.55 | 18 | 18.5 | 6/7 |

Exchange averages over occurrences with that beginning on other rows of this scan. The majority chooses their more common form, with half credit on ties. The reserve has eight contributing scans. Scan 148 alone gives 11/11 against 7.08 expected and 7.5 for majority. Removing it leaves 27/39 against 25.01 expected and 25.5 for majority. These previously used leaves provide limited evidence of transfer. The fixed offsets score different subsets, and six sites back coincides with the proposed cue for every six-site target.

## Two checks on the comparison

* **Line selection.** The [study](../../../../../analysis/reading-book/evidence/succession/test.py) rejects uncertain layout, detached rows and internal divisions flagged `inside`. It stays inside a segment but allows unassigned sites elsewhere on the line (54/540) and lines with multiple segments (16/540). Excluding either feature removes 66 directly. Rematching other rows leaves 449. Repeat then scores 309/414 against 349 for majority in development and 26/35 against 21 in reserve.
* **Comparable earlier groups.** The original exchange includes targets without the earlier pocket cue. Requiring that cue on both rows gives 299/407 against 290.29 expected in development and 31/41 against 25.17 in reserve. When both the cues and answers differ, repeating beats swapping in 37/68 development pairs and 6/7 reserve pairs. Four reserve wins come from scan 148. Requiring different beginnings within each succession leaves 8/12 and 1/1. Pairs reuse sites. This conditional comparison gives little basis for inferring agreement between words.

[Controls by scan and cut](../../../../../analysis/reading-book/evidence/succession/audit/controls.tsv) use `study` for the replication, `clear` for stricter rows and `like` for matching the earlier context category. [Pairs with both choices varying](../../../../../analysis/reading-book/evidence/succession/audit/contrasts.tsv) identify the target inks. On f76r the assignments switch both ways at [137005044](../../../../../analysis/reading-book/index.html#137/137005044/0) and [137006027](../../../../../analysis/reading-book/index.html#137/137006027/0). On f81v they repeat both ways at [148003015](../../../../../analysis/reading-book/index.html#148/148003015/0) and [148011014](../../../../../analysis/reading-book/index.html#148/148011014/0).
